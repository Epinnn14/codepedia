---
title: List, array, dan tuple
level: intermediate
minutes: 30
summary: Array berukuran tetap, mengirim array beserta panjangnya, array 2D, mengurutkan dengan qsort, array yang bisa bertambah dengan malloc dan realloc, serta struct sebagai tuple.
---

## Array

`int scores[5];` menyediakan tempat untuk tepat lima int yang berdampingan di memori. Indeksnya dari 0 sampai 4, dan C **tidak** memeriksanya: menulis `scores[5]` diam-diam merusak apa pun yang berada setelahnya. Penginisialisasi bisa mengatur nilainya (`{90, 75}`), dan elemen yang tidak disebut menjadi 0.

Ketika kamu mengirim array ke fungsi, hanya alamat elemen pertamanya yang dikirim, sehingga fungsi tidak bisa mengetahui panjangnya: kirim panjangnya sebagai parameter `size_t` tersendiri.

<!-- diagram: list-index -->

```c run
#include <stdio.h>

double average(const int *values, size_t n) {
    long sum = 0;
    for (size_t i = 0; i < n; i++) {
        sum += values[i];
    }
    return n ? (double)sum / n : 0;
}

int main(void) {
    int scores[6] = {90, 75, 82};
    size_t n = sizeof scores / sizeof scores[0];
    for (size_t i = 0; i < n; i++) {
        printf("%d ", scores[i]);
    }
    printf("\n%.2f %.2f\n", average(scores, 3), average(scores, n));

    int grid[2][3] = {{1, 2, 3}, {4, 5, 6}};
    grid[1][2] = 60;
    for (int r = 0; r < 2; r++) {
        for (int c = 0; c < 3; c++) {
            printf("%3d", grid[r][c]);
        }
        printf("\n");
    }
    return 0;
}
```
```output
90 75 82 0 0 0 
82.33 41.17
  1  2  3
  4  5 60
```

Array 2D disimpan baris demi baris, jadi `grid[1][2]` adalah int keenam di memori.

## Mengurutkan dan mencari

`qsort` dari `<stdlib.h>` mengurutkan array apa pun. Kamu memberinya array, jumlah elemen, ukuran satu elemen, dan **fungsi pembanding** yang menerima dua pointer `const void *` dan mengembalikan int negatif, nol, atau positif. `bsearch` mencari item di array terurut dengan pembanding yang sama. Tulis pembanding dengan `(a > b) - (a < b)` alih-alih `a - b`, yang bisa overflow.

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int by_value(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

int by_name(const void *a, const void *b) {
    return strcmp(*(const char *const *)a, *(const char *const *)b);
}

int main(void) {
    int nums[] = {10, 9, 1, 25, 9};
    size_t n = sizeof nums / sizeof nums[0];
    qsort(nums, n, sizeof nums[0], by_value);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", nums[i]);
    }
    int key = 25;
    int *hit = bsearch(&key, nums, n, sizeof nums[0], by_value);
    printf("\n25 at index %td\n", hit ? hit - nums : -1);

    const char *names[] = {"Cici", "ana", "Budi"};
    qsort(names, 3, sizeof names[0], by_name);
    printf("%s %s %s\n", names[0], names[1], names[2]);
    return 0;
}
```
```output
1 9 9 10 25 
25 at index 4
Budi Cici ana
```

Untuk array berisi string, setiap elemennya adalah `const char *`, jadi pembanding menerima pointer **ke** pointer-pointer itu. `strcmp` membandingkan byte, itulah sebabnya `ana` yang berhuruf kecil berada setelah huruf kapital.

## Array yang bisa bertambah

Array tetap tidak bisa bertambah. Untuk list yang ukurannya baru diketahui saat program berjalan, alokasikan memori di **heap** dengan `malloc` dan perbesar dengan `realloc`, menggandakan kapasitas ketika penuh agar penambahan tetap cepat secara rata-rata. Setiap `malloc` yang berhasil butuh tepat satu `free` (pelajaran 17 membahas lebih dalam).

```c run
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *items;
    size_t len, cap;
} IntList;

int push(IntList *list, int value) {
    if (list->len == list->cap) {
        size_t cap = list->cap ? list->cap * 2 : 4;
        int *bigger = realloc(list->items, cap * sizeof *bigger);
        if (bigger == NULL) {
            return 0; // out of memory: the old block is still valid
        }
        list->items = bigger;
        list->cap = cap;
    }
    list->items[list->len++] = value;
    return 1;
}

int main(void) {
    IntList squares = {0};
    for (int i = 1; i <= 10; i++) {
        push(&squares, i * i);
        printf("len %zu cap %zu\n", squares.len, squares.cap);
    }
    printf("last %d\n", squares.items[squares.len - 1]);
    free(squares.items);
    return 0;
}
```
```output
len 1 cap 4
len 2 cap 4
len 3 cap 4
len 4 cap 4
len 5 cap 8
len 6 cap 8
len 7 cap 8
len 8 cap 8
len 9 cap 16
len 10 cap 16
last 100
```

`realloc` bisa memindahkan bloknya, jadi selalu simpan hasilnya ke variabel sementara dulu: jika gagal dan kamu menimpa satu-satunya pointer, memori lama bocor. `IntList squares = {0};` mengatur semua field menjadi nol, dan `realloc(NULL, …)` berperilaku seperti `malloc`.

## Tuple

C tidak punya tuple; `struct` kecil mengelompokkan nilai bertipe berbeda, dan kamu bisa mengembalikannya sebagai nilai: `struct MinMax { int lo, hi; }`. Pelajaran 11 membahas struct secara rinci.

<!-- quiz -->
1. Apa yang terjadi ketika kamu menulis ke `arr[10]` pada array berisi 10 elemen?
   - [ ] Error kompilasi
   - [x] Undefined behaviour: memori setelah array tertimpa
   - [ ] Array-nya bertambah
   > C tidak memeriksa indeks.
2. Mengapa panjang dikirim bersama array?
   - [x] Fungsi hanya menerima pointer ke elemen pertama
   - [ ] Lebih cepat
   - [ ] qsort membutuhkannya
   > Array berubah menjadi pointer saat dikirim.
3. Mengapa menulis `(x > y) - (x < y)` di pembanding alih-alih `x - y`?
   - [x] x - y bisa overflow untuk nilai besar
   - [ ] Mengurutkan menurun
   - [ ] qsort mewajibkannya
   > Overflow memberi tanda yang salah.
4. Mengapa hasil `realloc` disimpan ke variabel sementara dulu?
   - [x] Jika mengembalikan NULL, pointer asli masih dibutuhkan untuk membebaskan blok lama
   - [ ] Hanya gaya
   - [ ] realloc mengembalikan salinan
   > Menimpanya akan membocorkan memori.
<!-- /quiz -->
