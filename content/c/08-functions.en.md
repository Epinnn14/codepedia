---
title: Functions
level: beginner
minutes: 25
summary: Declaring and defining functions, prototypes, parameters passed by value, returning results through pointers, static local variables, recursion and the call stack.
---

## Defining a function

A function has a return type, a name, typed parameters and a body: `int add(int a, int b) { return a + b; }`. `void` means it returns nothing; `(void)` in the parameter list means it takes nothing. A function must be declared before it is called, so either define it above `main` or write a **prototype** (the first line followed by `;`) at the top. Headers like `<stdio.h>` are mostly prototypes.

<!-- diagram: call-stack -->

```c run
#include <stdio.h>

double with_tax(double price, double rate); // prototype
void print_line(const char *label, double value);

int main(void) {
    print_line("tea", with_tax(5000, 0.11));
    print_line("rice", with_tax(12500, 0.11));
    return 0;
}

double with_tax(double price, double rate) {
    return price * (1 + rate);
}

void print_line(const char *label, double value) {
    printf("%-6s %10.2f\n", label, value);
}
```
```output
tea       5550.00
rice     13875.00
```

## Pass by value

C copies every argument into the function's parameter. Changing the parameter changes the copy, not the caller's variable. To let a function change a variable, pass its **address** with `&` and have the function take a pointer (`int *`); writing through `*p` changes the original. The same trick returns more than one result.

```c run
#include <stdio.h>

void try_reset(int n) {
    n = 0; // changes the copy only
}

void reset(int *n) {
    *n = 0; // writes to the caller's variable
}

void min_max(const int *values, int count, int *lo, int *hi) {
    *lo = *hi = values[0];
    for (int i = 1; i < count; i++) {
        if (values[i] < *lo) {
            *lo = values[i];
        }
        if (values[i] > *hi) {
            *hi = values[i];
        }
    }
}

int main(void) {
    int score = 42;
    try_reset(score);
    printf("%d\n", score);
    reset(&score);
    printf("%d\n", score);

    int data[] = {7, 3, 9, 4};
    int lo, hi;
    min_max(data, 4, &lo, &hi);
    printf("min %d max %d\n", lo, hi);
    return 0;
}
```
```output
42
0
min 3 max 9
```

`const int *values` promises the function will not change the array, and the compiler enforces it.

## static locals and recursion

A local variable marked `static` keeps its value between calls (it lives for the whole program but is visible only inside the function). A function may call itself: **recursion** fits problems that contain smaller copies of themselves. Each call gets its own frame on the call stack, so very deep recursion runs out of stack; prefer loops when a loop is just as clear.

```c run
#include <stdio.h>

int next_ticket(void) {
    static int counter = 0; // initialised once
    counter++;
    return counter;
}

long long factorial(int n) {
    if (n <= 1) {
        return 1; // base case stops the recursion
    }
    return n * factorial(n - 1);
}

int gcd(int a, int b) {
    return b == 0 ? a : gcd(b, a % b);
}

int main(void) {
    printf("%d %d %d\n", next_ticket(), next_ticket(), next_ticket());
    printf("%lld %lld\n", factorial(5), factorial(20));
    printf("%d\n", gcd(84, 36));
    return 0;
}
```
```output
1 2 3
120 2432902008176640000
12
```

C does not specify the order in which function arguments are evaluated: clang (used here) runs the three `next_ticket()` calls left to right, while gcc usually prints `3 2 1`. When calls have side effects, make them in separate statements. `factorial(20)` needs `long long`: it is about 2.4 × 10¹⁸.

<!-- quiz -->
1. What is a function prototype?
   - [x] A declaration of the signature, ending with `;`
   - [ ] A draft function
   - [ ] A macro
   > It lets you call a function defined later.
2. Can a function change its caller's `int` passed as `f(x)`?
   - [ ] Yes
   - [x] No, it gets a copy; pass `&x` instead
   - [ ] Only if x is global
   > C is pass by value.
3. What does `static int counter = 0;` inside a function do?
   - [ ] Resets counter on every call
   - [x] Keeps counter's value between calls
   - [ ] Makes it a constant
   > Initialised once, lives for the whole program.
4. What stops a recursive function?
   - [x] A base case that returns without recursing
   - [ ] The compiler
   - [ ] Nothing
   > Without it the stack overflows.
<!-- /quiz -->
