---
title: Ujian: Loop dan perulangan
---

<!-- quiz -->
1. Apa yang dilakukan `continue` di loop for?
   - [ ] Keluar dari loop
   - [x] Melompat ke langkah dan pemeriksaan berikutnya
   - [ ] Mulai lagi dari i = 0
   > i++ tetap berjalan.
2. Loop mana yang selalu menjalankan badannya setidaknya sekali?
   - [ ] for
   - [ ] while
   - [x] do-while
   > Ia memeriksa di akhir.
3. Apa yang salah dengan `for (int i = 0; i <= n; i++) a[i] = 0;` untuk array berisi n int?
   - [ ] Tidak ada
   - [x] Ia menulis a[n], satu melewati akhir
   - [ ] Ia melewati a[0]
   > Pakai i < n.
<!-- /quiz -->

<!-- task -->
## Tabel perkalian

Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap angka rata kanan dalam 4 kolom.

```c starter
#include <stdio.h>

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) {
        return 1;
    }
    // tulis kodemu di sini
    printf("%d\n", n);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) {
        return 1;
    }
    for (int row = 1; row <= n; row++) {
        for (int col = 1; col <= n; col++) {
            printf("%4d", row * col);
        }
        printf("\n");
    }
    return 0;
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Teori.** Loop dalam berjalan sampai habis untuk setiap putaran loop luar, jadi badannya berjalan n × n kali. Menghitung dari 1 dengan `<=` langsung cocok dengan angka di tabel.

**Praktik.** `%4d` menjaga kolom tetap lurus; baris baru ditaruh setelah loop dalam, bukan di dalamnya.
<!-- /task -->

<!-- task -->
## Langkah Collatz

Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`. Nilainya bisa melebihi 2 miliar.

```c starter
#include <stdio.h>

int main(void) {
    long long start;
    while (scanf("%lld", &start) == 1) {
        // tulis kodemu di sini
        printf("%lld\n", start);
    }
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    long long start;
    while (scanf("%lld", &start) == 1) {
        long long n = start, peak = start;
        int steps = 0;
        while (n != 1) {
            n = n % 2 == 0 ? n / 2 : 3 * n + 1;
            steps++;
            if (n > peak) {
                peak = n;
            }
        }
        printf("%lld: %d steps, peak %lld\n", start, steps, peak);
    }
    return 0;
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Teori.** `while` cocok ketika jumlah putarannya tidak diketahui; kondisinya diperiksa sebelum setiap putaran, jadi `1` butuh nol langkah. Maksimum berjalan dimulai dari nilai pertama dan diperbarui setelah setiap langkah.

**Praktik.** `long long` memberi ruang untuk puncak yang besar; `int` bisa overflow untuk sebagian nilai awal.
<!-- /task -->
