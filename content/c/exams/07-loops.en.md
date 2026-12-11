---
title: Exam: Loops and repetition
---

<!-- quiz -->
1. What does `continue` do in a for loop?
   - [ ] Leaves the loop
   - [x] Skips to the step and the next check
   - [ ] Restarts from i = 0
   > The i++ still runs.
2. Which loop always runs its body at least once?
   - [ ] for
   - [ ] while
   - [x] do-while
   > It checks at the end.
3. What is wrong with `for (int i = 0; i <= n; i++) a[i] = 0;` for an array of n ints?
   - [ ] Nothing
   - [x] It writes a[n], one past the end
   - [ ] It skips a[0]
   > Use i < n.
<!-- /quiz -->

<!-- task -->
## Multiplication table

Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.

```c starter
#include <stdio.h>

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) {
        return 1;
    }
    // your code here
    printf("%d\n", n);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) {
        return 1;
    }
    for (int row = 1; row <= n; row++) {
        for (int col = 1; col <= n; col++) {
            printf("%4d", row * col);
        }
        printf("\n");
    }
    return 0;
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Theory.** The inner loop runs completely for each turn of the outer loop, so the body runs n × n times. Counting from 1 with `<=` matches the table's numbers directly.

**Practice.** `%4d` keeps the columns straight; the newline goes after the inner loop, not inside it.
<!-- /task -->

<!-- task -->
## Collatz steps

Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`. Values can grow beyond 2 billion.

```c starter
#include <stdio.h>

int main(void) {
    long long start;
    while (scanf("%lld", &start) == 1) {
        // your code here
        printf("%lld\n", start);
    }
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    long long start;
    while (scanf("%lld", &start) == 1) {
        long long n = start, peak = start;
        int steps = 0;
        while (n != 1) {
            n = n % 2 == 0 ? n / 2 : 3 * n + 1;
            steps++;
            if (n > peak) {
                peak = n;
            }
        }
        printf("%lld: %d steps, peak %lld\n", start, steps, peak);
    }
    return 0;
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Theory.** `while` fits when the number of turns is unknown; its condition is checked before each turn, so `1` takes zero steps. A running maximum starts at the first value and is updated after each step.

**Practice.** `long long` gives room for large peaks; `int` could overflow for some starts.
<!-- /task -->
