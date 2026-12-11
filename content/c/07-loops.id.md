---
title: Loop dan perulangan
level: beginner
minutes: 20
summary: Loop for dengan penghitung, while dan do-while, break dan continue, loop bersarang, serta kesalahan loop yang umum seperti selisih satu.
---

## for

`for (init; kondisi; langkah) { … }` adalah pekerja utamanya: menginisialisasi penghitung, memeriksa kondisi sebelum setiap putaran, dan menjalankan langkah setelah setiap putaran. Deklarasikan penghitung di dalam `for` agar hanya ada di dalam loop. Array dimulai dari indeks 0, jadi loop atas `n` item berjalan selama `i < n`.

```c run
#include <stdio.h>

int main(void) {
    for (int i = 0; i < 5; i++) {
        printf("%d ", i);
    }
    printf("\n");
    for (int i = 10; i > 0; i -= 3) {
        printf("%d ", i);
    }
    printf("\n");
    int prices[] = {12000, 5000, 18000, 7500};
    int n = sizeof prices / sizeof prices[0];
    int total = 0;
    for (int i = 0; i < n; i++) {
        total += prices[i];
    }
    printf("%d items, total %d, average %.1f\n", n, total, (double)total / n);
    return 0;
}
```
```output
0 1 2 3 4 
10 7 4 1 
4 items, total 42500, average 10625.0
```

`sizeof prices / sizeof prices[0]` menghitung jumlah elemen array yang dideklarasikan di cakupan yang sama. Cara ini **tidak** berlaku untuk pointer, seperti array yang dikirim ke fungsi (pelajaran 9).

## while dan do-while

`while (kondisi)` mengulang selama kondisinya terpenuhi dan menjadi pilihan alami ketika jumlah putarannya tidak diketahui sebelumnya. `do { … } while (kondisi);` memeriksa di akhir, sehingga badannya berjalan setidaknya sekali, cocok untuk menu dan permintaan ulang.

```c run
#include <stdio.h>

int main(void) {
    int balance = 1000000, years = 0;
    while (balance < 2000000) {
        balance += balance * 7 / 100;
        years++;
    }
    printf("doubled after %d years: %d\n", years, balance);

    int n = 0;
    do {
        printf("runs once even though n is %d\n", n);
    } while (n > 0);

    int digits = 0, number = 90210;
    do {
        digits++;
        number /= 10;
    } while (number != 0);
    printf("%d digits\n", digits);
    return 0;
}
```
```output
doubled after 11 years: 2104847
runs once even though n is 0
5 digits
```

Menghitung digit memakai `do-while` agar angka `0` tetap dihitung sebagai satu digit.

## break, continue, dan loop bersarang

`break` langsung keluar dari loop terdalam; `continue` melompat ke putaran berikutnya. Di loop bersarang, `break` hanya keluar dari loop dalam, jadi untuk menghentikan semuanya pakai flag, taruh loop-nya di fungsi lalu `return`, atau (seperlunya) `goto`.

```c run
#include <stdbool.h>
#include <stdio.h>

int main(void) {
    for (int i = 1; i <= 10; i++) {
        if (i % 3 == 0) {
            continue; // skip multiples of 3
        }
        if (i > 8) {
            break;
        }
        printf("%d ", i);
    }
    printf("\n");

    for (int row = 1; row <= 3; row++) {
        for (int col = 1; col <= 4; col++) {
            printf("%4d", row * col);
        }
        printf("\n");
    }

    int grid[3][3] = {{1, 2, 3}, {4, 0, 6}, {7, 8, 9}};
    bool found = false;
    for (int r = 0; r < 3 && !found; r++) {
        for (int c = 0; c < 3; c++) {
            if (grid[r][c] == 0) {
                printf("zero at row %d col %d\n", r, c);
                found = true;
                break;
            }
        }
    }
    return 0;
}
```
```output
1 2 4 5 7 8 
   1   2   3   4
   2   4   6   8
   3   6   9  12
zero at row 1 col 1
```

Kondisi loop luar `r < 3 && !found` adalah pola flag: begitu loop dalam mengatur `found`, loop luar juga berhenti.

<!-- quiz -->
1. Berapa kali `for (int i = 0; i < 5; i++)` berjalan?
   - [ ] 4
   - [x] 5
   - [ ] 6
   > i bernilai 0, 1, 2, 3, 4.
2. Kapan do-while menjadi pilihan yang tepat?
   - [x] Ketika badannya harus berjalan setidaknya sekali
   - [ ] Tidak pernah
   - [ ] Untuk menghitung naik
   > Kondisinya diperiksa di akhir.
3. Dari mana `break` di dalam loop dalam keluar?
   - [ ] Kedua loop
   - [x] Hanya loop dalam
   - [ ] Fungsinya
   > Pakai flag atau return untuk menghentikan yang luar.
4. Apakah `sizeof arr / sizeof arr[0]` berlaku untuk parameter array sebuah fungsi?
   - [ ] Ya
   - [x] Tidak, parameternya sebenarnya pointer
   - [ ] Hanya untuk array char
   > Kirim panjangnya secara terpisah.
<!-- /quiz -->
