---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. What does `malloc` return when it fails?
   - [x] `NULL`
   - [ ] -1
   - [ ] It throws
   > Always check before using the pointer.
2. What does `free(NULL)` do?
   - [ ] Crashes
   - [x] Nothing, it is allowed
   - [ ] Frees everything
   > That keeps cleanup code simple.
3. Why return an error code and pass the result through a pointer?
   - [x] Every possible result value stays usable, and the error is separate
   - [ ] It is faster
   - [ ] C requires it
   > A sentinel like -1 might be a valid result.
<!-- /quiz -->

<!-- task -->
## Config validator

Each line is `key=value`. Write `int parse_line(const char *line, char *key, size_t key_size, long *value)` returning `0` on success or an error code: `1` missing `=`, `2` empty key, `3` bad number (the value must be a whole number from 0 to 65535). An `error_text` function turns codes into `missing '='`, `empty key` and `bad number`. Print `<key> = <value>` or `line <n>: <error>`, numbering lines from 1. Keys are at most 31 characters; trim spaces around key and value.

```c starter
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int parse_line(const char *line, char *key, size_t key_size, long *value) {
    // your code here
    return 1;
}

int main(void) {
    char line[256], key[32];
    long value;
    int n = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        n++;
        printf("line %d: code %d\n", n, parse_line(line, key, sizeof key, &value));
    }
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

const char *error_text(int code) {
    switch (code) {
        case 1: return "missing '='";
        case 2: return "empty key";
        case 3: return "bad number";
    }
    return "unknown error";
}

int parse_line(const char *line, char *key, size_t key_size, long *value) {
    const char *eq = strchr(line, '=');
    if (eq == NULL) {
        return 1;
    }
    const char *start = line, *stop = eq;
    while (start < stop && isspace((unsigned char)*start)) {
        start++;
    }
    while (stop > start && isspace((unsigned char)stop[-1])) {
        stop--;
    }
    if (start == stop) {
        return 2;
    }
    snprintf(key, key_size, "%.*s", (int)(stop - start), start);

    const char *text = eq + 1;
    char *end;
    long n = strtol(text, &end, 10);
    while (isspace((unsigned char)*end)) {
        end++;
    }
    if (end == text || *end != '\0' || n < 0 || n > 65535) {
        return 3;
    }
    *value = n;
    return 0;
}

int main(void) {
    char line[256], key[32];
    long value;
    int n = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        n++;
        int code = parse_line(line, key, sizeof key, &value);
        if (code == 0) {
            printf("%s = %ld\n", key, value);
        } else {
            printf("line %d: %s\n", n, error_text(code));
        }
    }
    return 0;
}
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Theory.** C has no exceptions, so `parse_line` returns a code (0 for success) and sends the real results out through `key` and `value`. A separate function maps codes to messages, keeping wording out of the parser. `strtol` skips leading spaces; trailing spaces are skipped by hand before checking that nothing else follows.

**Practice.** `%.*s` copies exactly the trimmed part of the key without changing the input line.
<!-- /task -->

<!-- task -->
## Safe division chain

Each line is a start number followed by divisors (integers, at most 20 per line). Divide the start by each divisor in turn with integer division. Write `int chain(const long *nums, size_t n, long *out)` returning 0 on success or -1 if any divisor is zero. Print the result, `undefined` for a zero divisor, or `invalid` when a word on the line is not a number.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int chain(const long *nums, size_t n, long *out) {
    // your code here
    return -1;
}

int main(void) {
    char line[512];
    while (fgets(line, sizeof line, stdin) != NULL) {
        printf("%s", line);
    }
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int chain(const long *nums, size_t n, long *out) {
    if (n == 0) {
        return -1;
    }
    long acc = nums[0];
    for (size_t i = 1; i < n; i++) {
        if (nums[i] == 0) {
            return -1;
        }
        acc /= nums[i];
    }
    *out = acc;
    return 0;
}

int main(void) {
    char line[512];
    while (fgets(line, sizeof line, stdin) != NULL) {
        long nums[20];
        size_t n = 0;
        int valid = 1;
        for (char *word = strtok(line, " \t\n"); word && n < 20; word = strtok(NULL, " \t\n")) {
            char *end;
            nums[n] = strtol(word, &end, 10);
            if (*end != '\0') {
                valid = 0;
                break;
            }
            n++;
        }
        long result;
        if (!valid) {
            printf("invalid\n");
        } else if (chain(nums, n, &result) == 0) {
            printf("%ld\n", result);
        } else {
            printf("undefined\n");
        }
    }
    return 0;
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Theory.** Dividing by zero in C is undefined behaviour (it can crash or silently stop the program), so the function checks every divisor **before** dividing and reports the problem through its return value. Integer division truncates toward zero, so -9 / 2 is -4.

**Practice.** `strtok` splits the line into words; `*end != '\0'` after `strtol` catches words like `two`.
<!-- /task -->
