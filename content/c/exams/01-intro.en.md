---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. What must `main` return when a C program succeeds?
   - [x] `0`
   - [ ] `1`
   - [ ] Nothing
   > Non-zero signals failure to the operating system.
2. What does `printf("%d\n", 5)` print?
   - [ ] `%d`
   - [x] `5` and a newline
   - [ ] `5\n` literally
   > %d is replaced by the int argument.
3. Is reading past the end of an array caught by C?
   - [ ] Yes, always
   - [x] No, it is undefined behaviour
   - [ ] Only at compile time
   > Use assert and careful bounds.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line (letters and spaces only, at most 50 characters) and print exactly three lines: `Hello, <name>!`, `Welcome to C.` and `<name> has <n> characters.` where `n` is the length of the name.

```c starter
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[64];
    if (fgets(name, sizeof name, stdin) == NULL) {
        return 1;
    }
    name[strcspn(name, "\n")] = '\0';
    // your code here
    printf("%s\n", name);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[64];
    if (fgets(name, sizeof name, stdin) == NULL) {
        return 1;
    }
    name[strcspn(name, "\n")] = '\0';
    printf("Hello, %s!\n", name);
    printf("Welcome to C.\n");
    printf("%s has %zu characters.\n", name, strlen(name));
    return 0;
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to C.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to C.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to C.
Al has 2 characters.
```

<!-- explain -->
**Theory.** `fgets` reads one line including its newline; `strcspn(name, "\n")` finds the position of the newline (or the end) and writing `'\0'` there cuts it off. `strlen` counts bytes up to the terminator and returns a `size_t`, printed with `%zu`.

**Practice.** Without removing the newline, `Hello, Sari` would be followed by a line break before the `!`.
<!-- /task -->

<!-- task -->
## Name in a box

Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.

```c starter
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[64];
    if (fgets(name, sizeof name, stdin) == NULL) {
        return 1;
    }
    name[strcspn(name, "\n")] = '\0';
    // your code here
    printf("| %s |\n", name);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <string.h>

void edge(size_t width) {
    putchar('+');
    for (size_t i = 0; i < width; i++) {
        putchar('-');
    }
    printf("+\n");
}

int main(void) {
    char name[64];
    if (fgets(name, sizeof name, stdin) == NULL) {
        return 1;
    }
    name[strcspn(name, "\n")] = '\0';
    size_t width = strlen(name) + 2;
    edge(width);
    printf("| %s |\n", name);
    edge(width);
    return 0;
}
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Theory.** C has no string repeat function, so a loop with `putchar` prints the dashes. The width is the name's length plus the two spaces around it.

**Practice.** Putting the edge in a function means the top and bottom lines cannot get out of step.
<!-- /task -->
