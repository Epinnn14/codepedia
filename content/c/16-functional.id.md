---
title: Pemrograman fungsional
level: advanced
minutes: 25
summary: Mengirim fungsi sebagai argumen, menulis map, filter, dan reduce atas array, callback dengan pointer konteks sebagai pengganti closure, dan menyusun fungsi-fungsi kecil.
---

## Fungsi sebagai nilai

Fungsi C bukan closure, tetapi pointer fungsi tetap memungkinkanmu mengirim perilaku sebagai argumen. Dengannya kamu bisa menulis sendiri fungsi bantu tingkat tinggi yang klasik: **map** menerapkan fungsi ke setiap elemen, **filter** mempertahankan elemen yang diterima predikat, dan **reduce** melipat semuanya menjadi satu nilai. Setiap langkah melakukan satu hal dan bisa diuji sendiri.

<!-- diagram: pipeline -->

```c run
#include <stdbool.h>
#include <stdio.h>

void map(const int *in, int *out, size_t n, int (*f)(int)) {
    for (size_t i = 0; i < n; i++) {
        out[i] = f(in[i]);
    }
}

size_t filter(const int *in, int *out, size_t n, bool (*keep)(int)) {
    size_t k = 0;
    for (size_t i = 0; i < n; i++) {
        if (keep(in[i])) {
            out[k++] = in[i];
        }
    }
    return k;
}

long reduce(const int *in, size_t n, long start, long (*f)(long, int)) {
    long acc = start;
    for (size_t i = 0; i < n; i++) {
        acc = f(acc, in[i]);
    }
    return acc;
}

int square(int x) {
    return x * x;
}
bool is_even(int x) {
    return x % 2 == 0;
}
long sum(long acc, int x) {
    return acc + x;
}

void print(const char *label, const int *a, size_t n) {
    printf("%s:", label);
    for (size_t i = 0; i < n; i++) {
        printf(" %d", a[i]);
    }
    printf("\n");
}

int main(void) {
    int nums[] = {1, 2, 3, 4, 5, 6};
    int squares[6], evens[6];
    map(nums, squares, 6, square);
    size_t k = filter(squares, evens, 6, is_even);
    print("squares", squares, 6);
    print("even squares", evens, k);
    printf("sum %ld\n", reduce(evens, k, 0, sum));
    return 0;
}
```
```output
squares: 1 4 9 16 25 36
even squares: 4 16 36
sum 56
```

Pemanggil memiliki array output dan `filter` mengembalikan berapa elemen yang diisinya, sehingga tidak ada memori yang dialokasikan diam-diam di belakang pemanggil.

## Callback dengan konteks

Closure menangkap variabel dari tempat ia ditulis. Callback C tidak bisa, jadi pustaka mengirim `void *context` tambahan (sering disebut `user_data`) ke setiap pemanggilan; callback meng-cast-nya kembali ke tipe yang diharapkannya. Dengan cara ini kamu bisa "menambah 7 ke semuanya" atau "mempertahankan nilai di atas ambang" tanpa variabel global.

```c run
#include <stdbool.h>
#include <stdio.h>

typedef bool (*Predicate)(int value, void *ctx);

size_t count_if(const int *a, size_t n, Predicate p, void *ctx) {
    size_t c = 0;
    for (size_t i = 0; i < n; i++) {
        c += p(a[i], ctx);
    }
    return c;
}

bool above(int value, void *ctx) {
    return value > *(int *)ctx;
}

typedef struct {
    int lo, hi;
} Range;

bool in_range(int value, void *ctx) {
    const Range *r = ctx;
    return value >= r->lo && value <= r->hi;
}

void for_each(const int *a, size_t n, void (*f)(int, void *), void *ctx) {
    for (size_t i = 0; i < n; i++) {
        f(a[i], ctx);
    }
}

void running_total(int value, void *ctx) {
    long *total = ctx;
    *total += value;
    printf("%ld ", *total);
}

int main(void) {
    int temps[] = {29, 31, 30, 35, 34, 28};
    int limit = 30;
    Range comfy = {28, 31};
    printf("above %d: %zu\n", limit, count_if(temps, 6, above, &limit));
    printf("in %d..%d: %zu\n", comfy.lo, comfy.hi, count_if(temps, 6, in_range, &comfy));
    long total = 0;
    for_each(temps, 6, running_total, &total);
    printf("\nfinal %ld\n", total);
    return 0;
}
```
```output
above 30: 3
in 28..31: 4
29 60 90 125 159 187 
final 187
```

`running_total` mengubah state lewat konteksnya, versi C dari closure dengan variabel tangkapan yang bisa diubah.

## Menyusun fungsi

Pipeline juga bisa berupa data: array berisi pointer fungsi yang diterapkan berurutan. Mengubah perilakunya lalu berarti mengubah array-nya, bukan kode yang menjalankannya.

```c run
#include <stdio.h>

typedef double (*Step)(double);

double add_tax(double x) {
    return x * 1.11;
}
double round_hundred(double x) {
    return (long)(x / 100 + 0.5) * 100.0;
}
double minus_voucher(double x) {
    return x > 10000 ? x - 10000 : 0;
}

double run(double x, const Step *steps, size_t n) {
    for (size_t i = 0; i < n; i++) {
        x = steps[i](x);
    }
    return x;
}

int main(void) {
    Step checkout[] = {minus_voucher, add_tax, round_hundred};
    Step other_order[] = {add_tax, round_hundred, minus_voucher};
    double prices[] = {25000, 8000, 123456};
    for (int i = 0; i < 3; i++) {
        printf("%9.0f -> %9.0f | %9.0f\n", prices[i], run(prices[i], checkout, 3),
               run(prices[i], other_order, 3));
    }
    return 0;
}
```
```output
    25000 ->     16700 |     17800
     8000 ->         0 |         0
   123456 ->    125900 |    127000
```

Tiga langkah yang sama dengan urutan berbeda memberi total yang berbeda, hal yang mudah dilihat dan diuji ketika urutannya berupa daftar fungsi.

<!-- quiz -->
1. Apa yang dibutuhkan fungsi filter dari pemanggil di C?
   - [x] Input, buffer output, panjang, dan fungsi predikat
   - [ ] Sebuah lambda
   - [ ] Tidak ada
   > Ia mengembalikan berapa item yang dipertahankannya.
2. Mengapa callback C sering menerima `void *ctx`?
   - [x] Untuk membawa data tambahan, karena C tidak punya closure
   - [ ] Demi kecepatan
   - [ ] Diwajibkan compiler
   > Callback meng-cast-nya kembali ke tipe sebenarnya.
3. Apa yang dilakukan reduce?
   - [x] Melipat semua elemen menjadi satu nilai
   - [ ] Menghapus elemen
   - [ ] Mengurutkan
   > Jumlah, hasil kali, dan maks adalah reduksi.
4. Apa itu `Step checkout[]` di contoh terakhir?
   - [x] Array berisi pointer fungsi yang diterapkan berurutan
   - [ ] Daftar angka
   - [ ] Sebuah macro
   > Perilaku yang disimpan sebagai data.
<!-- /quiz -->
