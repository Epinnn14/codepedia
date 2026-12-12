---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Apa yang disertakan `fgets(STDIN)` di akhir baris?
   - [x] Karakter baris baru
   - [ ] Tidak ada
   - [ ] Spasi
   > rtrim($line, "\n") atau trim membuangnya.
2. Berapa `(int) "12abc"`?
   - [x] 12, tanpa warning apa pun
   - [ ] 0
   - [ ] Error
   > Validasi sebelum mengubah.
3. Format mana yang mencetak bilangan rata kanan dalam 8 kolom?
   - [x] `%8d`
   - [ ] `%-8d`
   - [ ] `%08s`
   > Tanda minus meratakan ke kiri.
<!-- /quiz -->

<!-- task -->
## Tabel struk

Setiap baris input berisi `nama jumlah harga`. Cetak satu baris per barang: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3 kolom, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8 kolom. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 kolom diikuti total keseluruhan rata kanan dalam 8 kolom.

```php starter
<?php
$grand = 0;
while (($line = fgets(STDIN)) !== false) {
    [$name, $qty, $price] = explode(" ", trim($line));
    // tulis kodemu di sini
}
echo str_repeat("-", 20), "\n";
```

```php solution
<?php
$grand = 0;
while (($line = fgets(STDIN)) !== false) {
    [$name, $qty, $price] = explode(" ", trim($line));
    $total = (int) $qty * (int) $price;
    $grand += $total;
    printf("%-8s%3d %8d\n", $name, $qty, $total);
}
echo str_repeat("-", 20), "\n";
printf("%-12s%8d\n", "TOTAL", $grand);
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Teori.** Di format `printf`, bilangan setelah `%` adalah lebar minimum: `%8d` menambah spasi di kiri (rata kanan) dan `%-8s` menambah spasi di kanan (rata kiri). Nilai yang lebih panjang dicetak utuh, jadi lebar tidak pernah memotong data.

**Praktik.** Menyimpan total berjalan `$grand` sambil mencetak setiap baris menghindari pembacaan input kedua kalinya.
<!-- /task -->

<!-- task -->
## Pemeriksa baris

Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` jika bukan bilangan bulat yang bersih (hanya angka, boleh diawali `-`; tanpa spasi, tanpa `+`). Lalu cetak `sum <s>` dari bilangan yang valid.

```php starter
<?php
$n = 0;
$sum = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
    $text = rtrim($line, "\n");
    // tulis kodemu di sini
}
echo "sum $sum\n";
```

```php solution
<?php
$n = 0;
$sum = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
    $text = rtrim($line, "\n");
    if ($text === "") {
        echo "$n: empty\n";
    } elseif (preg_match('/^-?\d+$/', $text)) {
        $value = (int) $text;
        $sum += $value;
        echo "$n: ok $value\n";
    } else {
        echo "$n: bad \"$text\"\n";
    }
}
echo "sum $sum\n";
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: bad "+7"
sum 0
```

<!-- explain -->
**Teori.** `rtrim($line, "\n")` hanya membuang baris baru, jadi baris dengan spasi di depan atau belakang tetap memilikinya dan bisa ditolak. Pola `/^-?\d+$/` dibaca: awal, minus opsional, satu angka atau lebih, akhir; `is_numeric` akan menerima `" 5"` dan `filter_var` akan menerima `"+7"`, yang dilarang soal ini. Setelah pemeriksaan, `(int)` aman dipakai.

**Praktik.** Di dalam kutip ganda, `\"` menulis tanda kutip apa adanya.
<!-- /task -->
