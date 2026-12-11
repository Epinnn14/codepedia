---
title: Exam: Functions
---

<!-- quiz -->
1. Why write a prototype above main?
   - [x] So main can call a function defined below it
   - [ ] For speed
   - [ ] It is required for every function
   > A function must be declared before use.
2. How does a C function return two results?
   - [x] Through pointer parameters, or by returning a struct
   - [ ] return a, b;
   - [ ] It cannot
   > The caller passes &x for each output.
3. What does `const int *values` promise?
   - [x] The function will not change the ints through this pointer
   - [ ] The pointer never moves
   - [ ] Nothing
   > The compiler rejects writes through it.
<!-- /quiz -->

<!-- task -->
## Prime checker

Write `bool is_prime(long long n)` and use it: for each input line `n` print `<n> prime` or `<n> not prime`. After all lines, print `primes: <count>`.

```c starter
#include <stdbool.h>
#include <stdio.h>

bool is_prime(long long n) {
    // your code here
    return n == 2;
}

int main(void) {
    long long n;
    while (scanf("%lld", &n) == 1) {
        printf("%lld %d\n", n, is_prime(n));
    }
    return 0;
}
```

```c solution
#include <stdbool.h>
#include <stdio.h>

bool is_prime(long long n) {
    if (n < 2) {
        return false;
    }
    for (long long d = 2; d * d <= n; d++) {
        if (n % d == 0) {
            return false;
        }
    }
    return true;
}

int main(void) {
    long long n;
    int count = 0;
    while (scanf("%lld", &n) == 1) {
        if (is_prime(n)) {
            count++;
            printf("%lld prime\n", n);
        } else {
            printf("%lld not prime\n", n);
        }
    }
    printf("primes: %d\n", count);
    return 0;
}
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Theory.** Any divisor above √n pairs with one below √n, so testing while `d * d <= n` is enough: about 31 623 tries for 1 000 000 007. Returning early as soon as a divisor is found keeps the function short.

**Practice.** Handle 0 and 1 first, and use `long long` for `d * d` so it cannot overflow near the top of the range.
<!-- /task -->

<!-- task -->
## Min, max and mean

Write `int stats(const int *values, size_t n, int *min, int *max, double *mean)` that fills the three outputs and returns 1, or returns 0 for an empty array. The first input line is a count `n`, the second has `n` integers (n may be 0, at most 100). Print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.

```c starter
#include <stdio.h>

int stats(const int *values, size_t n, int *min, int *max, double *mean) {
    // your code here
    return 0;
}

int main(void) {
    size_t n;
    int values[100];
    if (scanf("%zu", &n) != 1 || n > 100) {
        return 1;
    }
    for (size_t i = 0; i < n; i++) {
        scanf("%d", &values[i]);
    }
    int lo, hi;
    double mean;
    printf("%d\n", stats(values, n, &lo, &hi, &mean));
    return 0;
}
```

```c solution
#include <stdio.h>

int stats(const int *values, size_t n, int *min, int *max, double *mean) {
    if (n == 0) {
        return 0;
    }
    long sum = 0;
    *min = *max = values[0];
    for (size_t i = 0; i < n; i++) {
        if (values[i] < *min) {
            *min = values[i];
        }
        if (values[i] > *max) {
            *max = values[i];
        }
        sum += values[i];
    }
    *mean = (double)sum / n;
    return 1;
}

int main(void) {
    size_t n;
    int values[100];
    if (scanf("%zu", &n) != 1 || n > 100) {
        return 1;
    }
    for (size_t i = 0; i < n; i++) {
        scanf("%d", &values[i]);
    }
    int lo, hi;
    double mean;
    if (stats(values, n, &lo, &hi, &mean)) {
        printf("min=%d max=%d mean=%.1f\n", lo, hi, mean);
    } else {
        printf("empty\n");
    }
    return 0;
}
```

```tests
in:
3
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
2
-5 5
out:
min=-5 max=5 mean=0.0
---
in:
0
out:
empty
```

<!-- explain -->
**Theory.** C returns one value, so the three results go out through pointers the caller provides, and the return value says whether they are valid. `const int *` lets the function read the array without being able to change it. Casting `sum` to `double` before dividing keeps the fraction.

**Practice.** Starting `min` and `max` at the first element avoids magic starting values like `INT_MAX`.
<!-- /task -->
