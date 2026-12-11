---
title: Ujian: Interface dan generic
---

<!-- quiz -->
1. Bagaimana memanggil fungsi yang disimpan di `BinaryOp op`?
   - [x] `op(2, 3)`
   - [ ] `*op[2, 3]`
   - [ ] `call op`
   > `(*op)(2, 3)` juga bisa.
2. Mengapa `base` menjadi field pertama `Circle` di contoh vtable?
   - [x] Agar pointer Circle dan pointer base-nya punya alamat yang sama
   - [ ] Urutan abjad
   - [ ] Tidak ada alasan
   > Itu membuat cast-nya sah.
3. Apa yang dibutuhkan fungsi generik C selain `void *`?
   - [x] Ukuran elemen dan fungsi yang memahami tipe sebenarnya
   - [ ] Tidak ada
   - [ ] Sebuah template
   > Seperti qsort.
<!-- /quiz -->

<!-- task -->
## Barang berharga

Bangun sebuah interface: `typedef struct { long (*price)(const void *); void (*label)(const void *, char *, size_t); } PricedVT;` dan struct item yang menyimpan `const PricedVT *` beserta datanya. Implementasikan untuk makanan (`food NAMA HARGA`, label adalah namanya) dan tiket (`ticket ACARA KURSI EACH`, label `<acara> x<kursi>`, harga kursi × each). Untuk setiap baris masukan cetak `<label>: <harga>`, lalu `total <jumlah>`.

```c starter
#include <stdio.h>
#include <string.h>

typedef struct {
    long (*price)(const void *);
    void (*label)(const void *, char *, size_t);
} PricedVT;

// tulis kodemu di sini

int main(void) {
    char kind[16];
    while (scanf("%15s", kind) == 1) {
        scanf("%*[^\n]");
        printf("%s\n", kind);
    }
    return 0;
}
```

```c solution
#include <stdio.h>
#include <string.h>

typedef struct {
    long (*price)(const void *);
    void (*label)(const void *, char *, size_t);
} PricedVT;

typedef struct {
    const PricedVT *vt;
    char name[32];
    long a, b; // food: price in a; ticket: seats in a, each in b
} Item;

static long food_price(const void *self) {
    return ((const Item *)self)->a;
}
static void food_label(const void *self, char *out, size_t size) {
    snprintf(out, size, "%s", ((const Item *)self)->name);
}
static long ticket_price(const void *self) {
    const Item *t = self;
    return t->a * t->b;
}
static void ticket_label(const void *self, char *out, size_t size) {
    const Item *t = self;
    snprintf(out, size, "%s x%ld", t->name, t->a);
}

static const PricedVT FOOD = {food_price, food_label};
static const PricedVT TICKET = {ticket_price, ticket_label};

int main(void) {
    char kind[16];
    long total = 0;
    while (scanf("%15s", kind) == 1) {
        Item it = {0};
        if (strcmp(kind, "food") == 0) {
            it.vt = &FOOD;
            scanf("%31s %ld", it.name, &it.a);
        } else {
            it.vt = &TICKET;
            scanf("%31s %ld %ld", it.name, &it.a, &it.b);
        }
        char label[64];
        it.vt->label(&it, label, sizeof label);
        long p = it.vt->price(&it);
        printf("%s: %ld\n", label, p);
        total += p;
    }
    printf("total %ld\n", total);
    return 0;
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Teori.** Vtable menyimpan satu pointer fungsi per operasi, dan setiap jenis item menunjuk ke tabelnya sendiri. Loop pencetak hanya memanggil `it.vt->label` dan `it.vt->price`, jadi tidak pernah memeriksa jenis yang dimilikinya; menambah jenis baru berarti menulis dua fungsi dan satu tabel. Method menerima `const void *self` lalu meng-cast-nya kembali, pola yang sama dengan yang dipakai `qsort`.

**Praktik.** Menulis label ke buffer yang disediakan pemanggil dengan `snprintf` menghindari pengembalian pointer ke array lokal.
<!-- /task -->

<!-- task -->
## Terbesar generik

Tulis `const void *largest(const void *base, size_t n, size_t size, int (*cmp)(const void *, const void *))` yang mengembalikan pointer ke elemen terbesar (yang pertama bila seri) atau `NULL` ketika `n` bernilai 0. Masukan terdiri dari tiga baris: bilangan bulat, lalu desimal, lalu kata (masing-masing boleh kosong; paling banyak 50 item per baris, kata paling banyak 31 huruf). Cetak `largest: <nilai>` atau `largest: none` untuk setiap baris; cetak desimal dengan `%g`.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

const void *largest(const void *base, size_t n, size_t size,
                    int (*cmp)(const void *, const void *)) {
    // tulis kodemu di sini
    return NULL;
}

int main(void) {
    char line[2048];
    while (fgets(line, sizeof line, stdin)) {
        printf("largest: none\n");
    }
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

const void *largest(const void *base, size_t n, size_t size,
                    int (*cmp)(const void *, const void *)) {
    if (n == 0) {
        return NULL;
    }
    const char *best = base;
    for (size_t i = 1; i < n; i++) {
        const char *item = (const char *)base + i * size;
        if (cmp(item, best) > 0) {
            best = item;
        }
    }
    return best;
}

int cmp_long(const void *a, const void *b) {
    long x = *(const long *)a, y = *(const long *)b;
    return (x > y) - (x < y);
}
int cmp_double(const void *a, const void *b) {
    double x = *(const double *)a, y = *(const double *)b;
    return (x > y) - (x < y);
}
int cmp_word(const void *a, const void *b) {
    return strcmp(a, b);
}

int main(void) {
    char line[2048];
    long ints[50];
    double reals[50];
    char words[50][32];
    size_t ni = 0, nr = 0, nw = 0;
    int offset;

    if (fgets(line, sizeof line, stdin)) {
        for (char *p = line; ni < 50 && sscanf(p, "%ld%n", &ints[ni], &offset) == 1; p += offset) {
            ni++;
        }
    }
    if (fgets(line, sizeof line, stdin)) {
        for (char *p = line; nr < 50 && sscanf(p, "%lf%n", &reals[nr], &offset) == 1; p += offset) {
            nr++;
        }
    }
    if (fgets(line, sizeof line, stdin)) {
        for (char *p = line; nw < 50 && sscanf(p, "%31s%n", words[nw], &offset) == 1; p += offset) {
            nw++;
        }
    }

    const long *li = largest(ints, ni, sizeof ints[0], cmp_long);
    const double *lr = largest(reals, nr, sizeof reals[0], cmp_double);
    const char *lw = largest(words, nw, sizeof words[0], cmp_word);
    li ? printf("largest: %ld\n", *li) : printf("largest: none\n");
    lr ? printf("largest: %g\n", *lr) : printf("largest: none\n");
    lw ? printf("largest: %s\n", lw) : printf("largest: none\n");
    return 0;
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Teori.** `largest` tidak pernah melihat nilainya sendiri: ia melangkah di memori `size` byte sekaligus (sebagai `const char *`, sehingga aritmetikanya menghitung byte) dan bertanya kepada `cmp` mana yang lebih besar. Setiap fungsi pembanding mengubah `void *` kembali ke tipe elemen sebenarnya; untuk kata `char[32]`, pointer elemennya sudah berupa string. Memakai `>` mempertahankan elemen pertama bila seri.

**Praktik.** `%n` di `sscanf` menyimpan berapa karakter yang sudah dipakai, sehingga loop bisa menelusuri satu baris nilai.
<!-- /task -->
