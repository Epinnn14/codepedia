---
title: Exam: Strings and text
---

<!-- quiz -->
1. How many bytes does `char s[] = "abc";` use?
   - [ ] 3
   - [x] 4
   - [ ] 8
   > Three letters plus the terminating zero.
2. What does `strcmp(a, b)` return when the strings are equal?
   - [ ] 1
   - [x] 0
   - [ ] true
   > Test with `strcmp(a, b) == 0`.
3. Why cast to `unsigned char` before calling `toupper`?
   - [x] Negative char values are undefined behaviour for ctype functions
   - [ ] To make it uppercase
   - [ ] No reason
   > Bytes above 127 can be negative chars.
<!-- /quiz -->

<!-- task -->
## Initials and title case

Read a full name (ASCII letters, words separated by one or more spaces, at most 100 characters). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.

```c starter
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    char line[128];
    if (fgets(line, sizeof line, stdin) == NULL) {
        return 1;
    }
    // your code here
    printf("%s", line);
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    char line[128], titled[128] = "", initials[64] = "";
    if (fgets(line, sizeof line, stdin) == NULL) {
        return 1;
    }
    size_t t = 0, k = 0;
    int in_word = 0;
    for (size_t i = 0; line[i] != '\0'; i++) {
        unsigned char c = (unsigned char)line[i];
        if (isspace(c)) {
            in_word = 0;
            continue;
        }
        if (!in_word) {
            if (t > 0) {
                titled[t++] = ' ';
            }
            titled[t++] = (char)toupper(c);
            initials[k++] = (char)toupper(c);
            initials[k++] = '.';
            in_word = 1;
        } else {
            titled[t++] = (char)tolower(c);
        }
    }
    titled[t] = '\0';
    initials[k] = '\0';
    printf("%s\n%s\n", titled, initials);
    return 0;
}
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Theory.** A flag `in_word` tracks whether the previous character was part of a word, so the first letter after any run of spaces is detected. Building the result in a separate buffer with an index `t` lets you collapse repeated spaces. `isspace` also treats the newline as a separator.

**Practice.** Always write the `'\0'` terminator at the end of a string you build by hand.
<!-- /task -->

<!-- task -->
## Palindrome check

Each line is a phrase (ASCII, at most 200 characters). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.

```c starter
#include <ctype.h>
#include <stdio.h>

int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        // your code here
        printf("%s", line);
    }
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>

int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        char clean[256];
        size_t n = 0;
        for (size_t i = 0; line[i] != '\0'; i++) {
            unsigned char c = (unsigned char)line[i];
            if (isalnum(c)) {
                clean[n++] = (char)tolower(c);
            }
        }
        bool same = true;
        for (size_t i = 0; i < n / 2; i++) {
            if (clean[i] != clean[n - 1 - i]) {
                same = false;
                break;
            }
        }
        printf("%s\n", same ? "yes" : "no");
    }
    return 0;
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Theory.** First copy only the letters and digits, lower-cased, into `clean`; then compare from both ends toward the middle, which needs only `n / 2` comparisons and no reversed copy. `isalnum` and `tolower` take the character as `unsigned char`.

**Practice.** `break` stops at the first mismatch.
<!-- /task -->
