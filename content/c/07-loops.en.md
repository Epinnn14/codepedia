---
title: Loops and repetition
level: beginner
minutes: 20
summary: for loops with a counter, while and do-while, break and continue, nested loops, and common loop mistakes such as off-by-one errors.
---

## for

`for (init; condition; step) { … }` is the workhorse: it initialises a counter, checks the condition before each turn, and runs the step after each turn. Declare the counter inside the `for` so it only exists in the loop. Arrays start at index 0, so a loop over `n` items runs while `i < n`.

```c run
#include <stdio.h>

int main(void) {
    for (int i = 0; i < 5; i++) {
        printf("%d ", i);
    }
    printf("\n");
    for (int i = 10; i > 0; i -= 3) {
        printf("%d ", i);
    }
    printf("\n");
    int prices[] = {12000, 5000, 18000, 7500};
    int n = sizeof prices / sizeof prices[0];
    int total = 0;
    for (int i = 0; i < n; i++) {
        total += prices[i];
    }
    printf("%d items, total %d, average %.1f\n", n, total, (double)total / n);
    return 0;
}
```
```output
0 1 2 3 4 
10 7 4 1 
4 items, total 42500, average 10625.0
```

`sizeof prices / sizeof prices[0]` computes the number of elements of an array declared in the same scope. It does **not** work on a pointer, such as an array passed to a function (lesson 9).

## while and do-while

`while (condition)` repeats as long as the condition holds and is the natural choice when you do not know the number of turns in advance. `do { … } while (condition);` checks at the end, so the body runs at least once, which suits menus and retry prompts.

```c run
#include <stdio.h>

int main(void) {
    int balance = 1000000, years = 0;
    while (balance < 2000000) {
        balance += balance * 7 / 100;
        years++;
    }
    printf("doubled after %d years: %d\n", years, balance);

    int n = 0;
    do {
        printf("runs once even though n is %d\n", n);
    } while (n > 0);

    int digits = 0, number = 90210;
    do {
        digits++;
        number /= 10;
    } while (number != 0);
    printf("%d digits\n", digits);
    return 0;
}
```
```output
doubled after 11 years: 2104847
runs once even though n is 0
5 digits
```

Counting digits uses `do-while` so that the number `0` still counts as one digit.

## break, continue and nested loops

`break` leaves the innermost loop immediately; `continue` skips to the next turn. In nested loops `break` only exits the inner one, so to stop everything use a flag, put the loops in a function and `return`, or (sparingly) `goto`.

```c run
#include <stdbool.h>
#include <stdio.h>

int main(void) {
    for (int i = 1; i <= 10; i++) {
        if (i % 3 == 0) {
            continue; // skip multiples of 3
        }
        if (i > 8) {
            break;
        }
        printf("%d ", i);
    }
    printf("\n");

    for (int row = 1; row <= 3; row++) {
        for (int col = 1; col <= 4; col++) {
            printf("%4d", row * col);
        }
        printf("\n");
    }

    int grid[3][3] = {{1, 2, 3}, {4, 0, 6}, {7, 8, 9}};
    bool found = false;
    for (int r = 0; r < 3 && !found; r++) {
        for (int c = 0; c < 3; c++) {
            if (grid[r][c] == 0) {
                printf("zero at row %d col %d\n", r, c);
                found = true;
                break;
            }
        }
    }
    return 0;
}
```
```output
1 2 4 5 7 8 
   1   2   3   4
   2   4   6   8
   3   6   9  12
zero at row 1 col 1
```

The outer loop's condition `r < 3 && !found` is the flag pattern: once the inner loop sets `found`, the outer loop stops too.

<!-- quiz -->
1. How many times does `for (int i = 0; i < 5; i++)` run?
   - [ ] 4
   - [x] 5
   - [ ] 6
   > i takes 0, 1, 2, 3, 4.
2. When is do-while the right choice?
   - [x] When the body must run at least once
   - [ ] Never
   - [ ] For counting up
   > The condition is checked at the end.
3. What does `break` inside an inner loop exit?
   - [ ] Both loops
   - [x] Only the inner loop
   - [ ] The function
   > Use a flag or return to stop the outer one.
4. Does `sizeof arr / sizeof arr[0]` work on an array parameter of a function?
   - [ ] Yes
   - [x] No, the parameter is really a pointer
   - [ ] Only for char arrays
   > Pass the length separately.
<!-- /quiz -->
