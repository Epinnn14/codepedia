---
title: Functional programming
level: advanced
minutes: 25
summary: Passing functions as arguments, writing map, filter and reduce over arrays, callbacks with a context pointer instead of closures, and composing small functions.
---

## Functions as values

C functions are not closures, but function pointers still let you pass behaviour as an argument. With them you can write the classic higher-order helpers yourself: **map** applies a function to every element, **filter** keeps the elements a predicate accepts, and **reduce** folds them into one value. Each step does one thing and can be tested alone.

<!-- diagram: pipeline -->

```c run
#include <stdbool.h>
#include <stdio.h>

void map(const int *in, int *out, size_t n, int (*f)(int)) {
    for (size_t i = 0; i < n; i++) {
        out[i] = f(in[i]);
    }
}

size_t filter(const int *in, int *out, size_t n, bool (*keep)(int)) {
    size_t k = 0;
    for (size_t i = 0; i < n; i++) {
        if (keep(in[i])) {
            out[k++] = in[i];
        }
    }
    return k;
}

long reduce(const int *in, size_t n, long start, long (*f)(long, int)) {
    long acc = start;
    for (size_t i = 0; i < n; i++) {
        acc = f(acc, in[i]);
    }
    return acc;
}

int square(int x) {
    return x * x;
}
bool is_even(int x) {
    return x % 2 == 0;
}
long sum(long acc, int x) {
    return acc + x;
}

void print(const char *label, const int *a, size_t n) {
    printf("%s:", label);
    for (size_t i = 0; i < n; i++) {
        printf(" %d", a[i]);
    }
    printf("\n");
}

int main(void) {
    int nums[] = {1, 2, 3, 4, 5, 6};
    int squares[6], evens[6];
    map(nums, squares, 6, square);
    size_t k = filter(squares, evens, 6, is_even);
    print("squares", squares, 6);
    print("even squares", evens, k);
    printf("sum %ld\n", reduce(evens, k, 0, sum));
    return 0;
}
```
```output
squares: 1 4 9 16 25 36
even squares: 4 16 36
sum 56
```

The caller owns the output arrays and `filter` returns how many it filled, so no memory is allocated behind the caller's back.

## Callbacks with context

A closure captures variables from where it was written. C callbacks cannot, so libraries pass an extra `void *context` (often called `user_data`) to every call; the callback casts it back to the type it expects. This is how you get "add 7 to everything" or "keep values above a threshold" without global variables.

```c run
#include <stdbool.h>
#include <stdio.h>

typedef bool (*Predicate)(int value, void *ctx);

size_t count_if(const int *a, size_t n, Predicate p, void *ctx) {
    size_t c = 0;
    for (size_t i = 0; i < n; i++) {
        c += p(a[i], ctx);
    }
    return c;
}

bool above(int value, void *ctx) {
    return value > *(int *)ctx;
}

typedef struct {
    int lo, hi;
} Range;

bool in_range(int value, void *ctx) {
    const Range *r = ctx;
    return value >= r->lo && value <= r->hi;
}

void for_each(const int *a, size_t n, void (*f)(int, void *), void *ctx) {
    for (size_t i = 0; i < n; i++) {
        f(a[i], ctx);
    }
}

void running_total(int value, void *ctx) {
    long *total = ctx;
    *total += value;
    printf("%ld ", *total);
}

int main(void) {
    int temps[] = {29, 31, 30, 35, 34, 28};
    int limit = 30;
    Range comfy = {28, 31};
    printf("above %d: %zu\n", limit, count_if(temps, 6, above, &limit));
    printf("in %d..%d: %zu\n", comfy.lo, comfy.hi, count_if(temps, 6, in_range, &comfy));
    long total = 0;
    for_each(temps, 6, running_total, &total);
    printf("\nfinal %ld\n", total);
    return 0;
}
```
```output
above 30: 3
in 28..31: 4
29 60 90 125 159 187 
final 187
```

`running_total` changes state through its context, the C version of a closure with a mutable captured variable.

## Composing functions

A pipeline can also be data: an array of function pointers applied in order. Changing the behaviour then means changing the array, not the code that runs it.

```c run
#include <stdio.h>

typedef double (*Step)(double);

double add_tax(double x) {
    return x * 1.11;
}
double round_hundred(double x) {
    return (long)(x / 100 + 0.5) * 100.0;
}
double minus_voucher(double x) {
    return x > 10000 ? x - 10000 : 0;
}

double run(double x, const Step *steps, size_t n) {
    for (size_t i = 0; i < n; i++) {
        x = steps[i](x);
    }
    return x;
}

int main(void) {
    Step checkout[] = {minus_voucher, add_tax, round_hundred};
    Step other_order[] = {add_tax, round_hundred, minus_voucher};
    double prices[] = {25000, 8000, 123456};
    for (int i = 0; i < 3; i++) {
        printf("%9.0f -> %9.0f | %9.0f\n", prices[i], run(prices[i], checkout, 3),
               run(prices[i], other_order, 3));
    }
    return 0;
}
```
```output
    25000 ->     16700 |     17800
     8000 ->         0 |         0
   123456 ->    125900 |    127000
```

The same three steps in a different order give different totals, which is easy to see and to test when the order is a list of functions.

<!-- quiz -->
1. What does a filter function need from the caller in C?
   - [x] Input, output buffer, length and a predicate function
   - [ ] A lambda
   - [ ] Nothing
   > It returns how many items it kept.
2. Why do C callbacks often take a `void *ctx`?
   - [x] To carry extra data, since C has no closures
   - [ ] For speed
   - [ ] It is required by the compiler
   > The callback casts it back to the real type.
3. What does reduce do?
   - [x] Folds all elements into one value
   - [ ] Removes elements
   - [ ] Sorts
   > Sum, product and max are reductions.
4. What is `Step checkout[]` in the last example?
   - [x] An array of function pointers applied in order
   - [ ] A list of numbers
   - [ ] A macro
   > Behaviour stored as data.
<!-- /quiz -->
