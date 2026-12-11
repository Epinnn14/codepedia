---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What C is for, main and printf, #include, compiling before running, reading compiler errors, and why undefined behaviour matters.
---

## What C is

C is a small, compiled language from 1972 that still runs most of the world's software underneath: operating system kernels (Linux, Windows, macOS), databases (SQLite, PostgreSQL), language runtimes (CPython, PHP, Ruby), embedded devices and drivers. It gives you direct control over memory and very little help: no classes, no exceptions, no garbage collector, no bounds checks. Learning C shows you what the higher-level languages do for you.

On this page your program is compiled by the real `clang` compiler built for WebAssembly and run in your browser. Here `int` is 32 bits and pointers and `long` are 32 bits too, as on a 32-bit machine.

<!-- diagram: how-code-runs -->

## Your first program

Every C program starts in `int main(void)`. `#include <stdio.h>` brings in the declarations for standard input and output, including `printf`. `printf` prints formatted text: `%d` is replaced by an `int`, `%s` by a string, and `\n` ends the line. Returning `0` from `main` tells the operating system the program succeeded.

```c run
#include <stdio.h>

int main(void) {
    printf("hello what can we build now?\n");
    int year = 2026;
    printf("%d lessons in %d\n", 20, year);
    printf("no newline, ");
    printf("then one\n");
    puts("puts adds the newline itself");
    return 0;
}
```
```output
hello what can we build now?
20 lessons in 2026
no newline, then one
puts adds the newline itself
```

Statements end with `;` and blocks are wrapped in `{ }`. Forgetting `\n` leaves the cursor on the same line, which is why the third and fourth `printf` print one line together.

## Comments

`//` comments run to the end of the line; `/* … */` comments can span several lines. Comments are removed before compiling, so they cost nothing at run time.

## Compile errors and warnings

C is compiled to machine code before it runs. The compiler checks syntax and types; when it refuses, it prints the file, line and column, then the problem. With `-Wall` it also prints **warnings** for code that compiles but is probably wrong: treat them as errors. (This page shows errors only, so the warnings mentioned in these lessons appear when you compile on your own machine.)

```c run
#include <stdio.h>

/* Adds 11% tax to a price in rupiah. */
int with_tax(int price) {
    return price + price * 11 / 100;
}

int main(void) {
    printf("start\n");
    int total = with_tax(12500) // the semicolon is missing
        printf("%d\n", total);
    return 0;
}
```
```output
main.c:10:32: error: expected ';' at end of declaration
   10 |     int total = with_tax(12500) // the semicolon is missing
      |                                ^
      |                                ;
1 error generated.
```

Read the message from the top: `main.c:10:32` means file, line, column, and `expected ';'` says what the compiler wanted; the caret line even shows where the semicolon belongs. Notice that `start` is not printed: nothing runs until the whole program compiles.

## Undefined behaviour

Some mistakes are not caught at all. Reading past the end of an array, using a variable before giving it a value or overflowing a signed integer is **undefined behaviour**: the C standard says nothing about what happens, so the program may print garbage, crash, or seem to work. That is why C programmers lean on warnings, `assert` and careful habits. An `assert` stops the program with a message when its condition is false.

```c run
#include <assert.h>
#include <stdio.h>

int main(void) {
    int scores[3] = {90, 75, 60};
    int count = 3;
    printf("first %d, last %d\n", scores[0], scores[count - 1]);
    int index = 3;
    assert(index < count); // stops here instead of reading past the end
    printf("never printed %d\n", scores[index]);
    return 0;
}
```
```output
first 90, last 60
Assertion failed: index < count (/project/main.c: main: 9)
```

The assertion message goes to standard error and names the condition, the file, the function and the line. Without the `assert`, `scores[3]` would read whatever memory happens to follow the array.

<!-- quiz -->
1. Where does a C program start?
   - [x] At `int main(void)`
   - [ ] At the first line
   - [ ] At `#include`
   > main returns an int status.
2. What does `#include <stdio.h>` provide?
   - [x] Declarations for printf, scanf and other I/O
   - [ ] A garbage collector
   - [ ] Nothing
   > Headers declare what a library offers.
3. What does undefined behaviour mean?
   - [ ] The program always crashes
   - [x] The standard does not say what happens, so anything may
   - [ ] A compile error
   > It may even seem to work.
4. Why is `start` not printed when the program has a syntax error later on?
   - [x] The whole program must compile before anything runs
   - [ ] printf is broken
   - [ ] Output is buffered forever
   > C is compiled ahead of time.
<!-- /quiz -->
