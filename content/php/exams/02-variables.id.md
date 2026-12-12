---
title: Ujian: Variabel dan tipe
---

<!-- quiz -->
1. Apa yang ditampilkan `var_dump(7 / 2);`?
   - [x] float(3.5)
   - [ ] int(3)
   - [ ] int(4)
   > intdiv(7, 2) memberi int(3).
2. Apa yang terjadi ketika int melewati PHP_INT_MAX?
   - [x] Ia menjadi float
   - [ ] Ia berputar menjadi negatif
   - [ ] PHP melempar error
   > Float-nya kehilangan presisi.
3. Dengan `declare(strict_types=1)`, apa yang terjadi ketika mengirim `"3"` ke parameter `int`?
   - [x] Melempar TypeError
   - [ ] Mengubahnya menjadi 3
   - [ ] Mengirim 0
   > Tanpa strict_types ia akan diubah.
<!-- /quiz -->

<!-- task -->
## Total belanja

Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah), dan `total <s + t>`. Subtotal bisa melebihi 4 miliar. Jaga setiap nilai tetap `int`.

```php starter
<?php
$price = (int) readline();
$qty = (int) readline();
// tulis kodemu di sini
```

```php solution
<?php
$price = (int) readline();
$qty = (int) readline();
$subtotal = $price * $qty;
$tax = intdiv($subtotal * 11, 100);
echo "subtotal $subtotal\n";
echo "tax $tax\n";
echo "total ", $subtotal + $tax, "\n";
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
**Teori.** `int` di PHP berukuran 64-bit, jadi 12 miliar muat. `$subtotal * 0.11` akan menjadi `float` dan bisa tercetak sebagai `1320000000.0001` atau dalam bentuk eksponen; `intdiv($subtotal * 11, 100)` tetap `int` dan membuang pecahannya, yang berarti membulatkan ke bawah untuk bilangan positif.

**Praktik.** `(int) readline()` mengubah input sekali saja, di tepi program.
<!-- /task -->

<!-- task -->
## Tukar dan jelaskan

Baca dua bilangan bulat `a` dan `b` (boleh negatif). Tukar keduanya dengan destructuring array lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata>` dengan rata-rata satu angka di belakang koma.

```php starter
<?php
$a = (int) readline();
$b = (int) readline();
// tulis kodemu di sini
echo "a=$a b=$b\n";
```

```php solution
<?php
$a = (int) readline();
$b = (int) readline();
[$a, $b] = [$b, $a];
echo "a=$a b=$b\n";
printf("sum=%d average=%.1f\n", $a + $b, ($a + $b) / 2);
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
**Teori.** `[$a, $b] = [$b, $a];` membangun array dari nilai lama lalu membongkarnya, jadi tidak butuh variabel sementara. `/` mengembalikan `float` ketika pembagiannya tidak bulat, jadi `(a + b) / 2` mempertahankan `.5`.

**Praktik.** `%.1f` di `printf` mencetak tepat satu angka di belakang titik, jadi `3` menjadi `3.0`.
<!-- /task -->
