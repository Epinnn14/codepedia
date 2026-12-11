---
title: Ujian: Variabel, nilai, dan tipe
---

<!-- quiz -->
1. Berapa `1 / 3` di C?
   - [ ] 0.333…
   - [x] 0
   - [ ] 1
   > Kedua operan int.
2. Tipe mana yang sebaiknya menampung 8 miliar?
   - [ ] `int`
   - [x] `int64_t` atau `long long`
   - [ ] `char`
   > int berhenti di sekitar 2,1 miliar.
3. Apa hasil `(int)9.99`?
   - [ ] 10
   - [x] 9
   - [ ] Error kompilasi
   > Cast ke int membuang pecahan.
<!-- /quiz -->

<!-- task -->
## Total belanja

Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah) dan `total <s + t>`. Subtotal bisa melebihi 4 miliar.

```c starter
#include <stdio.h>

int main(void) {
    long long price, qty;
    if (scanf("%lld %lld", &price, &qty) != 2) {
        return 1;
    }
    // tulis kodemu di sini
    printf("%lld %lld\n", price, qty);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    long long price, qty;
    if (scanf("%lld %lld", &price, &qty) != 2) {
        return 1;
    }
    long long subtotal = price * qty;
    long long tax = subtotal * 11 / 100;
    printf("subtotal %lld\n", subtotal);
    printf("tax %lld\n", tax);
    printf("total %lld\n", subtotal + tax);
    return 0;
}
```

```tests
in:
12500
3
out:
subtotal 37500
tax 4125
total 41625
---
in:
999
1
out:
subtotal 999
tax 109
total 1108
---
in:
3000000000
4
out:
subtotal 12000000000
tax 1320000000
total 13320000000
```

<!-- explain -->
**Teori.** Di sini `int` dan `long` berukuran 32 bit (paling besar 2 147 483 647), jadi 12 miliar butuh `long long`, dibaca dengan `%lld`. Pembagian bilangan bulat memotong, jadi mengalikan dengan 11 sebelum membagi 100 membulatkan pajak ke bawah tanpa kehilangan ketelitian.

**Praktik.** `scanf` melewati baris baru di antara kedua angka, dan memeriksa bahwa hasilnya 2 menjaga dari input yang salah.
<!-- /task -->

<!-- task -->
## Tukar dan jelaskan

Baca dua bilangan bulat `a` dan `b` (bisa negatif). Tukar keduanya memakai variabel sementara lalu cetak `a=<a> b=<b>`, kemudian di baris kedua cetak `sum=<a+b> average=<rata-rata>` dengan rata-rata satu angka desimal.

```c starter
#include <stdio.h>

int main(void) {
    int a, b;
    if (scanf("%d %d", &a, &b) != 2) {
        return 1;
    }
    // tulis kodemu di sini
    printf("a=%d b=%d\n", a, b);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    int a, b;
    if (scanf("%d %d", &a, &b) != 2) {
        return 1;
    }
    int tmp = a;
    a = b;
    b = tmp;
    printf("a=%d b=%d\n", a, b);
    printf("sum=%d average=%.1f\n", a + b, (a + b) / 2.0);
    return 0;
}
```

```tests
in:
3
8
out:
a=8 b=3
sum=11 average=5.5
---
in:
-4
10
out:
a=10 b=-4
sum=6 average=3.0
---
in:
7
-7
out:
a=-7 b=7
sum=0 average=0.0
```

<!-- explain -->
**Teori.** Memberikan `a = b` lebih dulu akan menghilangkan nilai `a` yang lama, jadi variabel sementara menyimpannya. Membagi dengan `2.0` (double) membuat seluruh pembagian menjadi double; `(a + b) / 2` akan memotong 5,5 menjadi 5.

**Praktik.** `%.1f` mencetak tepat satu angka desimal.
<!-- /task -->
