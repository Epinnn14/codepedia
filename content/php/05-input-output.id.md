---
title: Input dan output
level: beginner
minutes: 20
summary: Membaca baris dengan fgets(STDIN) dan readline, memecah dan mengubah input dengan aman, filter_var dan is_numeric, perataan printf, STDERR, dan menyusun output dengan implode.
---

## Membaca input

Skrip PHP baris perintah membaca standard input lewat stream `STDIN`. `fgets(STDIN)` mengembalikan baris berikutnya **beserta** karakter baris barunya, atau `false` di akhir input, jadi `while (($line = fgets(STDIN)) !== false)` membaca setiap baris; `rtrim($line, "\n")` atau `trim` membuang baris barunya. `readline()` mengembalikan satu baris tanpa baris baru. Di permintaan web, input datang dari `$_GET`, `$_POST`, dan body permintaan, tetapi gagasan parsing-nya sama.

```php run stdin="Sari 24\n1.5 2.25\n3 x\n"
<?php
$first = readline();
[$name, $age] = explode(" ", $first);
echo "$name will be ", (int) $age + 1, " next year\n";

while (($line = fgets(STDIN)) !== false) {
    $numbers = array_map('floatval', explode(" ", trim($line)));
    echo "sum ", array_sum($numbers), "\n";
}
```
```output
Sari will be 25 next year
sum 3.75
sum 3
```

`[$name, $age] = …` membongkar array ke beberapa variabel. Baris terakhir menunjukkan bahayanya mengubah tanpa memeriksa: `floatval("x")` bernilai `0`, jadi `3 x` dijumlahkan menjadi `3` tanpa peringatan apa pun.

## Memvalidasi bilangan

`is_numeric` memberi tahu apakah sebuah string tampak seperti bilangan (ia menerima `" 5"`, `"1e3"`, dan `"-2.5"`). `filter_var($s, FILTER_VALIDATE_INT)` lebih ketat: ia mengembalikan bilangan bulatnya atau `false`. Untuk kendali penuh, `ctype_digit` memeriksa bahwa setiap karakter adalah angka. Periksa dulu, baru ubah, dan laporkan baris yang buruk alih-alih menebak.

```php run stdin="21\n12abc\n\n-4\n"
<?php
$n = 0;
$sum = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
    $text = rtrim($line, "\n");
    if ($text === "") {
        echo "$n: empty\n";
        continue;
    }
    $value = filter_var($text, FILTER_VALIDATE_INT);
    if ($value === false) {
        echo "$n: bad \"$text\"\n";
        continue;
    }
    $sum += $value;
    echo "$n: ok $value\n";
}
echo "sum $sum\n";
var_dump(is_numeric(" 5"), is_numeric("1e3"), ctype_digit("12"), ctype_digit("-1"));
```
```output
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
bool(true)
bool(true)
bool(true)
bool(false)
```

## Menulis output

`echo` dan `print` menulis ke standard output. `printf` memformat sambil mencetak: bilangan setelah `%` adalah lebarnya, `-` meratakan ke kiri, dan `.2f` menetapkan dua desimal. Pesan diagnosis tempatnya di standard error, yang ditulis oleh `fwrite(STDERR, …)`; ketika output dialihkan ke file, pesan error tetap muncul di layar. Untuk output panjang, kumpulkan baris dalam array lalu `implode` sekali.

```php run
<?php
$items = [["tea", 2, 5000], ["cake", 1, 18000], ["rice", 10, 12500]];
$grand = 0;
$rows = [];
foreach ($items as [$name, $qty, $price]) {
    $total = $qty * $price;
    $grand += $total;
    $rows[] = sprintf("%-8s%3d %8d", $name, $qty, $total);
}
echo implode("\n", $rows), "\n";
echo str_repeat("-", 20), "\n";
printf("%-12s%8d\n", "TOTAL", $grand);
fwrite(STDERR, "report printed\n");
```
```output
tea       2    10000
cake      1    18000
rice     10   125000
--------------------
TOTAL         153000
report printed
```

<!-- quiz -->
1. Apa yang dikembalikan `fgets(STDIN)` di akhir input?
   - [x] false
   - [ ] String kosong
   - [ ] null
   > Baris kosong mengembalikan "\n".
2. Berapa `filter_var("12abc", FILTER_VALIDATE_INT)`?
   - [x] false
   - [ ] 12
   - [ ] 0
   > (int) "12abc" akan diam-diam memberi 12.
3. Pada `printf("%-8s", $x)`, apa yang dilakukan `-`?
   - [x] Meratakan ke kiri dalam 8 kolom
   - [ ] Mencetak tanda minus
   - [ ] Memangkas 8 karakter
   > Tanpanya, nilai diratakan ke kanan.
4. Ke mana pesan error untuk pengguna sebaiknya ditulis?
   - [x] STDERR
   - [ ] STDOUT
   - [ ] Komentar
   > Pesannya tetap terlihat ketika output dialihkan.
<!-- /quiz -->
