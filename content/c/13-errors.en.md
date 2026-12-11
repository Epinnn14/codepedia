---
title: Errors and exceptions
level: intermediate
minutes: 30
summary: C has no exceptions: return codes, out-parameters, errno and strerror, checking every call, cleaning up with a single exit path, and assert for bugs.
---

## Errors are return values

C has no exceptions. A function that can fail says so through its return value, and the caller checks it right away. Common conventions:

- Return `0` for success and a non-zero error code for failure, and pass results out through pointer parameters.
- Return a pointer, with `NULL` meaning failure (`malloc`, `fopen`, `strchr`).
- Return a count, with a smaller count meaning trouble (`scanf`, `fread`).

Ignoring a return value is the most common source of C bugs.

<!-- diagram: exception-flow -->

```c run
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

typedef enum { OK = 0, ERR_EMPTY, ERR_NOT_NUMBER, ERR_RANGE } ParseError;

const char *error_text(ParseError e) {
    switch (e) {
        case OK: return "ok";
        case ERR_EMPTY: return "empty input";
        case ERR_NOT_NUMBER: return "not a number";
        case ERR_RANGE: return "age out of range";
    }
    return "unknown error";
}

ParseError parse_age(const char *text, int *out) {
    if (text[0] == '\0') {
        return ERR_EMPTY;
    }
    char *end;
    errno = 0;
    long n = strtol(text, &end, 10);
    if (*end != '\0') {
        return ERR_NOT_NUMBER;
    }
    if (errno == ERANGE || n < 0 || n > 150) {
        return ERR_RANGE;
    }
    *out = (int)n;
    return OK;
}

int main(void) {
    const char *inputs[] = {"42", "abc", "200", "", "99999999999999999999"};
    for (int i = 0; i < 5; i++) {
        int age;
        ParseError e = parse_age(inputs[i], &age);
        if (e == OK) {
            printf("\"%s\": age %d\n", inputs[i], age);
        } else {
            printf("\"%s\": error %d, %s\n", inputs[i], e, error_text(e));
        }
    }
    return 0;
}
```
```output
"42": age 42
"abc": error 2, not a number
"200": error 3, age out of range
"": error 1, empty input
"99999999999999999999": error 3, age out of range
```

The result goes out through `int *out`, and the return value is reserved for the error. An `enum` gives each error a name and `error_text` turns it into a message, the C version of an exception class with a message.

## errno and strerror

Many library functions report the reason for a failure in the global variable `errno` (from `<errno.h>`); `strerror(errno)` turns it into a readable message and `perror("context")` prints one to stderr. Only read `errno` right after a call that reported failure, since successful calls may leave old values in it.

```c run
#include <errno.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *f = fopen("settings.ini", "r");
    if (f == NULL) {
        printf("could not open settings.ini: %s (errno %d)\n", strerror(errno), errno);
        printf("using defaults\n");
    } else {
        fclose(f);
    }
    return 0;
}
```
```output
could not open settings.ini: No such file or directory (errno 44)
using defaults
```

## Cleaning up on every path

When a function acquires several resources (memory, files) and any step can fail, each failure must release what was already acquired. The idiomatic C pattern is a single cleanup section at the end, reached with `goto`: every failure jumps there, and the cleanup frees whatever is not `NULL`. It avoids repeating the cleanup code in every branch.

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// copies text into two new buffers; returns 0 on success, -1 on failure
int make_pair(const char *text, char **upper_out, char **reversed_out) {
    int status = -1;
    size_t n = strlen(text);
    char *upper = NULL, *reversed = NULL;

    upper = malloc(n + 1);
    if (upper == NULL) {
        goto cleanup;
    }
    reversed = malloc(n + 1);
    if (reversed == NULL) {
        goto cleanup;
    }
    for (size_t i = 0; i < n; i++) {
        upper[i] = (text[i] >= 'a' && text[i] <= 'z') ? text[i] - 32 : text[i];
        reversed[i] = text[n - 1 - i];
    }
    upper[n] = reversed[n] = '\0';
    *upper_out = upper;
    *reversed_out = reversed;
    upper = reversed = NULL; // ownership passed to the caller
    status = 0;

cleanup:
    free(upper); // free(NULL) does nothing
    free(reversed);
    return status;
}

int main(void) {
    char *up, *rev;
    if (make_pair("nasi goreng", &up, &rev) == 0) {
        printf("%s / %s\n", up, rev);
        free(up);
        free(rev);
    }
    return 0;
}
```
```output
NASI GORENG / gnerog isan
```

`free(NULL)` is defined to do nothing, which keeps the cleanup block simple. Setting the local pointers to `NULL` after handing them to the caller stops the cleanup from freeing memory the caller now owns.

## assert for bugs

`assert(condition)` from `<assert.h>` stops the program with a message when the condition is false. Use it for things that can only be false if the program itself is wrong (a broken invariant), never for bad user input or a missing file. Building with `-DNDEBUG` removes all asserts, so never put necessary work inside one.

<!-- quiz -->
1. How does a C function usually report failure?
   - [ ] By throwing an exception
   - [x] Through its return value, such as -1, non-zero or NULL
   - [ ] By printing
   > The caller must check it.
2. When is `errno` meaningful?
   - [ ] Always
   - [x] Right after a call that reported failure
   - [ ] Only at program start
   > Successful calls may leave stale values.
3. Why use `goto cleanup` in C?
   - [x] To release resources in one place on every failure path
   - [ ] It is faster
   - [ ] To loop
   > One exit path, no duplicated cleanup.
4. Should `assert` check user input?
   - [ ] Yes
   - [x] No, asserts are for bugs and can be compiled out
   - [ ] Only numbers
   > NDEBUG removes them.
<!-- /quiz -->
