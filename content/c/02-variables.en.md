---
title: Variables, values and types
level: beginner
minutes: 20
summary: Declaring and initialising variables, int, double, char and bool, sizeof and integer ranges, const and #define, and how values are converted.
---

## Declaring variables

A variable has a type, a name and, ideally, a starting value: `int count = 3;`. The type fixes how many bytes the variable uses and what operations make sense. A local variable that is declared without a value holds garbage until you assign one, so always initialise.

- `int`: whole numbers, here from about -2.1 to 2.1 billion.
- `double`: decimal numbers with about 15 significant digits.
- `char`: one byte, used for characters such as `'A'`.
- `bool` (from `<stdbool.h>`): `true` or `false`, which are just 1 and 0.

```c run
#include <stdbool.h>
#include <stdio.h>

int main(void) {
    int count = 3;
    count = count + 1;
    double price = 12500.50;
    char grade = 'A';
    bool paid = true;
    printf("%d %.2f %c %d\n", count, price, grade, paid);
    printf("%c is stored as %d\n", grade, grade);
    int a = 7, b = 2; // two variables in one declaration
    printf("%d %d\n", a, b);
    return 0;
}
```
```output
4 12500.50 A 1
A is stored as 65
7 2
```

A `char` is a small integer: `'A'` is 65 in ASCII, so printing it with `%d` shows the number. `bool` prints as `1` because `printf` has no special format for it.

## Sizes and ranges

`sizeof` gives the size of a type or variable in bytes. `<stdint.h>` provides fixed-size types such as `int32_t` and `int64_t` when the exact size matters, and `<limits.h>` holds the limits like `INT_MAX`.

```c run
#include <limits.h>
#include <stdint.h>
#include <stdio.h>

int main(void) {
    printf("char %zu, int %zu, long %zu, long long %zu, double %zu\n", sizeof(char), sizeof(int),
           sizeof(long), sizeof(long long), sizeof(double));
    printf("int from %d to %d\n", INT_MIN, INT_MAX);
    int64_t population = 8100000000; // too big for int
    uint8_t level = 255;             // unsigned: 0 to 255
    printf("%lld %u\n", (long long)population, level);
    return 0;
}
```
```output
char 1, int 4, long 4, long long 8, double 8
int from -2147483648 to 2147483647
8100000000 255
```

`%zu` prints a `size_t`, the unsigned type `sizeof` returns. On a 64-bit desktop `long` is usually 8 bytes; here it is 4, which is exactly why portable code uses `int64_t` when it needs 64 bits.

## Constants

`const int MAX = 100;` makes a variable read-only: assigning to it is a compile error. Older code uses the preprocessor instead: `#define TAX_RATE 0.11` replaces the text `TAX_RATE` before compiling. Prefer `const` (it has a type and a scope) and keep `#define` for things like array sizes in older code.

```c run
#include <stdio.h>

#define TAX_RATE 0.11
const int MAX_USERS = 100;

int main(void) {
    const double price = 20000;
    printf("%.0f %d\n", price * (1 + TAX_RATE), MAX_USERS);

    // conversions
    int whole = 7 / 2;         // integer division: 3
    double exact = 7 / 2.0;    // one double operand: 3.5
    int truncated = (int)9.99; // a cast drops the fraction: 9
    double ratio = (double)1 / 3;
    printf("%d %.1f %d %.4f\n", whole, exact, truncated, ratio);
    return 0;
}
```
```output
22200 100
3 3.5 9 0.3333
```

## Conversions

C converts between number types **silently**: when an `int` meets a `double`, the `int` becomes a `double` first; assigning a `double` to an `int` drops the fraction. A **cast** like `(double)1` makes the conversion explicit. The classic bug is `1 / 3`, which is `0` because both operands are integers.

<!-- quiz -->
1. What does an uninitialised local `int x;` contain?
   - [ ] 0
   - [x] Garbage: whatever was in memory
   - [ ] A compile error
   > Always give variables a starting value.
2. What does `sizeof(int)` return here?
   - [ ] 2
   - [x] 4
   - [ ] 8
   > Use int64_t when you need 8 bytes.
3. What is `7 / 2` in C?
   - [ ] 3.5
   - [x] 3
   - [ ] 4
   > Both operands are ints, so the fraction is dropped.
4. Why prefer `const` over `#define` for a constant?
   - [x] const has a type and a scope
   - [ ] #define is slower
   - [ ] There is no difference
   > #define is plain text replacement.
<!-- /quiz -->
