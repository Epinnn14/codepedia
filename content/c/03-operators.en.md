---
title: Operators and expressions
level: beginner
minutes: 20
summary: Arithmetic and integer division, %, ++ and compound assignment, comparison and logical operators with short-circuiting, bitwise operators, and overflow.
---

## Arithmetic

`+ - * /` work as expected, with one catch: dividing two integers truncates toward zero. `%` gives the remainder and takes the sign of the left operand. `x += 5` is short for `x = x + 5`, and `x++` adds one. Use `++` as a statement on its own line; combining it with other reads of the same variable in one expression is undefined behaviour.

```c run
#include <math.h>
#include <stdio.h>

int main(void) {
    printf("%d %d %d %d %d\n", 17 + 5, 17 - 5, 17 * 5, 17 / 5, 17 % 5);
    printf("%d %d %d\n", -7 / 2, -7 % 2, 7 % -2);
    printf("%.2f %.1f %.0f\n", 17 / 5.0, pow(2, 10), sqrt(81));
    int stock = 10;
    stock -= 3;
    stock *= 2;
    stock++;
    printf("%d\n", stock);
    int seconds = 3725;
    printf("%d:%02d:%02d\n", seconds / 3600, seconds % 3600 / 60, seconds % 60);
    return 0;
}
```
```output
22 12 85 3 2
-3 -1 1
3.40 1024.0 9
15
1:02:05
```

`pow` and `sqrt` come from `<math.h>` and work on `double`. `%02d` pads a number with zeros to two digits, handy for clocks.

## Comparison and logic

Comparisons (`== != < > <= >=`) produce `1` for true and `0` for false. `&&`, `||` and `!` combine them and **short-circuit**: in `a && b`, `b` is not evaluated when `a` is false, which makes guards like `n != 0 && total / n > 10` safe. In conditions, zero means false and any other value means true.

```c run
#include <stdio.h>

int main(void) {
    int age = 20, n = 0, total = 50;
    printf("%d %d %d\n", age >= 18, age == 21, age != 21);
    printf("%d %d %d\n", age > 18 && age < 30, age < 13 || age > 60, !(age > 18));
    if (n != 0 && total / n > 10) { // safe: the division never runs when n is 0
        printf("high average\n");
    } else {
        printf("no average\n");
    }
    int x = 5;
    if (x = 0) { // a classic bug: assignment, not comparison
        printf("never\n");
    }
    printf("x is now %d\n", x);
    return 0;
}
```
```output
1 0 1
1 0 0
no average
x is now 0
```

`if (x = 0)` assigns 0 and then tests it, so the branch never runs and `x` is changed. Compiling with `-Wall` flags this line with a warning, one more reason to read warnings.

## Bitwise operators and overflow

`& | ^ ~ << >>` work on the individual bits of integers; they are used for flags, masks and fast multiplication by powers of two. Unsigned integers **wrap around** on overflow (255 + 1 is 0 in an 8-bit `unsigned char`). Signed overflow is undefined behaviour, so check before you compute when values can grow large.

```c run
#include <limits.h>
#include <stdio.h>

enum { READ = 1, WRITE = 2, EXEC = 4 };

int main(void) {
    int perms = READ | WRITE;
    printf("%d %d %d\n", perms, (perms & WRITE) != 0, (perms & EXEC) != 0);
    perms &= ~WRITE; // clear one flag
    printf("%d %d %d\n", perms, 1 << 10, 0x2A ^ 0xFF);

    unsigned char level = 255;
    level++;
    printf("wrapped to %d\n", level);

    int big = INT_MAX - 5, step = 10;
    if (big > INT_MAX - step) {
        printf("adding %d would overflow\n", step);
    } else {
        printf("%d\n", big + step);
    }
    return 0;
}
```
```output
3 1 0
1 1024 213
wrapped to 0
adding 10 would overflow
```

The check `big > INT_MAX - step` rearranges `big + step > INT_MAX` so that the test itself cannot overflow.

<!-- quiz -->
1. What is `-7 / 2` in C?
   - [ ] -4
   - [x] -3
   - [ ] -3.5
   > Integer division truncates toward zero.
2. Why is `n != 0 && total / n > 10` safe when n is 0?
   - [x] && short-circuits, so the division is skipped
   - [ ] Division by zero gives 0
   - [ ] It is not safe
   > The right side runs only if the left is true.
3. What does `if (x = 0)` do?
   - [ ] Compares x with 0
   - [x] Assigns 0 to x, and the condition is false
   - [ ] A syntax error
   > Use == to compare.
4. What happens when an `unsigned char` holding 255 is incremented?
   - [ ] It becomes 256
   - [x] It wraps to 0
   - [ ] Undefined behaviour
   > Unsigned arithmetic wraps; signed overflow is undefined.
<!-- /quiz -->
