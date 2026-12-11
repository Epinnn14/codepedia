---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. Why does a test macro print `__LINE__`?
   - [x] To show exactly which check failed
   - [ ] For speed
   - [ ] It is required
   > Along with the expression and both values.
2. What does `do { … } while (0)` in a macro achieve?
   - [x] The macro behaves like a single statement, safe inside if/else
   - [ ] It loops forever
   - [ ] Nothing
   > A classic macro idiom.
3. Which flags make the compiler report likely bugs?
   - [x] `-Wall -Wextra`
   - [ ] `-O3`
   - [ ] `-c`
   > Add -Werror to make them fatal.
<!-- /quiz -->

<!-- task -->
## Fix the bill splitter

`split_bill(total, people, shares)` should fill `shares` with each person's share, where the first `total % people` people pay one more, so the shares add up to the total; it returns -1 for 0 people and 0 otherwise. The starter has a buggy version and a test runner that prints `tests <passed>/<run>`. Fix the function so all tests pass. Then, for each input line `total people` (people at most 20), print the shares separated by spaces or `error: no people`. The runner's line must stay first.

```c starter
#include <stdio.h>

int split_bill(long total, int people, long *shares) {
    // your code here
    for (int i = 0; i < people; i++) {
        shares[i] = total / people;
    }
    return 0;
}

static int run = 0, passed = 0;

void check_split(long total, int people, const long *want, int want_status) {
    long got[20] = {0};
    int status = split_bill(total, people, got);
    int ok = status == want_status;
    for (int i = 0; ok && status == 0 && i < people; i++) {
        ok = got[i] == want[i];
    }
    run++;
    passed += ok;
}

int main(void) {
    check_split(100, 4, (long[]){25, 25, 25, 25}, 0);
    check_split(10, 3, (long[]){4, 3, 3}, 0);
    check_split(5, 0, NULL, -1);
    printf("tests %d/%d\n", passed, run);
    return 0;
}
```

```c solution
#include <stdio.h>

int split_bill(long total, int people, long *shares) {
    if (people <= 0) {
        return -1;
    }
    long base = total / people, extra = total % people;
    for (int i = 0; i < people; i++) {
        shares[i] = base + (i < extra ? 1 : 0);
    }
    return 0;
}

static int run = 0, passed = 0;

void check_split(long total, int people, const long *want, int want_status) {
    long got[20] = {0};
    int status = split_bill(total, people, got);
    int ok = status == want_status;
    for (int i = 0; ok && status == 0 && i < people; i++) {
        ok = got[i] == want[i];
    }
    run++;
    passed += ok;
}

int main(void) {
    check_split(100, 4, (long[]){25, 25, 25, 25}, 0);
    check_split(10, 3, (long[]){4, 3, 3}, 0);
    check_split(5, 0, NULL, -1);
    printf("tests %d/%d\n", passed, run);

    long total;
    int people;
    while (scanf("%ld %d", &total, &people) == 2) {
        long shares[20];
        if (split_bill(total, people, shares) != 0) {
            printf("error: no people\n");
            continue;
        }
        for (int i = 0; i < people; i++) {
            printf("%ld%s", shares[i], i + 1 < people ? " " : "\n");
        }
    }
    return 0;
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Theory.** The buggy version only divides, so 10 / 3 gives three shares of 3 and one rupiah disappears; with 0 people it divides by zero, which is undefined behaviour. The tests encode both rules: the shares add up to the total, and zero people is an error reported through the return value. Distributing the remainder to the first `total % people` people fixes the sum.

**Practice.** Write the edge cases as tests before fixing; when the runner prints `tests 3/3`, the function matches the specification.
<!-- /task -->

<!-- task -->
## Check macro

Write a macro `CHECK(name, got, want)` that prints `ok <name>` when the two `long long` values are equal, or `FAIL <name>: got <got>, want <want>`, and updates passed and failed counters. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it, use `CHECK`, and finish with `<passed> passed, <failed> failed`.

```c starter
#include <stdio.h>

static int passed = 0, failed = 0;

// your code here

int main(void) {
    char name[32];
    long long a, b, want;
    char op;
    while (scanf("%31s %lld%c%lld %lld", name, &a, &op, &b, &want) == 5) {
        printf("%s\n", name);
    }
    return 0;
}
```

```c solution
#include <stdio.h>

static int passed = 0, failed = 0;

#define CHECK(name, got, want)                                                                     \
    do {                                                                                           \
        long long g_ = (got), w_ = (want);                                                         \
        if (g_ == w_) {                                                                            \
            passed++;                                                                              \
            printf("ok %s\n", (name));                                                             \
        } else {                                                                                   \
            failed++;                                                                              \
            printf("FAIL %s: got %lld, want %lld\n", (name), g_, w_);                              \
        }                                                                                          \
    } while (0)

long long eval(long long a, char op, long long b) {
    switch (op) {
        case '+': return a + b;
        case '-': return a - b;
        default: return a * b;
    }
}

int main(void) {
    char name[32];
    long long a, b, want;
    char op;
    while (scanf("%31s %lld%c%lld %lld", name, &a, &op, &b, &want) == 5) {
        CHECK(name, eval(a, op, b), want);
    }
    printf("%d passed, %d failed\n", passed, failed);
    return 0;
}
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Theory.** A test check compares, reports both values on failure and counts the result, which is what `assert_eq` in other languages does without stopping the program. Storing `got` and `want` in local variables evaluates each argument exactly once; `do { … } while (0)` makes the macro a single statement.

**Practice.** `%lld%c%lld` reads `10-15` as 10, `-`, 15, and `-3+1` as -3, `+`, 1. `long long` holds 10¹⁰.
<!-- /task -->
