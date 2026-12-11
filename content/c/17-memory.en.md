---
title: Memory, references and copying
level: advanced
minutes: 35
summary: Addresses and pointers, the stack and the heap, malloc and free, pointer arithmetic, shallow versus deep copies of structs, and the classic memory bugs: leaks, dangling pointers and double free.
---

## Addresses and pointers

Every variable lives at an address in memory. `&x` gives that address, and a **pointer** variable stores it: `int *p = &x;`. Reading or writing `*p` (dereferencing) works on `x` itself. A pointer that points nowhere should be `NULL`. Pointers are how C passes large data without copying, lets functions change their arguments, and manages heap memory.

<!-- diagram: names-objects -->

```c run
#include <stdio.h>

int main(void) {
    int x = 10;
    int *p = &x;
    *p = 25; // changes x
    printf("x=%d *p=%d same address: %d\n", x, *p, p == &x);

    int a[4] = {10, 20, 30, 40};
    int *q = a; // an array name becomes a pointer to its first element
    printf("%d %d %d\n", *q, *(q + 2), q[3]);
    q++;
    printf("after q++: %d, moved %td element(s), %zu bytes\n", *q, q - a, (q - a) * sizeof *q);

    int *nothing = NULL;
    if (nothing == NULL) {
        printf("check for NULL before using a pointer\n");
    }
    return 0;
}
```
```output
x=25 *p=25 same address: 1
10 30 40
after q++: 20, moved 1 element(s), 4 bytes
check for NULL before using a pointer
```

**Pointer arithmetic** counts in elements, not bytes: `q + 2` skips two ints. `q[3]` is just shorthand for `*(q + 3)`, which is why arrays and pointers feel interchangeable.

## Stack and heap

Local variables live on the **stack**: they are created when the function starts and vanish when it returns, so never return the address of a local. Memory from `malloc` lives on the **heap** until you `free` it, so it can outlive the function that created it. Every `malloc` needs exactly one `free`; forgetting it is a **leak**, freeing twice or using memory after `free` is undefined behaviour.

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *repeat(const char *word, int times) {
    size_t len = strlen(word);
    char *out = malloc(len * times + 1); // heap: survives the return
    if (out == NULL) {
        return NULL;
    }
    out[0] = '\0';
    for (int i = 0; i < times; i++) {
        strcat(out, word);
    }
    return out;
}

/* WRONG: returns the address of a local that dies with the function
char *broken(void) {
    char buf[16] = "temporary";
    return buf;
}
*/

int main(void) {
    char *s = repeat("na", 4);
    printf("%s (%zu chars)\n", s, strlen(s));
    free(s);
    s = NULL; // the pointer would dangle otherwise

    int *counts = calloc(5, sizeof *counts); // like malloc, but zero-filled
    counts[2] = 7;
    for (int i = 0; i < 5; i++) {
        printf("%d ", counts[i]);
    }
    printf("\n");
    free(counts);
    return 0;
}
```
```output
nananana (8 chars)
0 0 7 0 0 
```

Setting a pointer to `NULL` right after `free` turns a later accidental use into an obvious `NULL` check instead of a silent read of recycled memory. Tools such as Valgrind and AddressSanitizer (`-fsanitize=address`) find leaks and use-after-free on a desktop.

## Shallow and deep copies

Assigning a struct copies its fields. If a field is a pointer, only the **address** is copied, so both structs now share the same heap buffer: a **shallow copy**. Changing the text through one changes it for both, and freeing both is a double free. A **deep copy** allocates a new buffer and copies the contents.

<!-- diagram: shallow-copy -->

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int id;
    char *name; // owned heap string
} User;

char *dup_string(const char *s) {
    char *copy = malloc(strlen(s) + 1);
    if (copy) {
        strcpy(copy, s);
    }
    return copy;
}

User user_copy(const User *u) { // deep copy
    User c = *u;
    c.name = dup_string(u->name);
    return c;
}

int main(void) {
    User a = {1, dup_string("sari")};
    User shallow = a;          // shares a.name
    User deep = user_copy(&a); // owns its own buffer

    a.name[0] = 'S';
    printf("a=%s shallow=%s deep=%s\n", a.name, shallow.name, deep.name);
    printf("shallow shares the buffer: %d, deep does: %d\n", shallow.name == a.name,
           deep.name == a.name);

    free(a.name); // frees the shared buffer once
    free(deep.name);
    // free(shallow.name); would be a double free
    return 0;
}
```
```output
a=Sari shallow=Sari deep=sari
shallow shares the buffer: 1, deep does: 0
```

Decide who **owns** each heap buffer and document it: the owner frees it, everyone else only borrows. That single rule prevents leaks, double frees and dangling pointers, and it is exactly what Rust's compiler checks for you.

<!-- quiz -->
1. What does `*p = 5;` do when `p = &x`?
   - [x] Sets x to 5
   - [ ] Sets p to 5
   - [ ] Nothing
   > Dereferencing writes to the pointed-to variable.
2. Why must you not return the address of a local array?
   - [x] The local disappears when the function returns
   - [ ] It is too slow
   - [ ] Arrays cannot be returned
   > Use malloc or let the caller pass a buffer.
3. What does `q + 2` mean for an `int *q`?
   - [ ] Two bytes further
   - [x] Two ints further
   - [ ] The value plus 2
   > Pointer arithmetic counts elements.
4. What does assigning a struct with a `char *` field copy?
   - [ ] The whole string
   - [x] Only the pointer, so both share the string
   - [ ] Nothing
   > Write a deep-copy function when you need independence.
<!-- /quiz -->
