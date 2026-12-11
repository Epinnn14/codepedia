---
title: Testing and debugging
level: advanced
minutes: 25
summary: assert, a tiny test framework built from macros, testing edge cases, compiler warnings and sanitizers as early bug finders, and printf debugging with __func__ and __LINE__.
---

## Testing in C

C has no built-in test runner, so projects either use a library (Unity, CMocka, Check, criterion) or a handful of macros. The core idea is the same everywhere: call a function with known inputs, compare the result with the expected value, and report the file and line when they differ. Keep logic in functions that take inputs and return outputs (no printing inside), so they are easy to test.

```c run
#include <stdio.h>
#include <string.h>

static int tests_run = 0, tests_failed = 0;

#define CHECK_EQ_INT(got, want)                                                                    \
    do {                                                                                           \
        int g_ = (got), w_ = (want);                                                               \
        tests_run++;                                                                               \
        if (g_ != w_) {                                                                            \
            tests_failed++;                                                                        \
            printf("FAIL %s:%d: %s is %d, want %d\n", __func__, __LINE__, #got, g_, w_);           \
        }                                                                                          \
    } while (0)

int discount(int price, int percent) {
    return price - price * percent / 100;
}

int count_vowels(const char *s) {
    int n = 0;
    for (; *s; s++) {
        n += strchr("aeiou", *s) != NULL;
    }
    return n;
}

void test_discount(void) {
    CHECK_EQ_INT(discount(50000, 10), 45000);
    CHECK_EQ_INT(discount(1000, 0), 1000);
    CHECK_EQ_INT(discount(999, 50), 499);
}

void test_vowels(void) {
    CHECK_EQ_INT(count_vowels("rendang"), 2);
    CHECK_EQ_INT(count_vowels(""), 0);
    CHECK_EQ_INT(count_vowels("AIR"), 2);
}

int main(void) {
    test_discount();
    test_vowels();
    printf("%d run, %d failed\n", tests_run, tests_failed);
    return tests_failed != 0;
}
```
```output
FAIL test_discount:31: discount(999, 50) is 500, want 499
FAIL test_vowels:37: count_vowels("AIR") is 0, want 2
6 run, 2 failed
```

Two tests fail, and each tells you exactly where and why. `discount(999, 50)` gives 500 because integer division rounds the discount `999 * 50 / 100` down to 499 before subtracting it, so the expectation of 499 was wrong; `count_vowels("AIR")` gives 0 because `strchr` is case-sensitive, so the code is wrong. A failing test always means one of the two, and the message helps you decide which. `#got` turns the expression into a string, and `do { … } while (0)` makes the macro behave like one statement.

## Let the tools find bugs early

- Compile with warnings on: `cc -Wall -Wextra -Werror` catches unused variables, wrong `printf` formats, missing returns and `if (x = 0)`.
- **Sanitizers** add run-time checks on a desktop: `-fsanitize=address` reports out-of-bounds access, use-after-free and leaks with a stack trace; `-fsanitize=undefined` reports signed overflow and bad shifts.
- A debugger (`gdb`, `lldb`) stops at a crash and shows the call stack and variables.

```text
$ cc -Wall -Wextra -g -fsanitize=address,undefined main.c -o main && ./main
==4211==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x602000000014
WRITE of size 4 at 0x602000000014 thread T0
    #0 0x4011d6 in fill main.c:7
    #1 0x401243 in main main.c:13
```

## printf debugging

Printing values at key points is still the fastest way to understand a misbehaving loop. Print to `stderr` so it does not mix with real output, and include `__func__` and `__LINE__` so you know where each line came from. A small macro that you can switch off keeps these prints out of release builds.

```c run
#include <stdio.h>

#define DEBUG 1
#if DEBUG
#define TRACE(...) (fprintf(stderr, "[%s:%d] ", __func__, __LINE__), fprintf(stderr, __VA_ARGS__))
#else
#define TRACE(...) ((void)0)
#endif

int digit_sum(int n) {
    int sum = 0;
    while (n > 0) {
        TRACE("n=%d sum=%d\n", n, sum);
        sum += n % 10;
        n /= 10;
    }
    return sum;
}

int main(void) {
    printf("digit sum of 4096 is %d\n", digit_sum(4096));
    return 0;
}
```
```output
digit sum of 4096 is 19
[digit_sum:13] n=4096 sum=0
[digit_sum:13] n=409 sum=6
[digit_sum:13] n=40 sum=15
[digit_sum:13] n=4 sum=15
```

Setting `DEBUG` to 0 turns every `TRACE` into nothing, with no cost at run time. The trace lines appear after the result here because standard error is shown after standard output.

<!-- quiz -->
1. Does standard C include a unit-test framework?
   - [ ] Yes
   - [x] No, use a library or a few macros
   - [ ] Only assert.h is enough for reports
   > Unity, CMocka and Check are common.
2. What does `#got` do inside a macro?
   - [x] Turns the argument's source text into a string
   - [ ] Comments it out
   - [ ] Counts it
   > It prints the expression that failed.
3. What does `-fsanitize=address` catch?
   - [x] Out-of-bounds access, use-after-free and leaks
   - [ ] Syntax errors
   - [ ] Slow code
   > It adds checks at run time.
4. Why print debug lines to stderr?
   - [x] They stay separate from the real output
   - [ ] stderr is faster
   - [ ] stdout cannot print numbers
   > Programs reading your output are not confused.
<!-- /quiz -->
