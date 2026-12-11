---
title: Modules and packages
level: intermediate
minutes: 25
summary: Splitting a program into .c and .h files, declarations versus definitions, include guards, static for private functions, extern globals, the preprocessor, and building with make.
---

## Header and source files

A C module is a pair of files. The **header** (`money.h`) holds declarations: prototypes, type definitions and constants that other files need. The **source file** (`money.c`) holds the definitions. Other files `#include "money.h"` (quotes for your own headers, angle brackets for system ones), and the compiler compiles each `.c` separately before the **linker** joins them into one program.

```c
// money.h
#ifndef MONEY_H   // include guard: the body is read only once
#define MONEY_H

#include <stddef.h>

void rupiah(long amount, char *out, size_t size);

#endif

// money.c
#include "money.h"
#include <stdio.h>

static void group(char *s) { … }  // static: invisible outside money.c

void rupiah(long amount, char *out, size_t size) { … }

// main.c
#include "money.h"
int main(void) { … rupiah(1250000, buf, sizeof buf); … }
```

```text
$ cc -Wall -c money.c          # -> money.o
$ cc -Wall -c main.c           # -> main.o
$ cc money.o main.o -o shop    # link
```

**Include guards** (`#ifndef` / `#define` / `#endif`, or `#pragma once`) stop a header from being pasted twice when several files include it. A `static` function or global is private to its `.c` file, which is C's only form of encapsulation; anything without `static` is visible to the whole program, so name public functions with a prefix such as `money_`.

## One file, same ideas

The runner on this page compiles a single `main.c`, so the example keeps the module's parts in one file but marks what would be public and private.

```c run
#include <stdio.h>
#include <string.h>

/* ---- money module: public API ---- */
void money_rupiah(long amount, char *out, size_t size);

/* ---- money module: private parts ---- */
static const char SEPARATOR = '.';

static void insert_separators(const char *digits, char *out, size_t size) {
    size_t len = strlen(digits), j = 0;
    for (size_t i = 0; i < len && j + 1 < size; i++) {
        if (i > 0 && (len - i) % 3 == 0 && j + 2 < size) {
            out[j++] = SEPARATOR;
        }
        out[j++] = digits[i];
    }
    out[j] = '\0';
}

void money_rupiah(long amount, char *out, size_t size) {
    char digits[24], grouped[32];
    snprintf(digits, sizeof digits, "%ld", amount < 0 ? -amount : amount);
    insert_separators(digits, grouped, sizeof grouped);
    snprintf(out, size, "%sRp%s", amount < 0 ? "-" : "", grouped);
}

/* ---- main.c ---- */
int main(void) {
    long amounts[] = {0, 999, 1000, 1250000, -38500};
    char buf[32];
    for (int i = 0; i < 5; i++) {
        money_rupiah(amounts[i], buf, sizeof buf);
        printf("%s\n", buf);
    }
    return 0;
}
```
```output
Rp0
Rp999
Rp1.000
Rp1.250.000
-Rp38.500
```

## The preprocessor

Lines starting with `#` are handled before compiling. `#include` pastes a file, `#define` creates a macro, and `#if` / `#ifdef` include code conditionally, for example per operating system or for debug builds. Macros are text replacement, so wrap parameters and the whole body in parentheses, and prefer `static inline` functions when a function will do.

```c run
#include <stdio.h>

#define SQUARE_BAD(x) x *x
#define SQUARE(x) ((x) * (x))
#define DEBUG 1

static inline int square(int x) {
    return x * x;
}

int main(void) {
    printf("%d %d %d\n", SQUARE_BAD(2 + 3), SQUARE(2 + 3), square(2 + 3));
#if DEBUG
    printf("debug output is on\n");
#endif
#ifdef __wasm__
    printf("compiled for WebAssembly\n");
#else
    printf("compiled for a native CPU\n");
#endif
    printf("this is line %d of %s\n", __LINE__, __FILE__);
    return 0;
}
```
```output
11 25 25
debug output is on
compiled for WebAssembly
this is line 21 of /project/main.c
```

`SQUARE_BAD(2 + 3)` expands to `2 + 3 * 2 + 3`, which is 11. Predefined macros such as `__LINE__`, `__FILE__` and `__wasm__` let code report where it is or adapt to the platform. Larger projects use a build tool (`make`, CMake or Meson) to compile only the files that changed.

<!-- quiz -->
1. What goes in a header file?
   - [x] Declarations other files need
   - [ ] All function bodies
   - [ ] main
   > Definitions live in the .c file.
2. What does `static` on a top-level function do?
   - [x] Makes it private to its .c file
   - [ ] Makes it faster
   - [ ] Keeps values between calls
   > Inside a function, static means something else.
3. Why do headers need include guards?
   - [x] To stop the same header being pasted twice
   - [ ] For security
   - [ ] To speed up linking
   > Duplicate type definitions are errors.
4. What is `SQUARE_BAD(2 + 3)` with `#define SQUARE_BAD(x) x * x`?
   - [ ] 25
   - [x] 11
   - [ ] 10
   > Macros replace text, not values.
<!-- /quiz -->
