---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `-7 % 3` di PHP?
   - [x] -1
   - [ ] 2
   - [ ] 1
   > % mengikuti tanda operand kiri.
2. Berapa `"10" == "1e1"`?
   - [x] true
   - [ ] false
   - [ ] Error
   > Keduanya string numerik, jadi dibandingkan sebagai bilangan. === bilang false.
3. Apa yang dilakukan `$x ??= 5;`?
   - [x] Mengisi $x dengan 5 hanya jika ia null atau belum diatur
   - [ ] Selalu mengisi $x dengan 5
   - [ ] Membandingkan $x dengan 5
   > Itu singkatan $x = $x ?? 5.
<!-- /quiz -->

<!-- task -->
## Memecah waktu

Baca jumlah detik (0 atau lebih). Cetak sebagai `H:MM:SS` dengan jam tanpa nol di depan, sedangkan menit dan detik dua digit.

```php starter
<?php
$total = (int) readline();
// tulis kodemu di sini
```

```php solution
<?php
$total = (int) readline();
$hours = intdiv($total, 3600);
$minutes = intdiv($total % 3600, 60);
$seconds = $total % 60;
printf("%d:%02d:%02d\n", $hours, $minutes, $seconds);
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
**Teori.** `/` akan memberi `float` (`1.0347…` jam), jadi satuan bulat didapat dari `intdiv`, dan `%` memberi sisanya. `$total % 3600` adalah bagian setelah jam penuh, dan membaginya dengan 60 memberi menit.

**Praktik.** `%02d` melengkapi bilangan bulat menjadi dua digit dengan nol di depan.
<!-- /task -->

<!-- task -->
## Penjumlahan aman

Setiap baris berisi dua bilangan `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` jika jumlahnya muat di satu byte (paling banyak 255), selain itu `a+b=overflow`.

```php starter
<?php
const BYTE_MAX = 255;

while (($line = fgets(STDIN)) !== false) {
    [$a, $b] = array_map('intval', explode(" ", trim($line)));
    // tulis kodemu di sini
}
```

```php solution
<?php
const BYTE_MAX = 255;

while (($line = fgets(STDIN)) !== false) {
    [$a, $b] = array_map('intval', explode(" ", trim($line)));
    $sum = $a + $b;
    if ($sum > BYTE_MAX) {
        echo "$a+$b=overflow\n";
    } else {
        $parity = $sum % 2 === 0 ? "even" : "odd";
        echo "$a+$b=$sum $parity\n";
    }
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
**Teori.** PHP tidak punya tipe bilangan bulat 8-bit, jadi batasnya diperiksa secara eksplisit terhadap konstanta bernama. `$sum % 2 === 0` memakai `===`, yang membandingkan hasil `int` dengan `int` 0 tanpa konversi apa pun.

**Praktik.** `array_map('intval', …)` mengubah setiap kata, dan `[$a, $b] = …` membongkar kedua bilangan dalam satu baris.
<!-- /task -->
