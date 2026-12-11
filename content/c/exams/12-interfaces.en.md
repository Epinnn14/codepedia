---
title: Exam: Interfaces and generics
---

<!-- quiz -->
1. How do you call the function stored in `BinaryOp op`?
   - [x] `op(2, 3)`
   - [ ] `*op[2, 3]`
   - [ ] `call op`
   > `(*op)(2, 3)` also works.
2. Why is `base` the first field of `Circle` in the vtable example?
   - [x] So a Circle pointer and its base pointer have the same address
   - [ ] Alphabetical order
   - [ ] No reason
   > That makes the casts valid.
3. What does a generic C function need besides a `void *`?
   - [x] The element size and functions that understand the real type
   - [ ] Nothing
   - [ ] A template
   > Like qsort.
<!-- /quiz -->

<!-- task -->
## Priced items

Build an interface: `typedef struct { long (*price)(const void *); void (*label)(const void *, char *, size_t); } PricedVT;` and an item struct holding a `const PricedVT *` plus its data. Implement it for food (`food NAME PRICE`, label is the name) and tickets (`ticket EVENT SEATS EACH`, label `<event> x<seats>`, price seats × each). For each input line print `<label>: <price>`, then `total <sum>`.

```c starter
#include <stdio.h>
#include <string.h>

typedef struct {
    long (*price)(const void *);
    void (*label)(const void *, char *, size_t);
} PricedVT;

// your code here

int main(void) {
    char kind[16];
    while (scanf("%15s", kind) == 1) {
        scanf("%*[^\n]");
        printf("%s\n", kind);
    }
    return 0;
}
```

```c solution
#include <stdio.h>
#include <string.h>

typedef struct {
    long (*price)(const void *);
    void (*label)(const void *, char *, size_t);
} PricedVT;

typedef struct {
    const PricedVT *vt;
    char name[32];
    long a, b; // food: price in a; ticket: seats in a, each in b
} Item;

static long food_price(const void *self) {
    return ((const Item *)self)->a;
}
static void food_label(const void *self, char *out, size_t size) {
    snprintf(out, size, "%s", ((const Item *)self)->name);
}
static long ticket_price(const void *self) {
    const Item *t = self;
    return t->a * t->b;
}
static void ticket_label(const void *self, char *out, size_t size) {
    const Item *t = self;
    snprintf(out, size, "%s x%ld", t->name, t->a);
}

static const PricedVT FOOD = {food_price, food_label};
static const PricedVT TICKET = {ticket_price, ticket_label};

int main(void) {
    char kind[16];
    long total = 0;
    while (scanf("%15s", kind) == 1) {
        Item it = {0};
        if (strcmp(kind, "food") == 0) {
            it.vt = &FOOD;
            scanf("%31s %ld", it.name, &it.a);
        } else {
            it.vt = &TICKET;
            scanf("%31s %ld %ld", it.name, &it.a, &it.b);
        }
        char label[64];
        it.vt->label(&it, label, sizeof label);
        long p = it.vt->price(&it);
        printf("%s: %ld\n", label, p);
        total += p;
    }
    printf("total %ld\n", total);
    return 0;
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Theory.** The vtable holds one function pointer per operation, and each kind of item points at its own table. The printing loop only calls `it.vt->label` and `it.vt->price`, so it never checks which kind it has; adding a new kind means writing two functions and one table. Methods take `const void *self` and cast it back, the same pattern `qsort` uses.

**Practice.** Writing the label into a caller-provided buffer with `snprintf` avoids returning a pointer to a local array.
<!-- /task -->

<!-- task -->
## Generic largest

Write `const void *largest(const void *base, size_t n, size_t size, int (*cmp)(const void *, const void *))` returning a pointer to the largest element (the first one on ties) or `NULL` when `n` is 0. The input has three lines: integers, then decimals, then words (any may be empty; at most 50 items each, words up to 31 letters). Print `largest: <value>` or `largest: none` for each line; print decimals with `%g`.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

const void *largest(const void *base, size_t n, size_t size,
                    int (*cmp)(const void *, const void *)) {
    // your code here
    return NULL;
}

int main(void) {
    char line[2048];
    while (fgets(line, sizeof line, stdin)) {
        printf("largest: none\n");
    }
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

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

int cmp_long(const void *a, const void *b) {
    long x = *(const long *)a, y = *(const long *)b;
    return (x > y) - (x < y);
}
int cmp_double(const void *a, const void *b) {
    double x = *(const double *)a, y = *(const double *)b;
    return (x > y) - (x < y);
}
int cmp_word(const void *a, const void *b) {
    return strcmp(a, b);
}

int main(void) {
    char line[2048];
    long ints[50];
    double reals[50];
    char words[50][32];
    size_t ni = 0, nr = 0, nw = 0;
    int offset;

    if (fgets(line, sizeof line, stdin)) {
        for (char *p = line; ni < 50 && sscanf(p, "%ld%n", &ints[ni], &offset) == 1; p += offset) {
            ni++;
        }
    }
    if (fgets(line, sizeof line, stdin)) {
        for (char *p = line; nr < 50 && sscanf(p, "%lf%n", &reals[nr], &offset) == 1; p += offset) {
            nr++;
        }
    }
    if (fgets(line, sizeof line, stdin)) {
        for (char *p = line; nw < 50 && sscanf(p, "%31s%n", words[nw], &offset) == 1; p += offset) {
            nw++;
        }
    }

    const long *li = largest(ints, ni, sizeof ints[0], cmp_long);
    const double *lr = largest(reals, nr, sizeof reals[0], cmp_double);
    const char *lw = largest(words, nw, sizeof words[0], cmp_word);
    li ? printf("largest: %ld\n", *li) : printf("largest: none\n");
    lr ? printf("largest: %g\n", *lr) : printf("largest: none\n");
    lw ? printf("largest: %s\n", lw) : printf("largest: none\n");
    return 0;
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Theory.** `largest` never looks at the values itself: it steps through memory `size` bytes at a time (as `const char *`, so arithmetic counts bytes) and asks `cmp` which is bigger. Each comparison function converts the `void *` back to the real element type; for the `char[32]` words, the element pointer is already the string. Using `>` keeps the first element on ties.

**Practice.** `%n` in `sscanf` stores how many characters were consumed, which lets the loop walk through a line of values.
<!-- /task -->
