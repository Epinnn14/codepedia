---
title: Ujian: Memori, referensi, dan penyalinan
---

<!-- quiz -->
1. Di mana memori dari `malloc` berada?
   - [ ] Di stack
   - [x] Di heap, sampai kamu membebaskannya
   - [ ] Di register
   > Ia hidup lebih lama dari fungsi yang mengalokasikannya.
2. Apa itu dangling pointer?
   - [x] Pointer ke memori yang sudah dibebaskan atau keluar dari cakupan
   - [ ] Pointer NULL
   - [ ] Pointer ke konstanta
   > Memakainya adalah undefined behaviour.
3. Apa yang dilakukan salinan dalam dari struct dengan `char *name`?
   - [ ] Hanya menyalin pointer-nya
   - [x] Mengalokasikan buffer baru dan menyalin teksnya
   - [ ] Membebaskan yang asli
   > Setiap salinan lalu memiliki teksnya sendiri.
<!-- /quiz -->

<!-- task -->
## Gandakan dan gabungkan

Tulis `char *join_words(char **words, size_t n, const char *sep)` yang mengembalikan string heap baru berisi kata-kata yang digabung dengan `sep` (string kosong untuk `n == 0`), dan `char *str_dup(const char *s)`. Baca kata sampai input habis, simpan salinan `str_dup` dari masing-masing dalam array `char *` yang bisa bertambah. Cetak kata-katanya digabung dengan `, `, lalu digabung dengan `-`, lalu `<n> words, <bytes> bytes` dengan bytes adalah panjang string gabungan pertama. Bebaskan semuanya.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *str_dup(const char *s) {
    // tulis kodemu di sini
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
**Teori.** `word` dipakai ulang untuk setiap pembacaan, jadi menyimpan `word` itu sendiri akan membuat setiap elemen menunjuk ke buffer yang sama (salinan dangkal). `str_dup` memberi setiap kata salinan heap-nya sendiri. `join_words` lebih dulu mengukur ukuran persisnya (ditambah satu untuk penutup), lalu mengalokasikan sekali. Setiap `malloc` punya satu `free` yang cocok: dua string gabungan, setiap kata, dan array berisi pointer.

**Praktik.** Bebaskan kata-katanya sebelum membebaskan array yang menyimpan pointer-nya.
<!-- /task -->

<!-- task -->
## Stack berantai

Implementasikan stack berisi int sebagai singly linked list: `push` mengalokasikan sebuah node, `pop` menghapus node teratas, membebaskannya, dan mengembalikan 1 (atau 0 ketika kosong), dan `stack_free` melepaskan semua node. Setiap baris masukan berupa `push N`, `pop`, atau `peek`. Cetak `popped <n>` / `peeked <n>`, atau `empty`. Di akhir cetak `left <jumlah>` lalu bebaskan stack-nya.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct Node {
    int value;
    struct Node *next;
} Node;

// tulis kodemu di sini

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
**Teori.** Setiap node tinggal di heap dan menunjuk ke node di bawahnya. `push` dan `pop` menerima `Node **top` (pointer ke pointer milik pemanggil) karena keduanya harus mengubah node mana yang berada di atas. `pop` menyimpan nilai dan pointer next **sebelum** membebaskan node: membaca `old->next` setelah `free(old)` adalah use-after-free.

**Praktik.** `stack_free` memakai ulang `pop`, jadi hanya ada satu tempat yang membebaskan node.
<!-- /task -->
