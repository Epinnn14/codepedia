---
title: Exam: Functional programming
---

<!-- quiz -->
1. What does `filter(in, out, n, is_even)` need `is_even` to be?
   - [x] A function pointer to a predicate
   - [ ] A macro
   - [ ] A bool
   > A function name decays to its address.
2. How does a C callback get extra data like a threshold?
   - [x] Through a `void *` context argument
   - [ ] From a closure
   - [ ] It cannot
   > C has no closures.
3. What is `reduce` with `sum` and start 0 over {1, 2, 3}?
   - [ ] 3
   - [x] 6
   - [ ] 0
   > 0 + 1 + 2 + 3.
<!-- /quiz -->

<!-- task -->
## Order pipeline

Each line is `customer amount status` (customer up to 15 letters, at most 100 orders). Write `size_t filter_orders(const Order *in, size_t n, Order *out, int (*keep)(const Order *, const void *), const void *ctx)` and use it with one predicate `has_status` and a context string to select `paid` and `cancelled` orders. Print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (first on ties) or `largest none`, and `customers <names>` with the paid customers, unique, sorted, comma-separated, or `none`.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char customer[16];
    long amount;
    char status[16];
} Order;

// your code here

int main(void) {
    static Order orders[100];
    size_t n = 0;
    while (n < 100 &&
           scanf("%15s %ld %15s", orders[n].customer, &orders[n].amount, orders[n].status) == 3) {
        n++;
    }
    printf("%zu\n", n);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char customer[16];
    long amount;
    char status[16];
} Order;

size_t filter_orders(const Order *in, size_t n, Order *out,
                     int (*keep)(const Order *, const void *), const void *ctx) {
    size_t k = 0;
    for (size_t i = 0; i < n; i++) {
        if (keep(&in[i], ctx)) {
            out[k++] = in[i];
        }
    }
    return k;
}

int has_status(const Order *o, const void *ctx) {
    return strcmp(o->status, ctx) == 0;
}

int cmp_name(const void *a, const void *b) {
    return strcmp(*(const char *const *)a, *(const char *const *)b);
}

int main(void) {
    static Order orders[100], paid[100], cancelled[100];
    size_t n = 0;
    while (n < 100 &&
           scanf("%15s %ld %15s", orders[n].customer, &orders[n].amount, orders[n].status) == 3) {
        n++;
    }
    size_t np = filter_orders(orders, n, paid, has_status, "paid");
    size_t nc = filter_orders(orders, n, cancelled, has_status, "cancelled");

    long total = 0;
    const Order *best = NULL;
    for (size_t i = 0; i < np; i++) {
        total += paid[i].amount;
        if (best == NULL || paid[i].amount > best->amount) {
            best = &paid[i];
        }
    }
    printf("paid total %ld\n", total);
    printf("cancelled %zu\n", nc);
    if (best) {
        printf("largest %s %ld\n", best->customer, best->amount);
    } else {
        printf("largest none\n");
    }

    const char *names[100];
    for (size_t i = 0; i < np; i++) {
        names[i] = paid[i].customer;
    }
    qsort(names, np, sizeof names[0], cmp_name);
    printf("customers ");
    if (np == 0) {
        printf("none");
    }
    for (size_t i = 0; i < np; i++) {
        if (i == 0 || strcmp(names[i], names[i - 1]) != 0) {
            printf("%s%s", i ? "," : "", names[i]);
        }
    }
    printf("\n");
    return 0;
}
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Theory.** One generic `filter_orders` plus one predicate covers both selections: the status to match travels in the `const void *ctx`, the C replacement for a closure that captures a variable. Each later answer is a small reduction over the filtered array. Sorting the names and skipping repeats of the previous name gives a unique, sorted list.

**Practice.** Using `>` when tracking the largest order keeps the first one on ties.
<!-- /task -->

<!-- task -->
## Function composer

The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Store the valid steps as an array of `struct { const char *text; long (*fn)(long, long); long arg; }` (at most 20), then apply them in order to `x`, printing `<step> -> <value>` after each, and finally `result <value>`. Unknown or malformed steps print `skip <step>` and are left out.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    const char *text;
    long (*fn)(long, long);
    long arg;
} Step;

// your code here

int main(void) {
    long x;
    char line[512] = "";
    if (scanf("%ld ", &x) != 1) {
        return 1;
    }
    fgets(line, sizeof line, stdin);
    printf("result %ld\n", x);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    const char *text;
    long (*fn)(long, long);
    long arg;
} Step;

long op_add(long v, long n) {
    return v + n;
}
long op_mul(long v, long n) {
    return v * n;
}
long op_neg(long v, long n) {
    (void)n;
    return -v;
}
long op_sq(long v, long n) {
    (void)n;
    return v * v;
}

int make_step(const char *word, Step *s) {
    s->text = word;
    s->arg = 0;
    if (strcmp(word, "neg") == 0) {
        s->fn = op_neg;
        return 1;
    }
    if (strcmp(word, "sq") == 0) {
        s->fn = op_sq;
        return 1;
    }
    const char *colon = strchr(word, ':');
    if (colon == NULL || colon[1] == '\0') {
        return 0;
    }
    char *end;
    s->arg = strtol(colon + 1, &end, 10);
    if (*end != '\0') {
        return 0;
    }
    size_t len = (size_t)(colon - word);
    if (len == 3 && strncmp(word, "add", 3) == 0) {
        s->fn = op_add;
    } else if (len == 3 && strncmp(word, "mul", 3) == 0) {
        s->fn = op_mul;
    } else {
        return 0;
    }
    return 1;
}

int main(void) {
    long x;
    char line[512] = "";
    if (scanf("%ld ", &x) != 1) {
        return 1;
    }
    if (fgets(line, sizeof line, stdin) == NULL) {
        line[0] = '\0';
    }
    Step steps[20];
    size_t n = 0;
    for (char *w = strtok(line, " \n"); w && n < 20; w = strtok(NULL, " \n")) {
        if (make_step(w, &steps[n])) {
            n++;
        } else {
            printf("skip %s\n", w);
        }
    }
    for (size_t i = 0; i < n; i++) {
        x = steps[i].fn(x, steps[i].arg);
        printf("%s -> %ld\n", steps[i].text, x);
    }
    printf("result %ld\n", x);
    return 0;
}
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Theory.** Every step is data: a function pointer plus the argument it needs. Giving all operations the same signature `long (*)(long, long)` lets one loop run any of them; operations that ignore the argument cast it to `(void)` to silence the warning. Building the list first and running it afterwards is a simple pipeline.

**Practice.** `strtok` modifies `line`, and each `text` points into it, so `line` must stay alive while the steps are printed.
<!-- /task -->
