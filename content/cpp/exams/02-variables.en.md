---
title: Exam: Variables, values and types
---

<!-- quiz -->
1. What does `int n{3.9};` do?
   - [ ] Stores 3
   - [x] Fails to compile: narrowing
   - [ ] Stores 4
   > `int n = 3.9;` would silently store 3.
2. What is `auto x = 2.5;`?
   - [ ] float
   - [x] double
   - [ ] int
   > Decimal literals are double.
3. Which value must be known at compile time?
   - [x] `constexpr int N = 10;`
   - [ ] `const int n = read();`
   - [ ] `int n = 10;`
   > const only forbids changes.
<!-- /quiz -->

<!-- task -->
## Shopping total

The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion.

```cpp starter
#include <cstdint>
#include <iostream>

int main() {
    std::int64_t price, qty;
    std::cin >> price >> qty;
    // your code here
    std::cout << price << ' ' << qty << '\n';
}
```

```cpp solution
#include <cstdint>
#include <iostream>

int main() {
    std::int64_t price, qty;
    std::cin >> price >> qty;
    const std::int64_t subtotal = price * qty;
    const std::int64_t tax = subtotal * 11 / 100;
    std::cout << "subtotal " << subtotal << '\n'
              << "tax " << tax << '\n'
              << "total " << subtotal + tax << '\n';
}
```

```tests
in:
12500
3
out:
subtotal 37500
tax 4125
total 41625
---
in:
999
1
out:
subtotal 999
tax 109
total 1108
---
in:
3000000000
4
out:
subtotal 12000000000
tax 1320000000
total 13320000000
```

<!-- explain -->
**Theory.** `int` is 32 bits (up to about 2.1 billion), so 12 billion needs `std::int64_t` from `<cstdint>`, which has the same size on every platform. Integer division truncates, so `* 11 / 100` rounds down; multiplying first keeps precision.

**Practice.** `const` on the computed values says they are not changed later.
<!-- /task -->

<!-- task -->
## Swap and describe

Read two integers `a` and `b` (may be negative). Swap them with `std::swap` and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.

```cpp starter
#include <format>
#include <iostream>
#include <utility>

int main() {
    int a, b;
    std::cin >> a >> b;
    // your code here
    std::cout << a << ' ' << b << '\n';
}
```

```cpp solution
#include <format>
#include <iostream>
#include <utility>

int main() {
    int a, b;
    std::cin >> a >> b;
    std::swap(a, b);
    std::cout << std::format("a={} b={}\n", a, b);
    std::cout << std::format("sum={} average={:.1f}\n", a + b, (a + b) / 2.0);
}
```

```tests
in:
3
8
out:
a=8 b=3
sum=11 average=5.5
---
in:
-4
10
out:
a=10 b=-4
sum=6 average=3.0
---
in:
7
-7
out:
a=-7 b=7
sum=0 average=0.0
```

<!-- explain -->
**Theory.** `std::swap` from `<utility>` exchanges two variables (it takes them by reference). Dividing by `2.0` makes the division happen in `double`; `(a + b) / 2` would truncate 5.5 to 5.

**Practice.** `{:.1f}` in `std::format` prints exactly one decimal.
<!-- /task -->
