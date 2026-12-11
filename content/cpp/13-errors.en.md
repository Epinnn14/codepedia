---
title: Errors and exceptions
level: intermediate
minutes: 30
summary: How exceptions work (throw, try, catch, RAII cleanup), why some projects turn them off, and the alternatives used here: std::optional, error enums, std::variant results, from_chars and assert.
---

## Exceptions in standard C++

In a normal build, a function signals failure with `throw`, and the nearest matching `catch` up the call stack handles it. Everything in between is unwound: local objects are destroyed and their destructors run, which is how RAII guarantees cleanup. Standard exceptions derive from `std::exception` and carry a message in `what()`.

Exceptions are switched **off** on this page (as in many game engines, embedded systems and Google's style guide), so the code below is for reading; when the library would throw, the program stops with a message instead. The runnable examples use the exception-free tools that every C++ programmer also needs.

<!-- diagram: exception-flow -->

```cpp
#include <iostream>
#include <stdexcept>
#include <string>

int parse_age(const std::string &text) {
    int n = std::stoi(text); // throws std::invalid_argument for "abc"
    if (n < 0 || n > 150) {
        throw std::out_of_range("age " + std::to_string(n) + " out of range");
    }
    return n;
}

int main() {
    for (std::string input : {"42", "abc", "200"}) {
        try {
            std::cout << "ok " << parse_age(input) << '\n';
        } catch (const std::out_of_range &e) {
            std::cout << "range: " << e.what() << '\n';
        } catch (const std::exception &e) { // any other standard exception
            std::cout << "error: " << e.what() << '\n';
        }
    }
}
```

## std::optional for "maybe a value"

When failure has one obvious meaning ("not found", "not a number"), return `std::optional<T>`: it holds a `T` or nothing (`std::nullopt`). `if (auto v = f())` tests it, `*v` reads it, and `value_or(x)` supplies a fallback. `std::from_chars` parses numbers without exceptions and reports exactly what went wrong.

```cpp run
#include <charconv>
#include <iostream>
#include <optional>
#include <string_view>

std::optional<int> parse_int(std::string_view text) {
    int value = 0;
    auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
    if (error != std::errc() || end != text.data() + text.size()) {
        return std::nullopt;
    }
    return value;
}

int main() {
    for (std::string_view input : {"42", "abc", "12x", "-7", "99999999999"}) {
        if (auto n = parse_int(input)) {
            std::cout << input << " -> " << *n << '\n';
        } else {
            std::cout << input << " -> not a valid int\n";
        }
    }
    std::cout << parse_int("x").value_or(0) << '\n';
}
```
```output
42 -> 42
abc -> not a valid int
12x -> not a valid int
-7 -> -7
99999999999 -> not a valid int
0
```

`99999999999` does not fit in an `int`, so `from_chars` reports `std::errc::result_out_of_range` and the function returns nothing.

## Error enums and result types

When the caller needs to know **why** something failed, return the reason too. A small `Result` struct with either a value or an error enum works in any C++ version; `std::variant<T, Error>` holds exactly one of the alternatives. (C++23 adds `std::expected<T, E>` for exactly this, not available here.) Mark such functions `[[nodiscard]]` so that ignoring the result is a warning.

```cpp run
#include <iostream>
#include <string>
#include <variant>

enum class OrderError { BadQuantity, OutOfStock };

std::string message(OrderError e) {
    switch (e) {
        case OrderError::BadQuantity: return "quantity must be positive";
        case OrderError::OutOfStock: return "not enough stock";
    }
    return "unknown";
}

[[nodiscard]] std::variant<int, OrderError> order(int stock, int qty) {
    if (qty <= 0) {
        return OrderError::BadQuantity;
    }
    if (qty > stock) {
        return OrderError::OutOfStock;
    }
    return stock - qty;
}

int main() {
    for (int qty : {3, 0, 9}) {
        auto result = order(5, qty);
        if (auto left = std::get_if<int>(&result)) {
            std::cout << "ordered " << qty << ", " << *left << " left\n";
        } else {
            std::cout << "qty " << qty << ": " << message(std::get<OrderError>(result)) << '\n';
        }
    }
}
```
```output
ordered 3, 2 left
qty 0: quantity must be positive
qty 9: not enough stock
```

`std::get_if<int>(&result)` returns a pointer to the `int` alternative, or `nullptr` if the variant holds an error. The `switch` over the `enum class` has no `default`, so adding an error kind makes the compiler point at `message`.

## assert for bugs

`assert(condition)` from `<cassert>` stops the program when a condition that must always hold is false. Use it for programming mistakes, not for bad input; release builds with `-DNDEBUG` remove it. `static_assert(condition, "message")` checks at compile time and costs nothing at run time.

```cpp run
#include <cassert>
#include <iostream>
#include <vector>

static_assert(sizeof(int) == 4, "this code assumes 32-bit int");

double average(const std::vector<int> &v) {
    assert(!v.empty() && "callers must not pass an empty vector");
    long sum = 0;
    for (int x : v) {
        sum += x;
    }
    return static_cast<double>(sum) / v.size();
}

int main() {
    std::cout << average({4, 8, 9}) << '\n';
    std::cout << average({}) << '\n';
}
```
```output
7
Assertion failed: !v.empty() && "callers must not pass an empty vector" (/project/main.cpp: average: 8)
```

<!-- quiz -->
1. What runs while an exception unwinds the stack?
   - [x] Destructors of local objects
   - [ ] Nothing
   - [ ] main again
   > That is how RAII cleans up.
2. When is `std::optional<T>` a good return type?
   - [x] When the only failure is "no value"
   - [ ] When you need the reason
   - [ ] Never
   > Use a variant or result type for reasons.
3. What does `[[nodiscard]]` do?
   - [x] Warns when the return value is ignored
   - [ ] Deletes the function
   - [ ] Throws
   > Good for error-returning functions.
4. What is `static_assert` checked by?
   - [x] The compiler
   - [ ] The running program
   - [ ] The linker
   > No run-time cost.
<!-- /quiz -->
