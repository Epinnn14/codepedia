---
title: Strings and text
level: beginner
minutes: 25
summary: Strings as char arrays ending in a zero byte, string literals, strlen, strcmp, strcpy and snprintf, searching with strchr and strstr, and changing case.
---

## A string is an array of char

C has no string type. A string is a sequence of `char` ending with a zero byte `'\0'` that marks the end. `char name[] = "Sari";` creates an array of 5 bytes: the four letters plus the terminator. Functions in `<string.h>` walk the bytes until they find that zero.

```c run
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[] = "Sari";
    printf("%s has %zu letters, array size %zu\n", name, strlen(name), sizeof name);
    for (size_t i = 0; name[i] != '\0'; i++) {
        printf("[%c]", name[i]);
    }
    printf("\n");
    name[0] = 'M'; // arrays can be changed
    printf("%s\n", name);

    const char *greeting = "hello"; // a pointer to a read-only literal
    printf("%s %c %zu\n", greeting, greeting[1], strlen(greeting));
    return 0;
}
```
```output
Sari has 4 letters, array size 5
[S][a][r][i]
Mari
hello e 5
```

`sizeof name` counts the terminator, `strlen` does not. A string literal like `"hello"` lives in read-only memory, so point at it with `const char *`; changing it is undefined behaviour.

## Comparing and copying

`==` on two strings compares their **addresses**, not their contents. Use `strcmp(a, b)`, which returns 0 when equal, a negative number when `a` sorts first and a positive one otherwise. To copy or build a string into an array, `snprintf(buf, sizeof buf, …)` is the safe choice: it never writes past the buffer and always adds the terminator. `strcpy` and `strcat` do not check the size.

```c run
#include <stdio.h>
#include <string.h>

int main(void) {
    char a[] = "apple";
    char b[] = "apple";
    printf("same address? %d  same text? %d\n", a == b, strcmp(a, b) == 0);
    printf("%d %d\n", strcmp("apple", "banana") < 0, strcmp("pear", "Pear") > 0);

    char label[12];
    int n = snprintf(label, sizeof label, "%s-%03d", "order", 7);
    printf("%s (%d chars)\n", label, n);
    n = snprintf(label, sizeof label, "%s", "a very long name");
    printf("%s (wanted %d chars)\n", label, n);

    char full[32] = "Budi";
    strncat(full, " Santoso", sizeof full - strlen(full) - 1);
    printf("%s\n", full);
    return 0;
}
```
```output
same address? 0  same text? 1
1 1
order-007 (9 chars)
a very long (wanted 16 chars)
Budi Santoso
```

When the text does not fit, `snprintf` cuts it and returns how many characters it **wanted** to write, so `n >= sizeof label` tells you the result was truncated. Lower-case letters sort after upper-case ones in ASCII, which is why `"pear"` compares greater than `"Pear"`.

## Searching and changing case

`strchr(s, c)` finds the first character `c` and `strstr(s, sub)` finds a substring; both return a pointer into `s`, or `NULL` if not found. Subtracting `s` from that pointer gives the index. `<ctype.h>` has `toupper`, `tolower`, `isdigit`, `isalpha` and `isspace` for single characters.

```c run
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    const char *email = "sari.dewi@example.com";
    const char *at = strchr(email, '@');
    if (at != NULL) {
        printf("user: %.*s, domain: %s, @ at index %td\n", (int)(at - email), email, at + 1,
               at - email);
    }
    printf("%s\n", strstr(email, "dewi") ? "contains dewi" : "no dewi");

    char shout[] = "Halo, Dunia 2026";
    int digits = 0;
    for (char *p = shout; *p; p++) {
        *p = (char)toupper((unsigned char)*p);
        if (isdigit((unsigned char)*p)) {
            digits++;
        }
    }
    printf("%s, %d digits\n", shout, digits);
    return 0;
}
```
```output
user: sari.dewi, domain: example.com, @ at index 9
contains dewi
HALO, DUNIA 2026, 4 digits
```

`%.*s` prints only the first N characters, with N passed as an argument. The cast to `unsigned char` before `toupper` and `isdigit` avoids undefined behaviour for bytes above 127. These functions work byte by byte, so accented letters in UTF-8 (which take two or more bytes) need a Unicode library.

<!-- quiz -->
1. How does C know where a string ends?
   - [ ] It stores the length
   - [x] A zero byte `'\0'` marks the end
   - [ ] At the first space
   > strlen counts bytes up to that zero.
2. What does `a == b` compare for two char arrays?
   - [ ] Their contents
   - [x] Their addresses
   - [ ] Their lengths
   > Use strcmp for contents.
3. Why prefer `snprintf` over `strcpy`?
   - [x] It never writes past the buffer size you give it
   - [ ] It is shorter to type
   - [ ] strcpy is deprecated in C17
   > Buffer overflows are a classic security bug.
4. What does `strchr(s, '@')` return when there is no @?
   - [ ] -1
   - [x] `NULL`
   - [ ] 0
   > Always check before using the pointer.
<!-- /quiz -->
