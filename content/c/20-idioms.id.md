---
title: Idiom dan gaya
level: advanced
minutes: 25
summary: const correctness, size_t untuk ukuran, sizeof *ptr, designated initializer dan compound literal, enum sebagai ganti angka ajaib, memeriksa setiap nilai kembalian, fungsi string yang berbatas, dan penamaan.
---

## Kebiasaan kecil yang mencegah bug besar

- Pakai `const` untuk semua yang hanya dibaca fungsi: `const char *name`, `const Item *items`.
- Pakai `size_t` untuk ukuran, jumlah, dan indeks; itulah yang dikembalikan `sizeof` dan `strlen`.
- Tulis `malloc(n * sizeof *p)` alih-alih mengulang tipenya: tetap benar jika tipenya berubah.
- Pakai `snprintf` dan `strncat` dengan ukuran buffer, jangan pernah `gets`, dan hindari `strcpy` ke buffer berukuran tetap.
- Periksa setiap nilai kembalian yang bisa menandakan kegagalan.

```c run
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    const char *name;
    int qty;
    long price;
} Line;

long total(const Line *lines, size_t n) { // const: only reads
    long sum = 0;
    for (size_t i = 0; i < n; i++) {
        sum += lines[i].qty * lines[i].price;
    }
    return sum;
}

int main(void) {
    Line cart[] = {
        {.name = "tea", .qty = 2, .price = 5000},
        {.name = "cake", .qty = 1, .price = 18000},
        {.name = "rice", .price = 12000}, // qty defaults to 0
    };
    size_t n = sizeof cart / sizeof cart[0];
    printf("%zu lines, total %ld\n", n, total(cart, n));

    Line *copy = malloc(n * sizeof *copy); // sizeof *copy follows the pointer's type
    if (copy == NULL) {
        fprintf(stderr, "out of memory\n");
        return 1;
    }
    for (size_t i = 0; i < n; i++) {
        copy[i] = cart[i];
    }
    copy[2].qty = 3;
    printf("copy total %ld\n", total(copy, n));
    printf("compound literal total %ld\n", total((Line[]){{"water", 4, 3000}}, 1));
    free(copy);
    return 0;
}
```
```output
3 lines, total 28000
copy total 64000
compound literal total 12000
```

**Designated initializer** (`.qty = 2`) menamai setiap field, sehingga menambah field ke struct tidak diam-diam menggeser nilai, dan field yang tidak disebut menjadi nol. **Compound literal** seperti `(Line[]){…}` membuat array tanpa nama tepat di tempat yang membutuhkannya.

## Nama sebagai ganti angka ajaib

`enum` memberi nama pada konstanta integer yang berkaitan, `static const` memberi nama bertipe untuk satu nilai, dan `switch` atas enum memungkinkan compiler memperingatkan ketika ada case yang hilang (`-Wswitch`). Kelompokkan state yang berkaitan ke dalam struct alih-alih mengirim banyak parameter lepas.

```c run
#include <stdbool.h>
#include <stdio.h>

typedef enum { SIZE_SMALL, SIZE_MEDIUM, SIZE_LARGE, SIZE_COUNT } CupSize;

static const int PRICES[SIZE_COUNT] = {
    [SIZE_SMALL] = 15000,
    [SIZE_MEDIUM] = 20000,
    [SIZE_LARGE] = 26000,
};
static const char *const NAMES[SIZE_COUNT] = {"small", "medium", "large"};

typedef struct {
    CupSize size;
    bool extra_shot;
    int sugar_level; // 0 to 3
} Coffee;

int coffee_price(const Coffee *c) {
    return PRICES[c->size] + (c->extra_shot ? 6000 : 0);
}

int main(void) {
    Coffee orders[] = {
        {.size = SIZE_MEDIUM},
        {.size = SIZE_LARGE, .extra_shot = true, .sugar_level = 1},
    };
    for (size_t i = 0; i < sizeof orders / sizeof orders[0]; i++) {
        const Coffee *c = &orders[i];
        printf("%-6s shot:%d sugar:%d -> %d\n", NAMES[c->size], c->extra_shot, c->sugar_level,
               coffee_price(c));
    }
    return 0;
}
```
```output
medium shot:0 sugar:0 -> 20000
large  shot:1 sugar:1 -> 32000
```

Mengindeks tabel dengan `[SIZE_SMALL] = …` menjaga nama dan harga tetap selaras, dan `SIZE_COUNT` sebagai nilai enum terakhir memberi ukuran tabel secara gratis.

## Gaya

- Format dengan alat (`clang-format`) dan biarkan ia menyelesaikan perdebatan gaya.
- `snake_case` untuk fungsi dan variabel, `UPPER_CASE` untuk macro dan konstanta enum, awalan modul (`money_`, `order_`) untuk nama publik.
- Jaga fungsi tetap pendek, beri setiap fungsi aturan kepemilikan yang jelas untuk pointer yang dikembalikannya, dan dokumentasikan di header.
- Kompilasi dengan `-Wall -Wextra`, dan baca setiap warning.

<!-- quiz -->
1. Mengapa menulis `malloc(n * sizeof *p)`?
   - [x] Tetap benar jika tipe p berubah
   - [ ] Lebih cepat
   - [ ] Mengosongkan memori
   > Tidak ada nama tipe yang harus diselaraskan.
2. Apa yang dilakukan designated initializer pada field yang tidak disebut?
   - [ ] Membiarkan sampah
   - [x] Mengaturnya menjadi nol
   - [ ] Error kompilasi
   > Inisialisasi sebagian membuat sisanya nol.
3. Tipe mana yang sebaiknya menyimpan panjang array dan indeks?
   - [ ] `int`
   - [x] `size_t`
   - [ ] `char`
   > Itulah yang dikembalikan sizeof dan strlen.
4. Mengapa memakai enum alih-alih angka 0, 1, 2?
   - [x] Nama membuat kode mudah dibaca dan switch bisa memperingatkan case yang hilang
   - [ ] Enum lebih kecil
   - [ ] Angka tidak diizinkan
   > Angka ajaib menyembunyikan makna.
<!-- /quiz -->
