---
title: Ujian: Map, dictionary, dan set
---

<!-- quiz -->
1. Untuk apa hash table memakai nilai hash?
   - [x] Untuk memilih bucket
   - [ ] Untuk mengurutkan kunci
   - [ ] Untuk mengenkripsi nilai
   > hash % jumlah_bucket.
2. Mengapa map contoh menyalin setiap kunci dengan malloc?
   - [x] Agar tidak bergantung pada buffer pemanggil yang tetap tidak berubah
   - [ ] Demi kecepatan
   - [ ] Kunci wajib di heap
   > Map memiliki kuncinya dan membebaskannya.
3. Mana set sederhana untuk huruf kecil?
   - [x] `bool seen[26]` yang diindeks dengan `c - 'a'`
   - [ ] Linked list
   - [ ] Sebuah string
   > Hurufnya adalah indeks.
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca seluruh teks. Hitung kata tanpa membedakan besar kecil huruf, dengan kata berupa deretan huruf ASCII (selain huruf memisahkan kata; panjang kata paling banyak 31 huruf; paling banyak 1000 kata berbeda). Cetak 3 yang paling sering sebagai `<kata> <jumlah>`, seri diputus menurut abjad. Cetak lebih sedikit jika kata berbeda lebih sedikit.

```c starter
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char word[32];
    int count;
} WordCount;

int main(void) {
    static WordCount words[1000];
    size_t n = 0;
    // tulis kodemu di sini
    printf("%zu\n", n);
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char word[32];
    int count;
} WordCount;

static WordCount words[1000];
static size_t n = 0;

void add_word(const char *w) {
    for (size_t i = 0; i < n; i++) {
        if (strcmp(words[i].word, w) == 0) {
            words[i].count++;
            return;
        }
    }
    snprintf(words[n].word, sizeof words[n].word, "%s", w);
    words[n].count = 1;
    n++;
}

int by_count(const void *a, const void *b) {
    const WordCount *x = a, *y = b;
    if (x->count != y->count) {
        return y->count - x->count;
    }
    return strcmp(x->word, y->word);
}

int main(void) {
    char current[32];
    size_t len = 0;
    int c;
    while ((c = getchar()) != EOF) {
        if (isalpha(c)) {
            if (len < sizeof current - 1) {
                current[len++] = (char)tolower(c);
            }
        } else if (len > 0) {
            current[len] = '\0';
            add_word(current);
            len = 0;
        }
    }
    if (len > 0) {
        current[len] = '\0';
        add_word(current);
    }
    qsort(words, n, sizeof words[0], by_count);
    for (size_t i = 0; i < n && i < 3; i++) {
        printf("%s %d\n", words[i].word, words[i].count);
    }
    return 0;
}
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Teori.** Membaca satu karakter sekaligus dengan `getchar` dan mengumpulkan huruf ke `current` memecah kata di setiap karakter yang bukan huruf. Tabel di sini adalah array yang dicari secara linear, cukup untuk beberapa ratus kata; hash table akan membuat setiap pencarian berwaktu konstan untuk teks besar. Mengurutkan berdasarkan jumlah menurun, lalu kata, memberi tiga teratas.

**Praktik.** Jangan lupa kata terakhir ketika input tidak diakhiri pemisah.
<!-- /task -->

<!-- task -->
## Irisan kelas

Baris pertama mendaftar id siswa di kelas A, baris kedua di kelas B (bilangan bulat dari 0 sampai 999 dipisah spasi; sebuah baris boleh kosong; id boleh berulang). Cetak tiga baris: `both: …`, `only A: …`, `only B: …`, masing-masing berisi id menaik dipisah spasi, atau `-` ketika kosong. Pakai dua array `bool` sebagai set.

```c starter
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

static bool in_a[1000], in_b[1000];

void read_set(bool *set) {
    char line[4096];
    if (fgets(line, sizeof line, stdin) == NULL) {
        return;
    }
    // tulis kodemu di sini
}

int main(void) {
    read_set(in_a);
    read_set(in_b);
    return 0;
}
```

```c solution
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

static bool in_a[1000], in_b[1000];

void read_set(bool *set) {
    char line[4096];
    if (fgets(line, sizeof line, stdin) == NULL) {
        return;
    }
    char *p = line, *end;
    for (long id = strtol(p, &end, 10); end != p; id = strtol(p, &end, 10)) {
        set[id] = true;
        p = end;
    }
}

void show(const char *label, bool want_a, bool want_b) {
    printf("%s:", label);
    bool any = false;
    for (int id = 0; id < 1000; id++) {
        if (in_a[id] == want_a && in_b[id] == want_b && (want_a || want_b)) {
            printf(" %d", id);
            any = true;
        }
    }
    printf("%s\n", any ? "" : " -");
}

int main(void) {
    read_set(in_a);
    read_set(in_b);
    show("both", true, true);
    show("only A", true, false);
    show("only B", false, true);
    return 0;
}
```

```tests
in:
3 1 2
2 4 3
out:
both: 2 3
only A: 1
only B: 4
---
in:
7 7 9
9
out:
both: 9
only A: 7
only B: -
---
in:

500 0
out:
both: -
only A: -
only B: 0 500
```

<!-- explain -->
**Teori.** Ketika nilai berasal dari rentang kecil yang diketahui, array `bool` yang diindeks dengan nilai itu adalah set paling sederhana dan paling cepat: menambah, menguji, dan menghapus masing-masing satu akses array, pengulangan tidak berbahaya, dan menelusuri array secara berurutan memberi output terurut secara gratis. Irisan dan selisih hanyalah kombinasi dari kedua flag.

**Praktik.** Pemanggilan `strtol` berulang menelusuri satu baris angka: setiap pemanggilan dimulai di tempat pemanggilan sebelumnya berakhir, dan berhenti ketika `end` tidak bergerak.
<!-- /task -->
