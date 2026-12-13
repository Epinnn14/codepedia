---
title: Mini project: a shopping receipt
---

A complete little program that uses what the Beginner chapters teach: reading input, text, whole numbers, decisions, loops and functions. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Shopping receipt

Read a shopping list and print a receipt.

**Input.** The first line is the name of the shop. Every line after it is one item written as `name quantity price`, for example `rice 2 12500`. Empty lines are ignored.

**Rules.**

- Print the shop's name in capital letters first.
- A line is valid when it has exactly three words, the quantity and the price are written with digits only, and the quantity is at least 1. Print any other line as `skipped: <the line>` and leave it out of everything else.
- For a valid line print `<name> x<quantity> @ <price> = <quantity times price>`.
- After the last line print a line of ten dashes, `----------`, then `items <valid lines>, units <sum of the quantities>`, `subtotal <sum of the line totals>`, `discount <d>`, `total <subtotal minus d>`, and `biggest <name> <total>` for the line with the largest total (the first one if two are equal), or `biggest -` when no line was valid.
- The discount is 10% of the subtotal, rounded down, when the subtotal is at least 100000, and 0 otherwise.

Use two helper functions, one that checks and splits a line and one that works out the discount (named in your language's style), so the main loop stays short.

```text
Warung Sari          WARUNG SARI
rice 2 12500         rice x2 @ 12500 = 25000
tea two 5000         skipped: tea two 5000
egg 10 2000          egg x10 @ 2000 = 20000
                     ----------
                     items 2, units 12
                     subtotal 45000
                     discount 0
                     total 45000
                     biggest rice 25000
```

```c starter
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>

/* Fills item, qty and price and returns true when the line is a valid item. */
static bool parse_line(const char *line, char *item, long *qty, long *price) {
    // your code here
    return false;
}

static long discount(long subtotal) {
    // your code here
    return 0;
}

int main(void) {
    char line[256];
    if (fgets(line, sizeof line, stdin) == NULL) {
        return 0;
    }
    line[strcspn(line, "\r\n")] = '\0';
    for (char *c = line; *c; c++) {
        *c = (char)toupper((unsigned char)*c);
    }
    printf("%s\n", line);
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\r\n")] = '\0';
        // your code here
    }
    printf("----------\n");
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static bool all_digits(const char *s) {
    if (*s == '\0') {
        return false;
    }
    for (; *s; s++) {
        if (!isdigit((unsigned char)*s)) {
            return false;
        }
    }
    return true;
}

/* Fills item, qty and price and returns true when the line is a valid item. */
static bool parse_line(const char *line, char *item, long *qty, long *price) {
    char a[64], b[64], c[64], extra[2];
    if (sscanf(line, "%63s %63s %63s %1s", a, b, c, extra) != 3) {
        return false;
    }
    if (!all_digits(b) || !all_digits(c)) {
        return false;
    }
    *qty = atol(b);
    *price = atol(c);
    if (*qty < 1) {
        return false;
    }
    strcpy(item, a);
    return true;
}

static long discount(long subtotal) {
    return subtotal >= 100000 ? subtotal / 10 : 0;
}

/* trims spaces at both ends, in place */
static char *trim(char *s) {
    while (isspace((unsigned char)*s)) {
        s++;
    }
    char *end = s + strlen(s);
    while (end > s && isspace((unsigned char)end[-1])) {
        *--end = '\0';
    }
    return s;
}

int main(void) {
    char buf[256];
    if (fgets(buf, sizeof buf, stdin) == NULL) {
        return 0;
    }
    char *store = trim(buf);
    for (char *c = store; *c; c++) {
        *c = (char)toupper((unsigned char)*c);
    }
    printf("%s\n", store);
    long items = 0, units = 0, subtotal = 0, biggest_total = -1;
    char biggest_item[64] = "";
    while (fgets(buf, sizeof buf, stdin) != NULL) {
        char *line = trim(buf);
        if (*line == '\0') {
            continue;
        }
        char item[64];
        long qty, price;
        if (!parse_line(line, item, &qty, &price)) {
            printf("skipped: %s\n", line);
            continue;
        }
        long total = qty * price;
        printf("%s x%ld @ %ld = %ld\n", item, qty, price, total);
        items++;
        units += qty;
        subtotal += total;
        if (total > biggest_total) {
            biggest_total = total;
            strcpy(biggest_item, item);
        }
    }
    long off = discount(subtotal);
    printf("----------\n");
    printf("items %ld, units %ld\n", items, units);
    printf("subtotal %ld\n", subtotal);
    printf("discount %ld\n", off);
    printf("total %ld\n", subtotal - off);
    if (items == 0) {
        printf("biggest -\n");
    } else {
        printf("biggest %s %ld\n", biggest_item, biggest_total);
    }
    return 0;
}
```

```tests
in:
Warung Sari
rice 2 12500
tea two 5000
egg 10 2000
out:
WARUNG SARI
rice x2 @ 12500 = 25000
skipped: tea two 5000
egg x10 @ 2000 = 20000
----------
items 2, units 12
subtotal 45000
discount 0
total 45000
biggest rice 25000
---
in:
Toko Budi
laptop 1 95000
mouse 2 5000
out:
TOKO BUDI
laptop x1 @ 95000 = 95000
mouse x2 @ 5000 = 10000
----------
items 2, units 3
subtotal 105000
discount 10500
total 94500
biggest laptop 95000
---
in:
kios
pen 0 3000
book 2
cup -1 500
out:
KIOS
skipped: pen 0 3000
skipped: book 2
skipped: cup -1 500
----------
items 0, units 0
subtotal 0
discount 0
total 0
biggest -
---
in:
Pasar Pagi
a 1 50000

b 2 25000
out:
PASAR PAGI
a x1 @ 50000 = 50000
b x2 @ 25000 = 50000
----------
items 2, units 3
subtotal 100000
discount 10000
total 90000
biggest a 50000
```

<!-- explain -->
**Theory.** The program is one pass over the input. Everything the summary needs (how many lines, how many units, the subtotal, the biggest line) is kept in variables declared before the loop and updated once per valid line, so nothing has to be stored or read twice. Checking a line in its own function keeps the rules in one place: the main loop only asks "is this line valid?" and either prints it or skips it. The discount is a pure function of the subtotal, which makes it easy to test on its own: 99999 gives 0, 100000 gives 10000.

**Practice.** Split the line on spaces and check the number of words before looking at them, then check that the quantity and price contain only digits before converting them, so `two` or `-1` never reach the conversion. For the biggest line, compare with `>` rather than `>=`: then a later line with the same total does not replace the first one. Print the summary only after the loop has ended.
<!-- /task -->
