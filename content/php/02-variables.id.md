---
title: Variabel dan tipe
level: beginner
minutes: 20
summary: Variabel dengan $, tipe skalar int, float, string, dan bool, null, var_dump dan get_debug_type, konstanta, type juggling, dan strict_types.
---

## Variabel

Variabel dibuat dengan memberinya nilai: `$count = 3;`. Nama diawali `$` dan membedakan huruf besar/kecil (`$name` dan `$Name` berbeda). PHP **bertipe dinamis**: nilainya punya tipe, variabelnya tidak, jadi variabel yang sama bisa menyimpan bilangan sekarang dan string nanti. `var_dump` menampilkan nilai beserta tipenya, cara tercepat untuk melihat apa yang sebenarnya kamu pegang.

```php run
<?php
$count = 3;
$price = 12500.50;
$name = "Sari";
$active = true;
$nothing = null;
var_dump($count, $price, $name, $active, $nothing);
echo get_debug_type($count), " ", get_debug_type($price), "\n";

$count = "three"; // allowed: the variable now holds a string
echo get_debug_type($count), "\n";
$big = PHP_INT_MAX;
var_dump($big, $big + 1); // past the largest int, PHP switches to float
```
```output
int(3)
float(12500.5)
string(4) "Sari"
bool(true)
NULL
int float
string
int(9223372036854775807)
float(9.223372036854776E+18)
```

PHP punya empat tipe skalar: `int` (64-bit di sistem modern), `float` (bilangan presisi ganda), `string`, dan `bool`, ditambah `null` untuk "tidak ada nilai". Array dan objek dibahas di pelajaran berikutnya. Ketika `int` akan meluap, PHP diam-diam mengubahnya menjadi `float`, yang kehilangan presisi untuk bilangan yang sangat besar.

## Konstanta

`const NAMA = nilai;` mendeklarasikan konstanta di tingkat atas atau di dalam class; `define('NAMA', nilai)` melakukan hal yang sama saat berjalan. Konstanta tidak memakai `$` dan tidak bisa diberi nilai baru. PHP juga menyediakan banyak konstanta, seperti `PHP_INT_MAX`, `PHP_EOL`, dan `M_PI`.

```php run
<?php
const TAX_RATE = 0.11;
const SHOP = "Warung Sari";
define('MAX_ITEMS', 50);

$subtotal = 40000;
$tax = $subtotal * TAX_RATE;
echo SHOP, ": tax ", $tax, ", limit ", MAX_ITEMS, PHP_EOL;
echo "pi is about ", round(M_PI, 4), PHP_EOL;
```
```output
Warung Sari: tax 4400, limit 50
pi is about 3.1416
```

## Type juggling dan strict types

PHP mengubah nilai secara otomatis ketika sebuah operasi butuh tipe lain: `"5" + 3` hasilnya `8`, `"5" . 3` hasilnya `"53"`, dan di dalam kondisi `0`, `""`, `"0"`, `[]`, serta `null` dianggap `false`. Cast eksplisit seperti `(int)` dan `(string)` membuat konversinya terlihat. Fungsi bisa mendeklarasikan tipe parameter dan tipe kembalian; secara bawaan PHP mengubah argumen agar cocok, tetapi `declare(strict_types=1);` sebagai pernyataan pertama file membuat tipe yang salah menjadi error.

```php run
<?php
var_dump("5" + 3, "5" . 3, (int) "42abc", (int) 7.9, (string) 3.0, (bool) "0", (bool) "false");
$qty = "3";
if ($qty) {
    echo "a non-empty string is truthy\n";
}
echo intdiv(7, 2), " ", 7 / 2, "\n";
```
```output
int(8)
string(2) "53"
int(42)
int(7)
string(1) "3"
bool(false)
bool(true)
a non-empty string is truthy
3 3.5
```

```php run
<?php
declare(strict_types=1);

function total(int $price, int $qty): int
{
    return $price * $qty;
}

echo total(12500, 3), "\n";
echo total(12500, "3"), "\n"; // a string is refused under strict_types
```
```output
37500
Fatal error:  Uncaught TypeError: total(): Argument #2 ($qty) must be of type int, string given, called in index.php on line 10 and defined in index.php:4
Stack trace:
#0 index.php(10): total(12500, '3')
#1 {main}
  thrown in index.php on line 4
```

Tanpa `strict_types`, panggilan kedua akan diam-diam mengubah `"3"` menjadi `3`. Dengan itu, kesalahan muncul di panggilan yang membuatnya. Kebanyakan proyek PHP modern menaruh `declare(strict_types=1);` di awal setiap file.

<!-- quiz -->
1. Apa yang ditampilkan `var_dump("5" + 3);`?
   - [x] int(8)
   - [ ] string(2) "53"
   - [ ] Error
   > `+` mengubah string numerik menjadi bilangan; `.` akan menggabungkan.
2. Nilai mana yang dianggap benar (truthy)?
   - [x] `"false"`
   - [ ] `"0"`
   - [ ] `0.0`
   > Hanya "" dan "0" string yang dianggap salah.
3. Bagaimana mendeklarasikan konstanta?
   - [x] `const TAX = 0.11;`
   - [ ] `$TAX = 0.11;`
   - [ ] `final $TAX = 0.11;`
   > define() juga bisa.
4. Apa yang diubah `declare(strict_types=1);`?
   - [x] Tipe argumen yang salah melempar TypeError alih-alih diubah
   - [ ] Semua variabel butuh tipe
   - [ ] Tidak ada saat berjalan
   > Ia berlaku untuk panggilan yang dibuat dari file itu.
<!-- /quiz -->
