---
title: Testing and debugging
level: advanced
minutes: 25
summary: Unit tests with a framework such as GoogleTest or Catch2, a tiny test helper with templates and std::source_location, static_assert for compile-time checks, sanitizers, and debugging output.
---

## Test frameworks

C++ projects test with a library: **GoogleTest** and **Catch2** are the most common, and CMake's `ctest` runs them. A test calls code with known inputs and checks the results with macros such as `EXPECT_EQ(got, want)`, which print both values and the line on failure. Keep logic in functions that take inputs and return outputs so they are easy to test.

```cpp
#include <gtest/gtest.h>
#include "discount.hpp"

TEST(Discount, TenPercent) {
    EXPECT_EQ(discount(50000, 10), 45000);
}

TEST(Discount, ZeroPercentKeepsPrice) {
    EXPECT_EQ(discount(1000, 0), 1000);
}
```

## A small test helper

The runner here has no framework, but the core idea fits in a few lines: a function template compares any two comparable values, and `std::source_location` (C++20) reports the caller's file and line without macros.

```cpp run
#include <iostream>
#include <source_location>
#include <string>

int tests_run = 0, tests_failed = 0;

template <typename A, typename B>
void check_eq(const A &got, const B &want,
              std::source_location where = std::source_location::current()) {
    ++tests_run;
    if (!(got == want)) {
        ++tests_failed;
        std::cout << "FAIL line " << where.line() << ": got " << got << ", want " << want << '\n';
    }
}

long discount(long price, int percent) {
    return price - price * percent / 100;
}

std::string initials(const std::string &name) {
    std::string out;
    bool start = true;
    for (char c : name) {
        if (c == ' ') {
            start = true;
        } else if (start) {
            out += c;
            out += '.';
            start = false;
        }
    }
    return out;
}

int main() {
    check_eq(discount(50000, 10), 45000);
    check_eq(discount(999, 50), 499);
    check_eq(initials("budi santoso"), "B.S.");
    check_eq(initials("Ana"), "A.");
    std::cout << tests_run << " run, " << tests_failed << " failed\n";
    return tests_failed != 0;
}
```
```output
FAIL line 38: got 500, want 499
FAIL line 39: got b.s., want B.S.
4 run, 2 failed
```

The first failure is in the expectation: `discount(999, 50)` rounds the discount down, so the price is 500. The second is in the code: `initials` copies the first letter as it is, and the test expects capitals. A failing test means either the code or the test is wrong, and printing both values shows which.

## Compile-time checks and tools

- `static_assert(condition)` checks facts at compile time, including results of `constexpr` functions, so some tests cost nothing at run time.
- Compile with `-Wall -Wextra` and treat warnings as errors.
- On a desktop, `-fsanitize=address,undefined` reports out-of-bounds access, use-after-free, leaks and signed overflow with a stack trace; a debugger (`gdb`, `lldb`, or the one in your IDE) stops at the failure.

```cpp run
#include <iostream>

constexpr long long factorial(int n) {
    return n <= 1 ? 1 : n * factorial(n - 1);
}

constexpr bool is_leap(int year) {
    return (year % 4 == 0 && year % 100 != 0) || year % 400 == 0;
}

static_assert(factorial(5) == 120);
static_assert(is_leap(2024) && !is_leap(1900) && is_leap(2000));

#define TRACE(x) (std::cerr << "[line " << __LINE__ << "] " #x " = " << (x) << '\n')

int main() {
    int total = 0;
    for (int year = 2023; year <= 2026; ++year) {
        TRACE(is_leap(year));
        total += is_leap(year) ? 366 : 365;
    }
    std::cout << "days " << total << ", 20! = " << factorial(20) << '\n';
}
```
```output
days 1461, 20! = 2432902008176640000
[line 19] is_leap(year) = 0
[line 19] is_leap(year) = 1
[line 19] is_leap(year) = 0
[line 19] is_leap(year) = 0
```

The `static_assert` lines were checked by the compiler; if `is_leap` had a bug, the program would not compile. Trace lines go to `std::cerr`, which appears after the normal output here.

<!-- quiz -->
1. Which libraries are commonly used for C++ unit tests?
   - [x] GoogleTest and Catch2
   - [ ] <iostream>
   - [ ] CMake only
   > ctest runs them.
2. What does `std::source_location::current()` as a default argument give?
   - [x] The caller's file and line
   - [ ] The current time
   - [ ] The function's own line
   > A macro-free way to report where a check failed.
3. When is `static_assert(factorial(5) == 120)` checked?
   - [x] At compile time
   - [ ] At run time
   - [ ] Never
   > factorial must be constexpr.
4. What does `-fsanitize=address` find?
   - [x] Out-of-bounds access, use-after-free and leaks
   - [ ] Style issues
   - [ ] Slow code
   > With a stack trace.
<!-- /quiz -->
