---
title: Exam: Input and output
---

<!-- quiz -->
1. Which conversion prints a `size_t`?
   - [ ] `%d`
   - [x] `%zu`
   - [ ] `%s`
   > A wrong conversion is undefined behaviour.
2. What does `strtol(s, &end, 10)` tell you through `end`?
   - [x] Where parsing stopped
   - [ ] The error message
   - [ ] The length of s
   > If *end is not the terminator, there was extra text.
3. Why give `%s` in scanf a width like `%19s`?
   - [x] So it cannot write past a 20-byte array
   - [ ] To read 19 words
   - [ ] It is required
   > One byte stays for the terminator.
<!-- /quiz -->

<!-- task -->
## Receipt table

Each input line is `name qty price` (name up to 7 letters). Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.

```c starter
#include <stdio.h>

int main(void) {
    char name[16];
    long qty, price, grand = 0;
    while (scanf("%15s %ld %ld", name, &qty, &price) == 3) {
        grand += qty * price;
        // your code here
    }
    printf("%ld\n", grand);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    char name[16];
    long qty, price, grand = 0;
    while (scanf("%15s %ld %ld", name, &qty, &price) == 3) {
        grand += qty * price;
        printf("%-8s%3ld %8ld\n", name, qty, qty * price);
    }
    printf("--------------------\n");
    printf("%-12s%8ld\n", "TOTAL", grand);
    return 0;
}
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Theory.** In a conversion, `-` left-aligns and the number is the minimum width; longer values are never cut. The columns add up: 8 + 3 + 1 + 8 = 20, matching the separator and `12 + 8` in the total line.

**Practice.** `scanf` returns 3 for each complete line and something else at the end of input, which ends the loop.
<!-- /task -->

<!-- task -->
## Line checker

Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (surrounding spaces are not allowed). Then print `sum <s>` of the valid numbers.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char line[128];
    int n = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        n++;
        // your code here
        printf("%d: %s\n", n, line);
    }
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char line[128];
    int n = 0;
    long sum = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        n++;
        if (line[0] == '\0') {
            printf("%d: empty\n", n);
            continue;
        }
        char *end;
        long value = strtol(line, &end, 10);
        if (isspace((unsigned char)line[0]) || *end != '\0' || end == line) {
            printf("%d: bad \"%s\"\n", n, line);
        } else {
            printf("%d: ok %ld\n", n, value);
            sum += value;
        }
    }
    printf("sum %ld\n", sum);
    return 0;
}
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: ok 7
sum 7
```

<!-- explain -->
**Theory.** `strtol` skips leading spaces on its own, so a leading space must be rejected explicitly with `isspace`. After the call, `*end != '\0'` means trailing text (including a trailing space) and `end == line` means no digits at all. Reading a whole line first keeps one bad line from derailing the rest.

**Practice.** `+7` is a valid integer for `strtol`.
<!-- /task -->
