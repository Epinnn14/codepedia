---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Mengapa menulis prototipe di atas main?
   - [x] Agar main bisa memanggil fungsi yang didefinisikan di bawahnya
   - [ ] Demi kecepatan
   - [ ] Wajib untuk setiap fungsi
   > Fungsi harus dideklarasikan sebelum dipakai.
2. Bagaimana fungsi C mengembalikan dua hasil?
   - [x] Lewat parameter pointer, atau mengembalikan struct
   - [ ] return a, b;
   - [ ] Tidak bisa
   > Pemanggil mengirim &x untuk setiap output.
3. Apa yang dijanjikan `const int *values`?
   - [x] Fungsi tidak akan mengubah int lewat pointer ini
   - [ ] Pointer tidak pernah berpindah
   - [ ] Tidak ada
   > Compiler menolak penulisan lewat pointer itu.
<!-- /quiz -->

<!-- task -->
## Pengecek bilangan prima

Tulis `bool is_prime(long long n)` lalu pakai: untuk setiap baris masukan `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua baris, cetak `primes: <jumlah>`.

```c starter
#include <stdbool.h>
#include <stdio.h>

bool is_prime(long long n) {
    // tulis kodemu di sini
    return n == 2;
}

int main(void) {
    long long n;
    while (scanf("%lld", &n) == 1) {
        printf("%lld %d\n", n, is_prime(n));
    }
    return 0;
}
```

```c solution
#include <stdbool.h>
#include <stdio.h>

bool is_prime(long long n) {
    if (n < 2) {
        return false;
    }
    for (long long d = 2; d * d <= n; d++) {
        if (n % d == 0) {
            return false;
        }
    }
    return true;
}

int main(void) {
    long long n;
    int count = 0;
    while (scanf("%lld", &n) == 1) {
        if (is_prime(n)) {
            count++;
            printf("%lld prime\n", n);
        } else {
            printf("%lld not prime\n", n);
        }
    }
    printf("primes: %d\n", count);
    return 0;
}
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Teori.** Setiap pembagi di atas √n berpasangan dengan pembagi di bawah √n, jadi menguji selama `d * d <= n` sudah cukup: sekitar 31 623 percobaan untuk 1 000 000 007. Kembali lebih awal begitu pembagi ditemukan menjaga fungsinya tetap pendek.

**Praktik.** Tangani 0 dan 1 lebih dulu, dan pakai `long long` untuk `d * d` agar tidak overflow di dekat batas atas.
<!-- /task -->

<!-- task -->
## Min, maks, dan rata-rata

Tulis `int stats(const int *values, size_t n, int *min, int *max, double *mean)` yang mengisi ketiga output dan mengembalikan 1, atau mengembalikan 0 untuk array kosong. Baris pertama masukan adalah jumlah `n`, baris kedua berisi `n` bilangan bulat (n boleh 0, paling banyak 100). Cetak `min=<a> max=<b> mean=<m>` dengan satu desimal, atau `empty`.

```c starter
#include <stdio.h>

int stats(const int *values, size_t n, int *min, int *max, double *mean) {
    // tulis kodemu di sini
    return 0;
}

int main(void) {
    size_t n;
    int values[100];
    if (scanf("%zu", &n) != 1 || n > 100) {
        return 1;
    }
    for (size_t i = 0; i < n; i++) {
        scanf("%d", &values[i]);
    }
    int lo, hi;
    double mean;
    printf("%d\n", stats(values, n, &lo, &hi, &mean));
    return 0;
}
```

```c solution
#include <stdio.h>

int stats(const int *values, size_t n, int *min, int *max, double *mean) {
    if (n == 0) {
        return 0;
    }
    long sum = 0;
    *min = *max = values[0];
    for (size_t i = 0; i < n; i++) {
        if (values[i] < *min) {
            *min = values[i];
        }
        if (values[i] > *max) {
            *max = values[i];
        }
        sum += values[i];
    }
    *mean = (double)sum / n;
    return 1;
}

int main(void) {
    size_t n;
    int values[100];
    if (scanf("%zu", &n) != 1 || n > 100) {
        return 1;
    }
    for (size_t i = 0; i < n; i++) {
        scanf("%d", &values[i]);
    }
    int lo, hi;
    double mean;
    if (stats(values, n, &lo, &hi, &mean)) {
        printf("min=%d max=%d mean=%.1f\n", lo, hi, mean);
    } else {
        printf("empty\n");
    }
    return 0;
}
```

```tests
in:
3
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
2
-5 5
out:
min=-5 max=5 mean=0.0
---
in:
0
out:
empty
```

<!-- explain -->
**Teori.** C mengembalikan satu nilai, jadi ketiga hasil keluar lewat pointer yang disediakan pemanggil, dan nilai kembaliannya menyatakan apakah hasil itu sah. `const int *` membuat fungsi bisa membaca array tanpa bisa mengubahnya. Meng-cast `sum` ke `double` sebelum membagi mempertahankan pecahannya.

**Praktik.** Memulai `min` dan `max` dari elemen pertama menghindari nilai awal ajaib seperti `INT_MAX`.
<!-- /task -->
