---
title: Exam: Idioms and style
---

<!-- quiz -->
1. Which is safer for building a string in a fixed buffer?
   - [ ] `sprintf(buf, …)`
   - [x] `snprintf(buf, sizeof buf, …)`
   - [ ] `strcpy`
   > It never writes past the buffer.
2. What does `{[SIZE_LARGE] = 26000}` in an array initialiser do?
   - [x] Sets the element at index SIZE_LARGE
   - [ ] Creates a map
   - [ ] Nothing
   > Designated array initialisers keep tables in step with enums.
3. Why use `const` on pointer parameters that are only read?
   - [x] It documents and enforces that the function will not modify the data
   - [ ] It is faster
   - [ ] Required
   > Callers can pass read-only data safely.
<!-- /quiz -->

<!-- task -->
## Refactor to idioms

The starter works but uses `int` for sizes, magic numbers and an unchecked `sprintf`. Rewrite `void summary(const long *nums, size_t n, char *out, size_t out_size)` idiomatically (`size_t` indexes, `const` input, `snprintf` with the buffer size). It writes `count=<n> sum=<s> max=<m> evens=<e>` where `max` is `-` when there are no numbers. Read lines until the end of input, keeping only lines that are clean integers (at most 100), and print the summary.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void summary(long *nums, int n, char *out) {
    long sum = 0, max = -999999999;
    int evens = 0;
    for (int i = 0; i < n; i++) {
        sum = sum + nums[i];
        if (nums[i] > max)
            max = nums[i];
        if (nums[i] % 2 == 0)
            evens = evens + 1;
    }
    // your code here
    if (n == 0)
        sprintf(out, "count=%d sum=%ld max=- evens=%d", n, sum, evens);
    else
        sprintf(out, "count=%d sum=%ld max=%ld evens=%d", n, sum, max, evens);
}

int main(void) {
    long nums[100];
    int n = 0;
    char line[64], out[128];
    while (fgets(line, 64, stdin) && n < 100) {
        char *end;
        long v = strtol(line, &end, 10);
        if (end != line && (*end == '\n' || *end == '\0'))
            nums[n++] = v;
    }
    summary(nums, n, out);
    printf("%s\n", out);
    return 0;
}
```

```c solution
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { MAX_NUMS = 100 };

void summary(const long *nums, size_t n, char *out, size_t out_size) {
    long sum = 0;
    size_t evens = 0;
    for (size_t i = 0; i < n; i++) {
        sum += nums[i];
        evens += nums[i] % 2 == 0;
    }
    char max_text[24] = "-";
    if (n > 0) {
        long max = nums[0];
        for (size_t i = 1; i < n; i++) {
            if (nums[i] > max) {
                max = nums[i];
            }
        }
        snprintf(max_text, sizeof max_text, "%ld", max);
    }
    snprintf(out, out_size, "count=%zu sum=%ld max=%s evens=%zu", n, sum, max_text, evens);
}

static bool parse_long(const char *text, long *value) {
    char *end;
    *value = strtol(text, &end, 10);
    return end != text && (*end == '\n' || *end == '\0');
}

int main(void) {
    long nums[MAX_NUMS];
    size_t n = 0;
    char line[64], out[128];
    while (n < MAX_NUMS && fgets(line, sizeof line, stdin)) {
        long v;
        if (parse_long(line, &v)) {
            nums[n++] = v;
        }
    }
    summary(nums, n, out, sizeof out);
    printf("%s\n", out);
    return 0;
}
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Theory.** The starter's `-999999999` sentinel is a magic number that breaks for smaller inputs such as -2 000 000 000; starting `max` from the first element has no such edge. `const long *` says the summary only reads, `size_t` matches array sizes, and `snprintf(out, out_size, …)` cannot overflow `out`. An `enum` names the array limit, and a small `parse_long` helper gives the validation a name.

**Practice.** `evens += condition` adds 1 or 0; `-4 % 2` is 0 in C, so negative even numbers count.
<!-- /task -->

<!-- task -->
## Orders with designated initialisers

Define `typedef struct { char item[32]; int qty; bool express; char note[64]; } Order;` and a function returning a default order (item `unknown`, qty 1). Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`; values have no spaces); missing keys keep the default, unknown keys and bad numbers are ignored. Print `<qty>x <item>`, followed by ` (express)` when express is `true`, then ` - <note>` when a note is present.

```c starter
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char item[32];
    int qty;
    bool express;
    char note[64];
} Order;

// your code here

int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin)) {
        printf("%s", line);
    }
    return 0;
}
```

```c solution
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char item[32];
    int qty;
    bool express;
    char note[64];
} Order;

Order order_default(void) {
    return (Order){.item = "unknown", .qty = 1};
}

void apply(Order *o, const char *key, const char *value) {
    if (strcmp(key, "item") == 0) {
        snprintf(o->item, sizeof o->item, "%s", value);
    } else if (strcmp(key, "qty") == 0) {
        char *end;
        long q = strtol(value, &end, 10);
        if (end != value && *end == '\0') {
            o->qty = (int)q;
        }
    } else if (strcmp(key, "express") == 0) {
        o->express = strcmp(value, "true") == 0;
    } else if (strcmp(key, "note") == 0) {
        snprintf(o->note, sizeof o->note, "%s", value);
    }
}

int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin)) {
        Order o = order_default();
        for (char *pair = strtok(line, " \n"); pair; pair = strtok(NULL, " \n")) {
            char *eq = strchr(pair, '=');
            if (eq == NULL) {
                continue;
            }
            *eq = '\0';
            apply(&o, pair, eq + 1);
        }
        printf("%dx %s%s", o.qty, o.item, o.express ? " (express)" : "");
        if (o.note[0] != '\0') {
            printf(" - %s", o.note);
        }
        printf("\n");
    }
    return 0;
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Theory.** A compound literal with designated initialisers, `(Order){.item = "unknown", .qty = 1}`, builds the default in one expression and zeroes every other field, so `express` is false and `note` is empty. Each line starts from a fresh default, and `apply` changes only what the line mentions. Writing into fixed arrays always goes through `snprintf` with the field's size.

**Practice.** Splitting each pair by overwriting `=` with `'\0'` turns one token into a key string and a value string without copying.
<!-- /task -->
