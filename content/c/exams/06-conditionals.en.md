---
title: Exam: Conditions and decisions
---

<!-- quiz -->
1. Which condition is true in C?
   - [ ] `if (0)`
   - [x] `if (-1)`
   - [ ] `if (NULL)`
   > Any non-zero value is true.
2. What does a missing `break` cause in a switch?
   - [x] Fall-through into the next case
   - [ ] A compile error
   - [ ] Nothing
   > Comment intentional fall-through.
3. How do you compare two strings in an if?
   - [ ] `a == b`
   - [x] `strcmp(a, b) == 0`
   - [ ] `switch`
   > == compares addresses.
<!-- /quiz -->

<!-- task -->
## Grade letters

Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char line[64];
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        // your code here
        printf("%s\n", line);
    }
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

const char *letter(const char *text) {
    char *end;
    long score = strtol(text, &end, 10);
    if (end == text || *end != '\0' || score < 0 || score > 100) {
        return "invalid";
    }
    if (score >= 85) {
        return "A";
    } else if (score >= 70) {
        return "B";
    } else if (score >= 55) {
        return "C";
    }
    return "D";
}

int main(void) {
    char line[64];
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        printf("%s %s\n", line, letter(line));
    }
    return 0;
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Theory.** Validate first and return early; then an `else if` chain from the highest grade down only needs a lower bound in each test, because higher scores were already taken by earlier branches.

**Practice.** Test both sides of every boundary (84 and 85, 54 and 55): off-by-one mistakes live there.
<!-- /task -->

<!-- task -->
## Calculator commands

Each line is `a op b` with integers and an operator character `+ - * / %`. Use a `switch` on the operator to print the result. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.

```c starter
#include <stdio.h>

int main(void) {
    long a, b;
    char op;
    while (scanf("%ld %c %ld", &a, &op, &b) == 3) {
        // your code here
        printf("%ld %c %ld\n", a, op, b);
    }
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    long a, b;
    char op;
    while (scanf("%ld %c %ld", &a, &op, &b) == 3) {
        switch (op) {
            case '+': printf("%ld\n", a + b); break;
            case '-': printf("%ld\n", a - b); break;
            case '*': printf("%ld\n", a * b); break;
            case '/':
            case '%':
                if (b == 0) {
                    printf("error: division by zero\n");
                } else {
                    printf("%ld\n", op == '/' ? a / b : a % b);
                }
                break;
            default: printf("error: unknown operator %c\n", op);
        }
    }
    return 0;
}
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Theory.** `switch` on a `char` jumps straight to the matching case. Grouping `'/'` and `'%'` lets both share the zero check, a deliberate use of fall-through. Division truncates toward zero, so -9 / 2 is -4 and -9 % 2 is -1.

**Practice.** `%c` in scanf with a space before it (`" %c"`, here provided by the space after `%ld`) skips spaces before reading the operator.
<!-- /task -->
