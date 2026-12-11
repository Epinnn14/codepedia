---
title: Operators and expressions
level: beginner
minutes: 20
summary: Arithmetic and integer division, %, increment and compound assignment, comparisons and logic with short-circuiting, bitwise operators, overflow, and <cmath>.
---

## Arithmetic

`+ - * /` follow the usual precedence; dividing two integers truncates toward zero, and `%` gives the remainder with the sign of the left operand. `x += 5` updates in place and `++x` adds one. `<cmath>` provides `std::pow`, `std::sqrt`, `std::round`, `std::abs` and friends for `double`.

```cpp run
#include <cmath>
#include <format>
#include <iostream>

int main() {
    std::cout << 17 + 5 << ' ' << 17 - 5 << ' ' << 17 * 5 << ' ' << 17 / 5 << ' ' << 17 % 5 << '\n';
    std::cout << -7 / 2 << ' ' << -7 % 2 << ' ' << 17 / 5.0 << '\n';
    std::cout << std::pow(2, 10) << ' ' << std::sqrt(81.0) << ' ' << std::round(2.5) << ' '
              << std::abs(-4) << '\n';
    int stock = 10;
    stock -= 3;
    stock *= 2;
    ++stock;
    std::cout << stock << '\n';
    int seconds = 3725;
    std::cout << std::format("{}:{:02}:{:02}\n", seconds / 3600, seconds % 3600 / 60, seconds % 60);
}
```
```output
22 12 85 3 2
-3 -1 3.4
1024 9 3 4
15
1:02:05
```

`std::round(2.5)` rounds halves away from zero, giving 3. `{:02}` in `std::format` pads to two digits with zeros.

## Comparison and logic

Comparisons give a `bool`. `&&`, `||` and `!` combine them and **short-circuit**: the right side of `a && b` is not evaluated when `a` is false, which makes guards like `n != 0 && total / n > 10` safe. C++20 adds the three-way comparison `<=>` (lesson 11).

```cpp run
#include <iostream>
#include <string>

int main() {
    int age = 20, n = 0, total = 50;
    std::cout << std::boolalpha;
    std::cout << (age >= 18) << ' ' << (age == 21) << ' ' << (age != 21) << '\n';
    std::cout << (age > 18 && age < 30) << ' ' << (age < 13 || age > 60) << ' ' << !(age > 18)
              << '\n';
    if (n != 0 && total / n > 10) {
        std::cout << "high average\n";
    } else {
        std::cout << "no average\n";
    }
    std::string a = "apple", b = "banana";
    std::cout << (a < b) << ' ' << (a == "apple") << '\n'; // strings compare by content
}
```
```output
true false true
true false false
no average
true true
```

Unlike C strings, `std::string` compares by content with `==` and `<`.

## Bits and overflow

`& | ^ ~ << >>` work on individual bits, useful for flags. Unsigned types wrap around on overflow; signed overflow is undefined behaviour, so check before computing when values can grow. `std::numeric_limits<int>::max()` tells you the limit.

```cpp run
#include <cstdint>
#include <iostream>
#include <limits>

enum Permission : unsigned { READ = 1, WRITE = 2, EXEC = 4 };

int main() {
    unsigned perms = READ | WRITE;
    std::cout << perms << ' ' << ((perms & WRITE) != 0) << ' ' << ((perms & EXEC) != 0) << '\n';
    perms &= ~WRITE;
    std::cout << perms << ' ' << (1 << 10) << ' ' << (0x2A ^ 0xFF) << '\n';

    std::uint8_t level = 255;
    ++level;
    std::cout << "wrapped to " << static_cast<int>(level) << '\n';

    int big = std::numeric_limits<int>::max() - 5, step = 10;
    if (big > std::numeric_limits<int>::max() - step) {
        std::cout << "adding " << step << " would overflow\n";
    }
}
```
```output
3 1 0
1 1024 213
wrapped to 0
adding 10 would overflow
```

`std::uint8_t` is a character type, so `static_cast<int>` is needed to print it as a number.

<!-- quiz -->
1. What is `17 / 5` in C++?
   - [ ] 3.4
   - [x] 3
   - [ ] 4
   > Both operands are ints.
2. Why is `n != 0 && total / n > 10` safe for n = 0?
   - [x] && short-circuits
   - [ ] Division by zero returns 0
   - [ ] It is not
   > The division never runs.
3. How does `std::string` compare with `==`?
   - [x] By content
   - [ ] By address
   - [ ] It cannot
   > Unlike C char arrays.
4. Is signed integer overflow defined?
   - [ ] Yes, it wraps
   - [x] No, it is undefined behaviour
   - [ ] It throws
   > Unsigned wraps.
<!-- /quiz -->
