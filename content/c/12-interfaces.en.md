---
title: Interfaces and generics
level: intermediate
minutes: 30
summary: Function pointers, a table of function pointers as an interface, polymorphism by hand, void pointers for generic code, and type-generic macros with _Generic.
---

## Function pointers

A function has an address, and a variable can hold it: `double (*op)(double, double) = add;` declares `op` as a pointer to a function taking two doubles and returning a double. Calling `op(2, 3)` calls whatever function it points to. A `typedef` makes the type readable. Function pointers are how C passes behaviour around, as you saw with `qsort`.

```c run
#include <stdio.h>
#include <string.h>

typedef double (*BinaryOp)(double, double);

double add(double a, double b) {
    return a + b;
}
double mul(double a, double b) {
    return a * b;
}
double power_of(double a, double b) {
    double r = 1;
    for (int i = 0; i < (int)b; i++) {
        r *= a;
    }
    return r;
}

typedef struct {
    const char *name;
    BinaryOp fn;
} Command;

int main(void) {
    Command commands[] = {{"add", add}, {"mul", mul}, {"pow", power_of}};
    const char *wanted[] = {"mul", "pow", "div"};
    for (int w = 0; w < 3; w++) {
        BinaryOp op = NULL;
        for (int i = 0; i < 3; i++) {
            if (strcmp(commands[i].name, wanted[w]) == 0) {
                op = commands[i].fn;
            }
        }
        if (op) {
            printf("%s(2, 5) = %g\n", wanted[w], op(2, 5));
        } else {
            printf("%s: unknown\n", wanted[w]);
        }
    }
    return 0;
}
```
```output
mul(2, 5) = 10
pow(2, 5) = 32
div: unknown
```

## An interface as a table of functions

An interface says "anything that can do these operations". In C, write a struct of function pointers (a **vtable**) and give every concrete type a pointer to its own table as the first field. Code that works on the interface calls through the table and never needs to know the concrete type. This is how the Linux kernel's file systems and many C libraries do polymorphism, and how C++ virtual functions work inside.

```c run
#include <stdio.h>

typedef struct Shape Shape;
typedef struct {
    const char *name;
    double (*area)(const Shape *);
    double (*perimeter)(const Shape *);
} ShapeVTable;

struct Shape {
    const ShapeVTable *vt; // every shape starts with its table
};

typedef struct {
    Shape base;
    double r;
} Circle;

typedef struct {
    Shape base;
    double w, h;
} Rect;

static double circle_area(const Shape *s) {
    const Circle *c = (const Circle *)s;
    return 3.14159265 * c->r * c->r;
}
static double circle_perimeter(const Shape *s) {
    return 2 * 3.14159265 * ((const Circle *)s)->r;
}
static double rect_area(const Shape *s) {
    const Rect *r = (const Rect *)s;
    return r->w * r->h;
}
static double rect_perimeter(const Shape *s) {
    const Rect *r = (const Rect *)s;
    return 2 * (r->w + r->h);
}

static const ShapeVTable CIRCLE = {"circle", circle_area, circle_perimeter};
static const ShapeVTable RECT = {"rect", rect_area, rect_perimeter};

void describe(const Shape *s) { // knows only the interface
    printf("%-6s area %6.2f perimeter %6.2f\n", s->vt->name, s->vt->area(s), s->vt->perimeter(s));
}

int main(void) {
    Circle c = {{&CIRCLE}, 1.0};
    Rect r = {{&RECT}, 2.0, 3.5};
    const Shape *shapes[] = {&c.base, &r.base};
    for (int i = 0; i < 2; i++) {
        describe(shapes[i]);
    }
    return 0;
}
```
```output
circle area   3.14 perimeter   6.28
rect   area   7.00 perimeter  11.00
```

Because `base` is the first field, a pointer to a `Circle` and a pointer to its `base` hold the same address, which makes the casts inside `circle_area` valid. Adding a triangle means writing two functions and a table; `describe` does not change.

## Generic code with void pointers

`void *` can point to anything. Generic functions take a `void *` plus the element size and a function pointer that knows how to handle the real type, exactly like `qsort`. The price is that the compiler can no longer check types, so mistakes show up at run time. C11's `_Generic` picks an expression by the static type of its argument, which lets one macro name call the right function for each type.

```c run
#include <stdio.h>
#include <string.h>

// returns a pointer to the largest element, or NULL for an empty array
const void *largest(const void *base, size_t n, size_t size,
                    int (*cmp)(const void *, const void *)) {
    if (n == 0) {
        return NULL;
    }
    const char *best = base;
    for (size_t i = 1; i < n; i++) {
        const char *item = (const char *)base + i * size;
        if (cmp(item, best) > 0) {
            best = item;
        }
    }
    return best;
}

int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}
int cmp_str(const void *a, const void *b) {
    return strcmp(*(const char *const *)a, *(const char *const *)b);
}

void show_int(int x) {
    printf("int %d\n", x);
}
void show_double(double x) {
    printf("double %.2f\n", x);
}
void show_str(const char *s) {
    printf("string \"%s\"\n", s);
}
#define show(x)                                                                                    \
    _Generic((x), int: show_int, double: show_double, char *: show_str, const char *: show_str)(x)

int main(void) {
    int nums[] = {3, 9, 4};
    const char *words[] = {"pear", "apple", "zebra"};
    printf("%d\n", *(const int *)largest(nums, 3, sizeof nums[0], cmp_int));
    printf("%s\n", *(const char *const *)largest(words, 3, sizeof words[0], cmp_str));
    show(42);
    show(2.5);
    show("hi");
    return 0;
}
```
```output
9
zebra
int 42
double 2.50
string "hi"
```

<!-- quiz -->
1. What does `double (*op)(double, double)` declare?
   - [x] A pointer to a function taking two doubles and returning a double
   - [ ] A function returning a pointer
   - [ ] An array of doubles
   > The parentheses around *op matter.
2. What is a vtable?
   - [x] A struct of function pointers shared by all objects of a type
   - [ ] A virtual table in a database
   - [ ] A list of variables
   > Calls go through it at run time.
3. What is the cost of `void *` generic code?
   - [x] The compiler cannot check the real types
   - [ ] It cannot be compiled
   - [ ] It only works for ints
   > A wrong cast is undefined behaviour.
4. What does `_Generic` choose by?
   - [ ] The value at run time
   - [x] The static type of the expression
   - [ ] The variable name
   > It is resolved at compile time.
<!-- /quiz -->
