---
title: Loops and repetition
level: beginner
minutes: 20
summary: Counting for loops, range-based for over containers, while and do-while, break and continue, nested loops, and avoiding off-by-one and unsigned pitfalls.
---

## for and range-based for

The classic `for (int i = 0; i < n; ++i)` counts. The **range-based for** `for (auto x : container)` visits every element of a vector, array, string or brace list without indexes; write `const auto&` to avoid copying large elements and `auto&` to change them in place. Prefer the range form whenever you do not need the index.

```cpp run
#include <iostream>
#include <string>
#include <vector>

int main() {
    for (int i = 0; i < 5; ++i) {
        std::cout << i << ' ';
    }
    std::cout << '\n';
    for (int i = 10; i > 0; i -= 3) {
        std::cout << i << ' ';
    }
    std::cout << '\n';

    std::vector<int> prices = {12000, 5000, 18000, 7500};
    int total = 0;
    for (int p : prices) {
        total += p;
    }
    for (auto &p : prices) {
        p += p / 10; // auto& changes the elements
    }
    std::vector<std::string> names = {"Ana", "Budi", "Cici"};
    for (const auto &name : names) {
        std::cout << name << ' ';
    }
    std::cout << "\ntotal " << total << ", first price now " << prices[0] << '\n';
}
```
```output
0 1 2 3 4 
10 7 4 1 
Ana Budi Cici 
total 42500, first price now 13200
```

## while and do-while

`while (condition)` repeats while the condition holds and suits loops whose length is not known in advance. `do { … } while (condition);` checks at the end, so the body runs at least once.

## Unsigned pitfalls

`v.size()` returns an unsigned `std::size_t`. Counting down with `for (std::size_t i = v.size() - 1; i >= 0; --i)` never ends, because an unsigned value is always `>= 0`, and `v.size() - 1` is huge for an empty vector. Use a reverse range (`std::views::reverse`, lesson 16), reverse iterators, or count down with `i > 0` and index `i - 1`.

```cpp run
#include <iostream>
#include <vector>

int main() {
    long balance = 1000000;
    int years = 0;
    while (balance < 2000000) {
        balance += balance * 7 / 100;
        ++years;
    }
    std::cout << "doubled after " << years << " years: " << balance << '\n';

    int digits = 0, number = 90210;
    do {
        ++digits;
        number /= 10;
    } while (number != 0);
    std::cout << digits << " digits\n";

    std::vector<int> v = {1, 2, 3};
    for (std::size_t i = v.size(); i > 0; --i) {
        std::cout << v[i - 1] << ' ';
    }
    for (auto it = v.rbegin(); it != v.rend(); ++it) {
        std::cout << *it * 10 << ' ';
    }
    std::cout << '\n';
}
```
```output
doubled after 11 years: 2104847
5 digits
3 2 1 30 20 10 
```

## break, continue and nested loops

`break` leaves the innermost loop and `continue` jumps to its next turn. To leave several loops at once, put them in a function and `return`, or use a flag in the outer condition.

```cpp run
#include <array>
#include <iostream>
#include <optional>
#include <utility>

std::optional<std::pair<int, int>> find_zero(const std::array<std::array<int, 3>, 3> &grid) {
    for (int r = 0; r < 3; ++r) {
        for (int c = 0; c < 3; ++c) {
            if (grid[r][c] == 0) {
                return std::pair{r, c}; // leaves both loops
            }
        }
    }
    return std::nullopt;
}

int main() {
    for (int i = 1; i <= 10; ++i) {
        if (i % 3 == 0) {
            continue;
        }
        if (i > 8) {
            break;
        }
        std::cout << i << ' ';
    }
    std::cout << '\n';
    std::array<std::array<int, 3>, 3> grid{{{1, 2, 3}, {4, 0, 6}, {7, 8, 9}}};
    if (auto pos = find_zero(grid)) {
        std::cout << "zero at row " << pos->first << " col " << pos->second << '\n';
    }
}
```
```output
1 2 4 5 7 8 
zero at row 1 col 1
```

Returning from a function is the cleanest way out of nested loops. `std::optional` (lesson 13) says "maybe a result": `std::nullopt` means none, and `if (auto pos = …)` tests for it.

<!-- quiz -->
1. When do you write `const auto&` in a range-based for?
   - [x] To read elements without copying them
   - [ ] To change them
   - [ ] Never
   > auto& changes them in place.
2. Why does `for (size_t i = n - 1; i >= 0; --i)` never stop?
   - [x] An unsigned value is always >= 0
   - [ ] n is wrong
   - [ ] It does stop
   > Use i > 0 and index i - 1.
3. Which loop always runs once?
   - [ ] while
   - [x] do-while
   - [ ] for
   > Its condition is at the end.
4. What is a clean way to leave two nested loops?
   - [x] Return from a function
   - [ ] Two breaks in a row
   - [ ] continue
   > break exits only the inner loop.
<!-- /quiz -->
