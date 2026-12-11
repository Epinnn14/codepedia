---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `17 % 5`?
   - [ ] 3
   - [x] 2
   - [ ] 3.4
   > % memberi sisa bagi.
2. Ekspresi mana yang menguji apakah bit 2 menyala di `flags`?
   - [x] `flags & (1 << 2)`
   - [ ] `flags | 2`
   - [ ] `flags == 2`
   > & hanya mempertahankan bit yang menyala di keduanya.
3. Apakah overflow integer bertanda terdefinisi di C?
   - [ ] Ya, berputar
   - [x] Tidak, itu undefined behaviour
   - [ ] Ia jenuh di batas
   > Aritmetika unsigned berputar; yang bertanda tidak.
<!-- /quiz -->

<!-- task -->
## Pecah waktu

Baca jumlah detik (0 atau lebih, muat di int). Cetak sebagai `H:MM:SS`, jam tanpa nol di depan, sedangkan menit dan detik dua digit.

```c starter
#include <stdio.h>

int main(void) {
    int total;
    if (scanf("%d", &total) != 1) {
        return 1;
    }
    // tulis kodemu di sini
    printf("%d\n", total);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    int total;
    if (scanf("%d", &total) != 1) {
        return 1;
    }
    int h = total / 3600;
    int m = total % 3600 / 60;
    int s = total % 60;
    printf("%d:%02d:%02d\n", h, m, s);
    return 0;
}
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Teori.** `/` pada integer memberi hasil bagi bulat dan `%` sisanya. `total % 3600 / 60` mengambil detik yang tersisa setelah jam penuh lalu mengubahnya menjadi menit; kedua operator punya prioritas sama dan dijalankan dari kiri ke kanan.

**Praktik.** `%02d` mengisi nol sampai lebar 2.
<!-- /task -->

<!-- task -->
## Penjumlahan aman

Setiap baris berisi dua angka `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` ketika jumlahnya muat di `unsigned char` (0 sampai 255), selain itu `a+b=overflow`.

```c starter
#include <stdio.h>

int main(void) {
    unsigned a, b;
    while (scanf("%u %u", &a, &b) == 2) {
        // tulis kodemu di sini
        printf("%u %u\n", a, b);
    }
    return 0;
}
```

```c solution
#include <limits.h>
#include <stdio.h>

int main(void) {
    unsigned a, b;
    while (scanf("%u %u", &a, &b) == 2) {
        if (a > UCHAR_MAX - b) {
            printf("%u+%u=overflow\n", a, b);
        } else {
            unsigned char sum = (unsigned char)(a + b);
            printf("%u+%u=%u %s\n", a, b, sum, sum % 2 == 0 ? "even" : "odd");
        }
    }
    return 0;
}
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Teori.** Menyimpan 260 di `unsigned char` akan diam-diam berputar menjadi 4. Memeriksa `a > UCHAR_MAX - b` menyusun ulang `a + b > 255` sehingga pemeriksaannya sendiri tidak bisa overflow, hal yang penting untuk tipe yang lebih besar. Ternary memilih katanya.

**Praktik.** `while (scanf(...) == 2)` membaca pasangan sampai input habis.
<!-- /task -->
