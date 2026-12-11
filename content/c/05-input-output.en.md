---
title: Input and output
level: beginner
minutes: 25
summary: printf formats and widths, reading with scanf and checking its result, reading lines with fgets, parsing with sscanf and strtol, reading until end of input, and stderr.
---

## Formatted output

`printf` takes a format string and the values to insert. The most used conversions: `%d` int, `%ld` long, `%lld` long long, `%u` unsigned, `%zu` size_t, `%f` double, `%c` char, `%s` string, `%x` hex, `%%` a literal percent sign. Between `%` and the letter you can put flags, a width and a precision: `%-8s` left-aligns in 8 columns, `%6.2f` right-aligns with 2 decimals, `%05d` pads with zeros. A wrong conversion for the type is undefined behaviour, and the compiler warns about it.

```c run
#include <stdio.h>

int main(void) {
    const char *items[] = {"tea", "fried rice", "cake"};
    int qty[] = {2, 1, 3};
    double price[] = {5000, 25000, 18000.5};
    printf("%-12s%4s%12s\n", "item", "qty", "total");
    for (int i = 0; i < 3; i++) {
        printf("%-12s%4d%12.2f\n", items[i], qty[i], qty[i] * price[i]);
    }
    printf("%05d|%x|%o|%e|%5.1f%%\n", 42, 255, 8, 1234.5, 12.345);
    fprintf(stderr, "this line goes to stderr\n");
    return 0;
}
```
```output
item         qty       total
tea            2    10000.00
fried rice     1    25000.00
cake           3    54001.50
00042|ff|10|1.234500e+03| 12.3%
this line goes to stderr
```

`fprintf(stderr, …)` writes to the error stream, which stays separate from the real output: here it appears after the table. Use it for warnings and diagnostics.

## Reading with scanf

`scanf` reads values in the same format language: `scanf("%d", &n)` stores an int into `n`. The `&` passes the variable's **address** so `scanf` can change it (lesson 17 explains addresses). `scanf` returns how many values it managed to read, and that return value is the only way to know whether the input was valid: always check it. `%s` reads one word; give it a width (`%19s`) so it cannot overflow the array.

```c run stdin="Sari 24\n1.5 2.25\n3\n"
#include <stdio.h>

int main(void) {
    char name[20];
    int age;
    if (scanf("%19s %d", name, &age) != 2) {
        printf("expected a name and an age\n");
        return 1;
    }
    printf("%s will be %d next year\n", name, age + 1);

    double value, sum = 0;
    int count = 0;
    while (scanf("%lf", &value) == 1) { // stops at end of input or at a non-number
        sum += value;
        count++;
    }
    printf("%d numbers, sum %.2f\n", count, sum);
    return 0;
}
```
```output
Sari will be 25 next year
3 numbers, sum 6.75
```

`%lf` reads a `double` (in `printf`, `%f` already means double). An array name like `name` is already an address, so it takes no `&`. `scanf` skips spaces and newlines between numbers, which is convenient, but after a bad value it stops and leaves the rest unread.

## Reading whole lines

For line-based input, read each line with `fgets(buf, sizeof buf, stdin)`, which keeps the newline and returns `NULL` at the end of input, then parse the line. `strcspn(buf, "\n")` finds the newline so you can cut it off. `strtol` converts text to a number and tells you where it stopped, so you can reject `12abc`.

```c run stdin="21\n12abc\n\n-4\n"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char line[100];
    int number = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0'; // remove the newline
        number++;
        char *end;
        long value = strtol(line, &end, 10);
        if (line[0] == '\0') {
            printf("%d: empty\n", number);
        } else if (*end != '\0') {
            printf("%d: \"%s\" is not a number\n", number, line);
        } else {
            printf("%d: %ld doubled is %ld\n", number, value, value * 2);
        }
    }
    return 0;
}
```
```output
1: 21 doubled is 42
2: "12abc" is not a number
3: empty
4: -4 doubled is -8
```

After `strtol`, `end` points at the first character it could not use: for a clean number that is the terminator. This pattern (read a line, then parse it) handles bad input gracefully, which `scanf` alone does not.

<!-- quiz -->
1. What does `scanf` return?
   - [ ] The value it read
   - [x] How many values it stored
   - [ ] Nothing
   > Compare it with the number you expected.
2. Why does `scanf("%d", &n)` need `&`?
   - [x] To pass n's address so scanf can store into it
   - [ ] It is a style rule
   - [ ] To print n
   > C passes arguments by value.
3. Which format reads a double with scanf?
   - [ ] `%f`
   - [x] `%lf`
   - [ ] `%d`
   > %f is for float in scanf.
4. What does `fgets` return at the end of input?
   - [ ] An empty string
   - [x] `NULL`
   - [ ] -1
   > Loop while it is not NULL.
<!-- /quiz -->
