---
title: Ujian: Modul dan paket
---

<!-- quiz -->
1. Apa arti fungsi `static` di tingkat file?
   - [x] Hanya terlihat di dalam file .c-nya
   - [ ] Berjalan sekali
   - [ ] Tidak punya parameter
   > Cara C membuat sesuatu menjadi privat.
2. File mana yang biasanya berisi `#ifndef MONEY_H`?
   - [x] money.h
   - [ ] money.c
   - [ ] main.c
   > Itu include guard-nya.
3. Mengapa parameter macro dibungkus kurung?
   - [x] Macro menempelkan teks, jadi operator bisa terikat dengan salah
   - [ ] Gaya
   - [ ] Diwajibkan compiler
   > SQUARE(2 + 3) menunjukkan alasannya.
<!-- /quiz -->

<!-- task -->
## Modul suhu

Tulis sebuah "modul" dengan fungsi publik `temp_c_to_f`, `temp_f_to_c`, dan `temp_c_to_k` (semuanya `double -> double`) serta fungsi bantu `static` `round1` yang dipakai ketiganya untuk membulatkan ke satu desimal. Setiap baris masukan berisi angka dan konversi yang ditulis seperti `20 C>F`, `68 F>C`, atau `0 C>K`; cetak nilai hasil konversi dengan satu desimal, atau `unsupported`.

```c starter
#include <math.h>
#include <stdio.h>
#include <string.h>

/* ---- temp module ---- */
// tulis kodemu di sini

/* ---- main ---- */
int main(void) {
    double value;
    char conv[8];
    while (scanf("%lf %7s", &value, conv) == 2) {
        printf("%.1f %s\n", value, conv);
    }
    return 0;
}
```

```c solution
#include <math.h>
#include <stdio.h>
#include <string.h>

/* ---- temp module ---- */
static double round1(double x) {
    return round(x * 10.0) / 10.0;
}

double temp_c_to_f(double c) {
    return round1(c * 9.0 / 5.0 + 32.0);
}

double temp_f_to_c(double f) {
    return round1((f - 32.0) * 5.0 / 9.0);
}

double temp_c_to_k(double c) {
    return round1(c + 273.15);
}

/* ---- main ---- */
int main(void) {
    double value;
    char conv[8];
    while (scanf("%lf %7s", &value, conv) == 2) {
        if (strcmp(conv, "C>F") == 0) {
            printf("%.1f\n", temp_c_to_f(value));
        } else if (strcmp(conv, "F>C") == 0) {
            printf("%.1f\n", temp_f_to_c(value));
        } else if (strcmp(conv, "C>K") == 0) {
            printf("%.1f\n", temp_c_to_k(value));
        } else {
            printf("unsupported\n");
        }
    }
    return 0;
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Teori.** Di proyek sungguhan, tiga fungsi publik itu akan dideklarasikan di `temp.h` dan didefinisikan di `temp.c`, sementara `round1` tetap `static` di dalam `temp.c`: file lain tidak bisa memanggilnya atau bentrok dengan `round1` lain. Awalan `temp_` mencegah nama publik saling bertabrakan, karena C tidak punya namespace.

**Praktik.** `round` berasal dari `<math.h>`; mengalikan dengan 10 sebelum membulatkan mempertahankan satu desimal.
<!-- /task -->

<!-- task -->
## Macro yang aman

Definisikan macro `SQUARE(x)`, `MAX(a, b)`, dan `CLAMP(x, lo, hi)` yang bekerja dengan benar ketika argumennya berupa ekspresi, ditambah `ARRAY_LEN(a)` untuk jumlah elemen array. Setiap baris masukan berisi tiga bilangan bulat `a b c`. Cetak `SQUARE(a+b)=<v> MAX(a,b)*2=<v> CLAMP(c,a,b)=<v>` (anggap a ≤ b). Terakhir cetak `lines <n>` dengan `n` jumlah baris, yang dikumpulkan ke array berisi paling banyak 10 baris dengan panjang dari `ARRAY_LEN`.

```c starter
#include <stdio.h>

// tulis kodemu di sini

int main(void) {
    int a, b, c;
    while (scanf("%d %d %d", &a, &b, &c) == 3) {
        printf("%d %d %d\n", a, b, c);
    }
    return 0;
}
```

```c solution
#include <stdio.h>

#define SQUARE(x) ((x) * (x))
#define MAX(a, b) ((a) > (b) ? (a) : (b))
#define CLAMP(x, lo, hi) ((x) < (lo) ? (lo) : (x) > (hi) ? (hi) : (x))
#define ARRAY_LEN(a) (sizeof(a) / sizeof((a)[0]))

int main(void) {
    int rows[10][3];
    size_t n = 0;
    int a, b, c;
    while (n < ARRAY_LEN(rows) && scanf("%d %d %d", &a, &b, &c) == 3) {
        rows[n][0] = a;
        rows[n][1] = b;
        rows[n][2] = c;
        n++;
        printf("SQUARE(a+b)=%d MAX(a,b)*2=%d CLAMP(c,a,b)=%d\n", SQUARE(a + b), MAX(a, b) * 2,
               CLAMP(c, a, b));
    }
    printf("lines %zu\n", n);
    return 0;
}
```

```tests
in:
2 3 10
out:
SQUARE(a+b)=25 MAX(a,b)*2=6 CLAMP(c,a,b)=3
lines 1
---
in:
1 5 3
0 0 -1
out:
SQUARE(a+b)=36 MAX(a,b)*2=10 CLAMP(c,a,b)=3
SQUARE(a+b)=0 MAX(a,b)*2=0 CLAMP(c,a,b)=0
lines 2
---
in:
-4 4 -9
out:
SQUARE(a+b)=0 MAX(a,b)*2=8 CLAMP(c,a,b)=-4
lines 1
```

<!-- explain -->
**Teori.** Macro menempelkan teks, jadi tanpa kurung `SQUARE(a + b)` menjadi `a + b * a + b` dan `MAX(a, b) * 2` hanya mengalikan cabang terakhir dari ternary. Membungkus setiap parameter dan seluruh badan dengan kurung memperbaiki keduanya. `ARRAY_LEN` hanya bekerja pada array sungguhan dalam cakupan, bukan pada pointer.

**Praktik.** Macro mengevaluasi argumennya lebih dari sekali, jadi jangan pernah mengirim sesuatu seperti `i++` kepadanya; fungsi `static inline` menghindari hal itu.
<!-- /task -->
