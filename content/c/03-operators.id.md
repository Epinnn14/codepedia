---
title: Operator dan ekspresi
level: beginner
minutes: 20
summary: Aritmetika dan pembagian bilangan bulat, %, ++ dan assignment gabungan, operator perbandingan dan logika dengan short-circuit, operator bitwise, dan overflow.
---

## Aritmetika

`+ - * /` bekerja seperti yang diharapkan, dengan satu jebakan: membagi dua bilangan bulat memotong ke arah nol. `%` memberi sisa bagi dan mengikuti tanda operan kirinya. `x += 5` adalah singkatan `x = x + 5`, dan `x++` menambah satu. Pakai `++` sebagai pernyataan di barisnya sendiri; menggabungkannya dengan pembacaan lain atas variabel yang sama dalam satu ekspresi adalah undefined behaviour.

```c run
#include <math.h>
#include <stdio.h>

int main(void) {
    printf("%d %d %d %d %d\n", 17 + 5, 17 - 5, 17 * 5, 17 / 5, 17 % 5);
    printf("%d %d %d\n", -7 / 2, -7 % 2, 7 % -2);
    printf("%.2f %.1f %.0f\n", 17 / 5.0, pow(2, 10), sqrt(81));
    int stock = 10;
    stock -= 3;
    stock *= 2;
    stock++;
    printf("%d\n", stock);
    int seconds = 3725;
    printf("%d:%02d:%02d\n", seconds / 3600, seconds % 3600 / 60, seconds % 60);
    return 0;
}
```
```output
22 12 85 3 2
-3 -1 1
3.40 1024.0 9
15
1:02:05
```

`pow` dan `sqrt` berasal dari `<math.h>` dan bekerja pada `double`. `%02d` mengisi angka dengan nol sampai dua digit, berguna untuk jam.

## Perbandingan dan logika

Perbandingan (`== != < > <= >=`) menghasilkan `1` untuk benar dan `0` untuk salah. `&&`, `||`, dan `!` menggabungkannya dan melakukan **short-circuit**: pada `a && b`, `b` tidak dievaluasi ketika `a` salah, sehingga penjaga seperti `n != 0 && total / n > 10` aman. Dalam kondisi, nol berarti salah dan nilai lain berarti benar.

```c run
#include <stdio.h>

int main(void) {
    int age = 20, n = 0, total = 50;
    printf("%d %d %d\n", age >= 18, age == 21, age != 21);
    printf("%d %d %d\n", age > 18 && age < 30, age < 13 || age > 60, !(age > 18));
    if (n != 0 && total / n > 10) { // safe: the division never runs when n is 0
        printf("high average\n");
    } else {
        printf("no average\n");
    }
    int x = 5;
    if (x = 0) { // a classic bug: assignment, not comparison
        printf("never\n");
    }
    printf("x is now %d\n", x);
    return 0;
}
```
```output
1 0 1
1 0 0
no average
x is now 0
```

`if (x = 0)` memberi nilai 0 lalu mengujinya, sehingga cabangnya tidak pernah berjalan dan `x` berubah. Mengompilasi dengan `-Wall` menandai baris ini dengan warning, satu alasan lagi untuk membaca warning.

## Operator bitwise dan overflow

`& | ^ ~ << >>` bekerja pada bit-bit individual sebuah integer; dipakai untuk flag, mask, dan perkalian cepat dengan pangkat dua. Integer unsigned **berputar** saat overflow (255 + 1 menjadi 0 di `unsigned char` 8-bit). Overflow integer bertanda adalah undefined behaviour, jadi periksa sebelum menghitung ketika nilainya bisa membesar.

```c run
#include <limits.h>
#include <stdio.h>

enum { READ = 1, WRITE = 2, EXEC = 4 };

int main(void) {
    int perms = READ | WRITE;
    printf("%d %d %d\n", perms, (perms & WRITE) != 0, (perms & EXEC) != 0);
    perms &= ~WRITE; // clear one flag
    printf("%d %d %d\n", perms, 1 << 10, 0x2A ^ 0xFF);

    unsigned char level = 255;
    level++;
    printf("wrapped to %d\n", level);

    int big = INT_MAX - 5, step = 10;
    if (big > INT_MAX - step) {
        printf("adding %d would overflow\n", step);
    } else {
        printf("%d\n", big + step);
    }
    return 0;
}
```
```output
3 1 0
1 1024 213
wrapped to 0
adding 10 would overflow
```

Pemeriksaan `big > INT_MAX - step` menyusun ulang `big + step > INT_MAX` sehingga ujiannya sendiri tidak bisa overflow.

<!-- quiz -->
1. Berapa `-7 / 2` di C?
   - [ ] -4
   - [x] -3
   - [ ] -3.5
   > Pembagian bilangan bulat memotong ke arah nol.
2. Mengapa `n != 0 && total / n > 10` aman ketika n bernilai 0?
   - [x] && melakukan short-circuit, jadi pembagiannya dilewati
   - [ ] Pembagian dengan nol menghasilkan 0
   - [ ] Tidak aman
   > Sisi kanan hanya berjalan jika sisi kiri benar.
3. Apa yang dilakukan `if (x = 0)`?
   - [ ] Membandingkan x dengan 0
   - [x] Memberi x nilai 0, dan kondisinya salah
   - [ ] Error sintaks
   > Pakai == untuk membandingkan.
4. Apa yang terjadi ketika `unsigned char` berisi 255 ditambah satu?
   - [ ] Menjadi 256
   - [x] Berputar menjadi 0
   - [ ] Undefined behaviour
   > Aritmetika unsigned berputar; overflow bertanda tidak terdefinisi.
<!-- /quiz -->
