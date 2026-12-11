---
title: Exam: Memory, references and copying
---

<!-- quiz -->
1. Where does memory from `malloc` live?
   - [ ] On the stack
   - [x] On the heap, until you free it
   - [ ] In a register
   > It outlives the function that allocated it.
2. What is a dangling pointer?
   - [x] A pointer to memory that was freed or went out of scope
   - [ ] A NULL pointer
   - [ ] A pointer to a constant
   > Using it is undefined behaviour.
3. What does a deep copy of a struct with a `char *name` do?
   - [ ] Copies the pointer only
   - [x] Allocates a new buffer and copies the text
   - [ ] Frees the original
   > Each copy then owns its own text.
<!-- /quiz -->

<!-- task -->
## Duplicate and join

Write `char *join_words(char **words, size_t n, const char *sep)` that returns a new heap string with the words joined by `sep` (an empty string for `n == 0`), and `char *str_dup(const char *s)`. Read words until the end of input, storing a `str_dup` copy of each in a growable array of `char *`. Print the words joined by `, `, then joined by `-`, then `<n> words, <bytes> bytes` where bytes is the length of the first joined string. Free everything.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *str_dup(const char *s) {
    // your code here
    return NULL;
}

char *join_words(char **words, size_t n, const char *sep) {
    return str_dup("");
}

int main(void) {
    char word[64];
    size_t n = 0;
    while (scanf("%63s", word) == 1) {
        n++;
    }
    printf("%zu words\n", n);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *str_dup(const char *s) {
    char *copy = malloc(strlen(s) + 1);
    if (copy) {
        strcpy(copy, s);
    }
    return copy;
}

char *join_words(char **words, size_t n, const char *sep) {
    size_t total = 1;
    for (size_t i = 0; i < n; i++) {
        total += strlen(words[i]) + (i ? strlen(sep) : 0);
    }
    char *out = malloc(total);
    if (out == NULL) {
        return NULL;
    }
    out[0] = '\0';
    for (size_t i = 0; i < n; i++) {
        if (i) {
            strcat(out, sep);
        }
        strcat(out, words[i]);
    }
    return out;
}

int main(void) {
    char word[64];
    char **words = NULL;
    size_t n = 0, cap = 0;
    while (scanf("%63s", word) == 1) {
        if (n == cap) {
            cap = cap ? cap * 2 : 4;
            char **bigger = realloc(words, cap * sizeof *bigger);
            if (bigger == NULL) {
                return 1;
            }
            words = bigger;
        }
        words[n++] = str_dup(word);
    }
    char *a = join_words(words, n, ", ");
    char *b = join_words(words, n, "-");
    printf("%s\n%s\n%zu words, %zu bytes\n", a, b, n, strlen(a));
    free(a);
    free(b);
    for (size_t i = 0; i < n; i++) {
        free(words[i]);
    }
    free(words);
    return 0;
}
```

```tests
in:
nasi goreng spesial
out:
nasi, goreng, spesial
nasi-goreng-spesial
3 words, 21 bytes
---
in:
solo
out:
solo
solo
1 words, 4 bytes
---
in:
a b
c d e
out:
a, b, c, d, e
a-b-c-d-e
5 words, 13 bytes
```

<!-- explain -->
**Theory.** `word` is reused for every read, so storing `word` itself would leave every element pointing at the same buffer (a shallow copy). `str_dup` gives each word its own heap copy. `join_words` first measures the exact size (plus one for the terminator), then allocates once. Every `malloc` has one matching `free`: the two joined strings, each word, and the array of pointers.

**Practice.** Free the words before freeing the array that holds their pointers.
<!-- /task -->

<!-- task -->
## Linked stack

Implement a stack of ints as a singly linked list: `push` allocates a node, `pop` removes the top node, frees it and returns 1 (or 0 when empty), and `stack_free` releases all nodes. Each input line is `push N`, `pop` or `peek`. Print `popped <n>` / `peeked <n>`, or `empty`. At the end print `left <count>` and free the stack.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct Node {
    int value;
    struct Node *next;
} Node;

// your code here

int main(void) {
    char cmd[16];
    while (scanf("%15s", cmd) == 1) {
        printf("%s\n", cmd);
        scanf("%*[^\n]");
    }
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct Node {
    int value;
    struct Node *next;
} Node;

int push(Node **top, int value) {
    Node *n = malloc(sizeof *n);
    if (n == NULL) {
        return 0;
    }
    n->value = value;
    n->next = *top;
    *top = n;
    return 1;
}

int pop(Node **top, int *out) {
    if (*top == NULL) {
        return 0;
    }
    Node *old = *top;
    *out = old->value;
    *top = old->next;
    free(old);
    return 1;
}

void stack_free(Node **top) {
    int ignored;
    while (pop(top, &ignored)) {
    }
}

int main(void) {
    Node *top = NULL;
    char cmd[16];
    while (scanf("%15s", cmd) == 1) {
        int v;
        if (strcmp(cmd, "push") == 0) {
            scanf("%d", &v);
            push(&top, v);
        } else if (strcmp(cmd, "pop") == 0) {
            pop(&top, &v) ? printf("popped %d\n", v) : printf("empty\n");
        } else {
            top ? printf("peeked %d\n", top->value) : printf("empty\n");
        }
    }
    int count = 0;
    for (Node *n = top; n; n = n->next) {
        count++;
    }
    printf("left %d\n", count);
    stack_free(&top);
    return 0;
}
```

```tests
in:
push 1
push 2
peek
pop
pop
pop
out:
peeked 2
popped 2
popped 1
empty
left 0
---
in:
peek
push 5
push 6
push 7
pop
out:
empty
popped 7
left 2
---
in:
push -3
out:
left 1
```

<!-- explain -->
**Theory.** Each node lives on the heap and points to the one below it. `push` and `pop` take `Node **top` (a pointer to the caller's pointer) because they must change which node is on top. `pop` saves the value and the next pointer **before** freeing the node: reading `old->next` after `free(old)` would be a use-after-free.

**Practice.** `stack_free` reuses `pop`, so there is only one place that frees nodes.
<!-- /task -->
