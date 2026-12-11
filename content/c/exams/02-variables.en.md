---
title: Exam: Variables, values and types
---

<!-- quiz -->
1. What is `1 / 3` in C?
   - [ ] 0.333…
   - [x] 0
   - [ ] 1
   > Both operands are ints.
2. Which type should hold 8 billion?
   - [ ] `int`
   - [x] `int64_t` or `long long`
   - [ ] `char`
   > int stops at about 2.1 billion.
3. What does `(int)9.99` give?
   - [ ] 10
   - [x] 9
   - [ ] A compile error
   > Casting to int drops the fraction.
<!-- /quiz -->

<!-- task -->
## Shopping total

The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion.

```c starter
#include <stdio.h>

int main(void) {
    long long price, qty;
    if (scanf("%lld %lld", &price, &qty) != 2) {
        return 1;
    }
    // your code here
    printf("%lld %lld\n", price, qty);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    long long price, qty;
    if (scanf("%lld %lld", &price, &qty) != 2) {
        return 1;
    }
    long long subtotal = price * qty;
    long long tax = subtotal * 11 / 100;
    printf("subtotal %lld\n", subtotal);
    printf("tax %lld\n", tax);
    printf("total %lld\n", subtotal + tax);
    return 0;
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
**Theory.** Here `int` and `long` are 32 bits (at most 2 147 483 647), so 12 billion needs `long long`, read with `%lld`. Integer division truncates, so multiplying by 11 before dividing by 100 rounds the tax down without losing precision.

**Practice.** `scanf` skips the newline between the two numbers, and checking that it returned 2 guards against bad input.
<!-- /task -->

<!-- task -->
## Swap and describe

Read two integers `a` and `b` (may be negative). Swap them using a temporary variable and print `a=<a> b=<b>`, then on a second line print `sum=<a+b> average=<avg>` with the average to one decimal place.

```c starter
#include <stdio.h>

int main(void) {
    int a, b;
    if (scanf("%d %d", &a, &b) != 2) {
        return 1;
    }
    // your code here
    printf("a=%d b=%d\n", a, b);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    int a, b;
    if (scanf("%d %d", &a, &b) != 2) {
        return 1;
    }
    int tmp = a;
    a = b;
    b = tmp;
    printf("a=%d b=%d\n", a, b);
    printf("sum=%d average=%.1f\n", a + b, (a + b) / 2.0);
    return 0;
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
**Theory.** Assigning `a = b` first would lose the old `a`, so a temporary keeps it. Dividing by `2.0` (a double) makes the whole division a double; `(a + b) / 2` would truncate 5.5 to 5.

**Practice.** `%.1f` prints exactly one decimal place.
<!-- /task -->
