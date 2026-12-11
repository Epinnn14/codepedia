---
title: Idioms and style
level: advanced
minutes: 25
summary: const correctness, size_t for sizes, sizeof *ptr, designated initialisers and compound literals, enums over magic numbers, checking every return value, bounded string functions, and naming.
---

## Small habits that prevent big bugs

- Use `const` for everything a function only reads: `const char *name`, `const Item *items`.
- Use `size_t` for sizes, counts and indexes; it is what `sizeof` and `strlen` return.
- Write `malloc(n * sizeof *p)` instead of repeating the type: it stays correct if the type changes.
- Use `snprintf` and `strncat` with the buffer size, never `gets`, and avoid `strcpy` into fixed buffers.
- Check every return value that can signal failure.

```c run
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    const char *name;
    int qty;
    long price;
} Line;

long total(const Line *lines, size_t n) { // const: only reads
    long sum = 0;
    for (size_t i = 0; i < n; i++) {
        sum += lines[i].qty * lines[i].price;
    }
    return sum;
}

int main(void) {
    Line cart[] = {
        {.name = "tea", .qty = 2, .price = 5000},
        {.name = "cake", .qty = 1, .price = 18000},
        {.name = "rice", .price = 12000}, // qty defaults to 0
    };
    size_t n = sizeof cart / sizeof cart[0];
    printf("%zu lines, total %ld\n", n, total(cart, n));

    Line *copy = malloc(n * sizeof *copy); // sizeof *copy follows the pointer's type
    if (copy == NULL) {
        fprintf(stderr, "out of memory\n");
        return 1;
    }
    for (size_t i = 0; i < n; i++) {
        copy[i] = cart[i];
    }
    copy[2].qty = 3;
    printf("copy total %ld\n", total(copy, n));
    printf("compound literal total %ld\n", total((Line[]){{"water", 4, 3000}}, 1));
    free(copy);
    return 0;
}
```
```output
3 lines, total 28000
copy total 64000
compound literal total 12000
```

**Designated initialisers** (`.qty = 2`) name each field, so adding a field to the struct does not silently shift values, and missing fields become zero. A **compound literal** like `(Line[]){…}` creates an unnamed array right where it is needed.

## Names instead of magic numbers

An `enum` gives names to related integer constants, `static const` gives a typed name to a single value, and a `switch` over an enum lets the compiler warn when a case is missing (`-Wswitch`). Group related state into a struct rather than passing many loose parameters.

```c run
#include <stdbool.h>
#include <stdio.h>

typedef enum { SIZE_SMALL, SIZE_MEDIUM, SIZE_LARGE, SIZE_COUNT } CupSize;

static const int PRICES[SIZE_COUNT] = {
    [SIZE_SMALL] = 15000,
    [SIZE_MEDIUM] = 20000,
    [SIZE_LARGE] = 26000,
};
static const char *const NAMES[SIZE_COUNT] = {"small", "medium", "large"};

typedef struct {
    CupSize size;
    bool extra_shot;
    int sugar_level; // 0 to 3
} Coffee;

int coffee_price(const Coffee *c) {
    return PRICES[c->size] + (c->extra_shot ? 6000 : 0);
}

int main(void) {
    Coffee orders[] = {
        {.size = SIZE_MEDIUM},
        {.size = SIZE_LARGE, .extra_shot = true, .sugar_level = 1},
    };
    for (size_t i = 0; i < sizeof orders / sizeof orders[0]; i++) {
        const Coffee *c = &orders[i];
        printf("%-6s shot:%d sugar:%d -> %d\n", NAMES[c->size], c->extra_shot, c->sugar_level,
               coffee_price(c));
    }
    return 0;
}
```
```output
medium shot:0 sugar:0 -> 20000
large  shot:1 sugar:1 -> 32000
```

Indexing the tables with `[SIZE_SMALL] = …` keeps names and prices in step, and `SIZE_COUNT` as the last enum value gives the table size for free.

## Style

- Format with a tool (`clang-format`) and let it settle style debates.
- `snake_case` for functions and variables, `UPPER_CASE` for macros and enum constants, a module prefix (`money_`, `order_`) for public names.
- Keep functions short, give each one clear ownership rules for any pointers it returns, and document them in the header.
- Compile with `-Wall -Wextra`, and read every warning.

<!-- quiz -->
1. Why write `malloc(n * sizeof *p)`?
   - [x] It stays correct if p's type changes
   - [ ] It is faster
   - [ ] It zeroes memory
   > No type name to keep in sync.
2. What do designated initialisers do with fields you leave out?
   - [ ] Leave garbage
   - [x] Set them to zero
   - [ ] Compile error
   > Partial initialisation zeroes the rest.
3. Which type should hold array lengths and indexes?
   - [ ] `int`
   - [x] `size_t`
   - [ ] `char`
   > It is what sizeof and strlen return.
4. Why use an enum instead of the numbers 0, 1, 2?
   - [x] Names make code readable and switches can warn about missing cases
   - [ ] Enums are smaller
   - [ ] Numbers are not allowed
   > Magic numbers hide meaning.
<!-- /quiz -->
