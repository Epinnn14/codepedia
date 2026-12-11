---
title: Exam: Modules and packages
---

<!-- quiz -->
1. What does a `static` function at file level mean?
   - [x] Visible only inside its .c file
   - [ ] Runs once
   - [ ] Has no parameters
   > C's way of making something private.
2. Which file normally contains `#ifndef MONEY_H`?
   - [x] money.h
   - [ ] money.c
   - [ ] main.c
   > It is the include guard.
3. Why wrap macro parameters in parentheses?
   - [x] Macros paste text, so operators could bind wrongly
   - [ ] Style
   - [ ] Required by the compiler
   > SQUARE(2 + 3) shows why.
<!-- /quiz -->

<!-- task -->
## Temperature module

Write a "module" with public functions `temp_c_to_f`, `temp_f_to_c` and `temp_c_to_k` (all `double -> double`) and a `static` helper `round1` used by all three to round to one decimal. Each input line is a number and a conversion written as `20 C>F`, `68 F>C` or `0 C>K`; print the converted value with one decimal, or `unsupported`.

```c starter
#include <math.h>
#include <stdio.h>
#include <string.h>

/* ---- temp module ---- */
// your code here

/* ---- main ---- */
int main(void) {
    double value;
    char conv[8];
    while (scanf("%lf %7s", &value, conv) == 2) {
        printf("%.1f %s\n", value, conv);
    }
    return 0;
}
```

```c solution
#include <math.h>
#include <stdio.h>
#include <string.h>

/* ---- temp module ---- */
static double round1(double x) {
    return round(x * 10.0) / 10.0;
}

double temp_c_to_f(double c) {
    return round1(c * 9.0 / 5.0 + 32.0);
}

double temp_f_to_c(double f) {
    return round1((f - 32.0) * 5.0 / 9.0);
}

double temp_c_to_k(double c) {
    return round1(c + 273.15);
}

/* ---- main ---- */
int main(void) {
    double value;
    char conv[8];
    while (scanf("%lf %7s", &value, conv) == 2) {
        if (strcmp(conv, "C>F") == 0) {
            printf("%.1f\n", temp_c_to_f(value));
        } else if (strcmp(conv, "F>C") == 0) {
            printf("%.1f\n", temp_f_to_c(value));
        } else if (strcmp(conv, "C>K") == 0) {
            printf("%.1f\n", temp_c_to_k(value));
        } else {
            printf("unsupported\n");
        }
    }
    return 0;
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Theory.** In a real project the three public functions would be declared in `temp.h` and defined in `temp.c`, while `round1` stays `static` inside `temp.c`: other files cannot call it or clash with another `round1`. The `temp_` prefix keeps public names from colliding, since C has no namespaces.

**Practice.** `round` comes from `<math.h>`; multiplying by 10 before rounding keeps one decimal.
<!-- /task -->

<!-- task -->
## Safe macros

Define macros `SQUARE(x)`, `MAX(a, b)` and `CLAMP(x, lo, hi)` that work correctly with expressions as arguments, plus `ARRAY_LEN(a)` for the element count of an array. Each input line has three integers `a b c`. Print `SQUARE(a+b)=<v> MAX(a,b)*2=<v> CLAMP(c,a,b)=<v>` (assume a ≤ b). Finally print `lines <n>` where `n` is the number of lines, collected into an array of up to 10 lines whose length comes from `ARRAY_LEN`.

```c starter
#include <stdio.h>

// your code here

int main(void) {
    int a, b, c;
    while (scanf("%d %d %d", &a, &b, &c) == 3) {
        printf("%d %d %d\n", a, b, c);
    }
    return 0;
}
```

```c solution
#include <stdio.h>

#define SQUARE(x) ((x) * (x))
#define MAX(a, b) ((a) > (b) ? (a) : (b))
#define CLAMP(x, lo, hi) ((x) < (lo) ? (lo) : (x) > (hi) ? (hi) : (x))
#define ARRAY_LEN(a) (sizeof(a) / sizeof((a)[0]))

int main(void) {
    int rows[10][3];
    size_t n = 0;
    int a, b, c;
    while (n < ARRAY_LEN(rows) && scanf("%d %d %d", &a, &b, &c) == 3) {
        rows[n][0] = a;
        rows[n][1] = b;
        rows[n][2] = c;
        n++;
        printf("SQUARE(a+b)=%d MAX(a,b)*2=%d CLAMP(c,a,b)=%d\n", SQUARE(a + b), MAX(a, b) * 2,
               CLAMP(c, a, b));
    }
    printf("lines %zu\n", n);
    return 0;
}
```

```tests
in:
2 3 10
out:
SQUARE(a+b)=25 MAX(a,b)*2=6 CLAMP(c,a,b)=3
lines 1
---
in:
1 5 3
0 0 -1
out:
SQUARE(a+b)=36 MAX(a,b)*2=10 CLAMP(c,a,b)=3
SQUARE(a+b)=0 MAX(a,b)*2=0 CLAMP(c,a,b)=0
lines 2
---
in:
-4 4 -9
out:
SQUARE(a+b)=0 MAX(a,b)*2=8 CLAMP(c,a,b)=-4
lines 1
```

<!-- explain -->
**Theory.** A macro pastes text, so without parentheses `SQUARE(a + b)` becomes `a + b * a + b` and `MAX(a, b) * 2` multiplies only the last branch of the ternary. Wrapping every parameter and the whole body in parentheses fixes both. `ARRAY_LEN` works only on a real array in scope, not on a pointer.

**Practice.** Macros evaluate arguments more than once, so never pass something like `i++` to them; a `static inline` function avoids that.
<!-- /task -->
