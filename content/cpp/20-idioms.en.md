---
title: Idioms and style
level: advanced
minutes: 25
summary: RAII everywhere, const correctness, auto and range-for, structured bindings, algorithms over raw loops, enum class, [[nodiscard]], std::string_view and std::span parameters, and avoiding raw new.
---

## Modern C++ in a few rules

- Let objects manage resources (RAII): containers, `std::string`, smart pointers, file streams. No raw `new`/`delete`.
- Make everything `const` that does not change, and pass read-only inputs as `const T&`, `std::string_view` or `std::span<const T>`.
- Use `auto` when the type is obvious or long, range-for and structured bindings for loops, and an algorithm when one names what the loop does.
- Prefer `enum class`, `constexpr` and `[[nodiscard]]` to make mistakes compile errors or warnings.

```cpp run
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <span>
#include <string>
#include <vector>

struct Line {
    std::string item;
    int qty = 1;
    long price = 0;
};

[[nodiscard]] long total(std::span<const Line> lines) {
    return std::accumulate(lines.begin(), lines.end(), 0L,
                           [](long sum, const Line &l) { return sum + l.qty * l.price; });
}

int main() {
    const std::vector<Line> cart = {
        {"tea", 2, 5000}, {"cake", 1, 18000}, {.item = "rice", .price = 12000}};
    std::cout << cart.size() << " lines, total " << total(cart) << '\n';

    const auto most =
        std::ranges::max_element(cart, {}, [](const Line &l) { return l.qty * l.price; });
    std::cout << "biggest line: " << most->item << '\n';

    std::map<std::string, int> stock = {{"rice", 25}, {"salt", 0}};
    for (const auto &[name, qty] : stock) {
        std::cout << name << (qty > 0 ? " in stock" : " sold out") << '\n';
    }
    Line extra[] = {{"water", 4, 3000}};
    std::cout << total(extra) << '\n';
}
```
```output
3 lines, total 40000
biggest line: cake
rice in stock
salt sold out
12000
```

`std::span<const Line>` accepts a vector, an array or part of one without copying, like `std::string_view` for text. The third `Line` uses designated initialisers and keeps the default `qty = 1`. `std::ranges::max_element(cart, {}, projection)` compares by a computed key; the `{}` means "use the default comparison".

## Small types beat comments

A strong type turns a comment into a compiler check. `enum class` replaces magic numbers, a tiny struct like `Rupiah` keeps money from being mixed with counts, and `explicit` constructors stop accidental conversions.

```cpp run
#include <array>
#include <compare>
#include <format>
#include <iostream>

struct Rupiah {
    long value;
    auto operator<=>(const Rupiah &) const = default;
    Rupiah operator+(Rupiah o) const {
        return {value + o.value};
    }
};

enum class CupSize { Small, Medium, Large };
constexpr std::array<Rupiah, 3> PRICES = {Rupiah{15000}, Rupiah{20000}, Rupiah{26000}};
constexpr std::array<const char *, 3> NAMES = {"small", "medium", "large"};

struct Coffee {
    CupSize size = CupSize::Medium;
    bool extra_shot = false;
    int sugar = 1;
};

[[nodiscard]] Rupiah price(const Coffee &c) {
    Rupiah p = PRICES[static_cast<int>(c.size)];
    return c.extra_shot ? p + Rupiah{6000} : p;
}

int main() {
    const Coffee orders[] = {{}, {.size = CupSize::Large, .extra_shot = true, .sugar = 0}};
    for (const auto &c : orders) {
        std::cout << std::format("{:<6} shot:{} sugar:{} -> {}\n", NAMES[static_cast<int>(c.size)],
                                 c.extra_shot, c.sugar, price(c).value);
    }
    std::cout << std::boolalpha << (price(orders[0]) < price(orders[1])) << '\n';
}
```
```output
medium shot:false sugar:1 -> 20000
large  shot:true sugar:0 -> 32000
true
```

## Style

- Format with `clang-format` and lint with `clang-tidy`, which also suggests modern replacements.
- `snake_case` or `camelCase` for functions and variables, `PascalCase` for types; pick one and be consistent. Follow the project's existing guide (C++ Core Guidelines, Google, LLVM).
- Keep headers small, include what you use, and never `using namespace` in a header.
- Compile with warnings on and treat them as errors.

<!-- quiz -->
1. Which parameter type accepts a vector, an array or part of one without copying?
   - [x] `std::span<const T>`
   - [ ] `std::vector<T>`
   - [ ] `T*` only
   > Like string_view for text.
2. What does `[[nodiscard]]` on a function do?
   - [x] Warns if the caller ignores the result
   - [ ] Makes it inline
   - [ ] Prevents copying
   > Useful for results and errors.
3. Why avoid raw `new` and `delete`?
   - [x] Smart pointers and containers free memory automatically and correctly
   - [ ] They are slow
   - [ ] They are deprecated
   > RAII prevents leaks and double frees.
4. What does `.qty = 2` in `Line{.item = "tea", .qty = 2}` do?
   - [x] Sets that field by name; others keep their defaults
   - [ ] Creates a map
   - [ ] Nothing
   > Designated initialisers (C++20).
<!-- /quiz -->
