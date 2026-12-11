---
title: Exam: Classes, structs and objects
---

<!-- quiz -->
1. How does C imitate a method?
   - [x] A function whose first parameter is a pointer to the struct
   - [ ] With the class keyword
   - [ ] It cannot
   > C++ passes `this` the same way.
2. What do designated initialisers like `{.qty = 2}` do with other fields?
   - [ ] Leave garbage
   - [x] Set them to zero
   - [ ] Copy qty
   > Partial initialisation zeroes the rest.
3. What is an enum in C?
   - [x] Named integer constants
   - [ ] A string list
   - [ ] A class
   > Each name is an int value.
<!-- /quiz -->

<!-- task -->
## Bank account

Define `typedef struct { char owner[32]; long balance; } Account;` with `void deposit(Account *a, long n)` and `int withdraw(Account *a, long n)` (returns 0 and changes nothing when funds are short). The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.

```c starter
#include <stdio.h>
#include <string.h>

typedef struct {
    char owner[32];
    long balance;
} Account;

// your code here

int main(void) {
    Account acc = {0};
    if (scanf("%31s", acc.owner) != 1) {
        return 1;
    }
    printf("%s: %ld\n", acc.owner, acc.balance);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <string.h>

typedef struct {
    char owner[32];
    long balance;
} Account;

void deposit(Account *a, long n) {
    a->balance += n;
}

int withdraw(Account *a, long n) {
    if (n > a->balance) {
        return 0;
    }
    a->balance -= n;
    return 1;
}

int main(void) {
    Account acc = {0};
    if (scanf("%31s", acc.owner) != 1) {
        return 1;
    }
    char cmd[16];
    long n;
    while (scanf("%15s %ld", cmd, &n) == 2) {
        int ok = 1;
        if (strcmp(cmd, "deposit") == 0) {
            deposit(&acc, n);
        } else {
            ok = withdraw(&acc, n);
        }
        if (ok) {
            printf("ok %ld\n", acc.balance);
        } else {
            printf("error: insufficient funds (%ld)\n", acc.balance);
        }
    }
    printf("%s: %ld\n", acc.owner, acc.balance);
    return 0;
}
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Theory.** Functions that change the account take `Account *` and use `->` to reach the fields; passing the struct by value would change a copy. `withdraw` reports failure through its return value and leaves the balance untouched, so the account can never go negative.

**Practice.** `Account acc = {0};` starts with an empty owner and a zero balance.
<!-- /task -->

<!-- task -->
## Shapes with a tagged union

Define `typedef enum { CIRCLE, RECT, TRIANGLE } Kind;` and a struct holding the kind and its numbers, with functions `area` and `perimeter` that `switch` on the kind. Each line is `circle r`, `rect w h` or `triangle a b c`; print `<kind> area=<a> perimeter=<p>` with two decimals. Use 3.14159265358979 for pi and Heron's formula for the triangle.

```c starter
#include <math.h>
#include <stdio.h>
#include <string.h>

typedef enum { CIRCLE, RECT, TRIANGLE } Kind;

// your code here

int main(void) {
    char kind[16];
    while (scanf("%15s", kind) == 1) {
        printf("%s\n", kind);
        scanf("%*[^\n]");
    }
    return 0;
}
```

```c solution
#include <math.h>
#include <stdio.h>
#include <string.h>

typedef enum { CIRCLE, RECT, TRIANGLE } Kind;

typedef struct {
    Kind kind;
    double a, b, c;
} Shape;

static const double PI = 3.14159265358979;

double area(const Shape *s) {
    switch (s->kind) {
        case CIRCLE: return PI * s->a * s->a;
        case RECT: return s->a * s->b;
        case TRIANGLE: {
            double p = (s->a + s->b + s->c) / 2;
            return sqrt(p * (p - s->a) * (p - s->b) * (p - s->c));
        }
    }
    return 0;
}

double perimeter(const Shape *s) {
    switch (s->kind) {
        case CIRCLE: return 2 * PI * s->a;
        case RECT: return 2 * (s->a + s->b);
        case TRIANGLE: return s->a + s->b + s->c;
    }
    return 0;
}

int main(void) {
    char kind[16];
    while (scanf("%15s", kind) == 1) {
        Shape s = {0};
        if (strcmp(kind, "circle") == 0) {
            s.kind = CIRCLE;
            scanf("%lf", &s.a);
        } else if (strcmp(kind, "rect") == 0) {
            s.kind = RECT;
            scanf("%lf %lf", &s.a, &s.b);
        } else {
            s.kind = TRIANGLE;
            scanf("%lf %lf %lf", &s.a, &s.b, &s.c);
        }
        printf("%s area=%.2f perimeter=%.2f\n", kind, area(&s), perimeter(&s));
    }
    return 0;
}
```

```tests
in:
circle 1
out:
circle area=3.14 perimeter=6.28
---
in:
rect 2 3.5
triangle 3 4 5
out:
rect area=7.00 perimeter=11.00
triangle area=6.00 perimeter=12.00
---
in:
circle 2.5
triangle 2 2 2
out:
circle area=19.63 perimeter=15.71
triangle area=1.73 perimeter=6.00
```

<!-- explain -->
**Theory.** A struct with a `kind` field and a `switch` on it is a **tagged union**, C's version of a class hierarchy with a fixed set of variants. With all enum values handled and no `default`, the compiler (with `-Wswitch`) warns when a new kind is added but not handled. Heron's formula: with `p` the half perimeter, area = √(p(p−a)(p−b)(p−c)).

**Practice.** A block `{ … }` after `case TRIANGLE:` allows declaring a local variable there.
<!-- /task -->
