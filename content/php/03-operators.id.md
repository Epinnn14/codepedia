---
title: Operator dan ekspresi
level: beginner
minutes: 20
summary: Aritmetika dengan /, intdiv, %, dan **, == dibanding ===, operator spaceship, operator logika, null coalescing ??, ternary, dan singkatan assignment.
---

## Aritmetika

`+ - *` bekerja seperti biasa. `/` selalu memberi hasil yang tepat, yang berupa `float` ketika pembagiannya tidak bulat; `intdiv` memberi hasil bagi bulat dan `%` sisanya, yang mengikuti tanda sisi kiri. `**` adalah pangkat. `fdiv` membagi float dan mengembalikan `INF` alih-alih gagal pada nol.

```php run
<?php
echo 7 + 2, " ", 7 - 2, " ", 7 * 2, "\n";
echo 6 / 3, " ", 7 / 2, " ", intdiv(7, 2), " ", 7 % 2, " ", -7 % 2, "\n";
echo 2 ** 10, " ", 2 ** -1, " ", fdiv(1, 0), "\n";
var_dump(6 / 3, 0.1 + 0.2 == 0.3, abs(0.1 + 0.2 - 0.3) < 1e-9);
$seconds = 3725;
printf("%d:%02d:%02d\n", intdiv($seconds, 3600), intdiv($seconds % 3600, 60), $seconds % 60);
```
```output
9 5 14
2 3.5 3 1 -1
1024 0.5 INF
int(2)
bool(false)
bool(true)
1:02:05
```

`6 / 3` adalah `int` `2`, tetapi `7 / 2` adalah `float` `3.5`. Float tidak bisa menyimpan sebagian besar pecahan desimal secara tepat, jadi bandingkan dengan toleransi, dan simpan uang dalam rupiah bulat (`int`) jika bisa.

## Perbandingan: == dan ===

`==` membandingkan **setelah mengubah** tipe; `===` bernilai true hanya jika tipe **dan** nilainya sama. PHP 8 membuat `==` lebih aman (bilangan dan string non-numerik dibandingkan sebagai string), tetapi `===` tetap menjadi pilihan utama. `<=>`, operator spaceship, mengembalikan -1, 0, atau 1 dan itulah yang dibutuhkan callback pengurutan.

```php run
<?php
var_dump(5 == "5", 5 === "5", 0 == "", null == false, "abc" == 0, "1e3" == "1000");
echo 1 <=> 2, " ", 2 <=> 2, " ", "b" <=> "a", "\n";
$age = 20;
$member = false;
var_dump($age >= 18 && !$member, $age < 13 || $member);
```
```output
bool(true)
bool(false)
bool(false)
bool(true)
bool(false)
bool(true)
-1 0 1
bool(true)
bool(false)
```

`"1e3" == "1000"` bernilai `true` karena kedua string tampak numerik dan dibandingkan sebagai bilangan; `===` akan bilang `false`. Pakai `&&`, `||`, dan `!` untuk logika. PHP juga punya `and` dan `or`, tetapi keduanya mengikat lebih longgar daripada `=`, jadi `$ok = true and false;` membuat `$ok` bernilai `true`. Tetaplah memakai simbolnya.

## Null coalescing, ternary, dan singkatan

`$a ?? $b` memberi `$a` kecuali nilainya `null` atau belum diatur, tanpa warning. `$kondisi ? $x : $y` memilih sebuah nilai, dan `$a ?: $b` memberi `$a` jika nilainya truthy. `+=`, `-=`, `*=`, `.=` (menambah teks), dan `??=` (memberi nilai hanya jika null) memperbarui variabel di tempat.

```php run
<?php
$settings = ['theme' => 'dark'];
$theme = $settings['theme'] ?? 'light';
$lang = $settings['lang'] ?? 'id';
echo "$theme $lang\n";

$stock = 0;
echo $stock > 0 ? "in stock" : "sold out", "\n";
$nickname = "";
echo $nickname ?: "guest", "\n";

$total = 10000;
$total += 2500;
$total *= 2;
$log = "start";
$log .= ", paid";
$settings['lang'] ??= 'en';
echo "$total $log {$settings['lang']}\n";
$i = 5;
echo $i++, " ", $i, " ", ++$i, "\n";
```
```output
dark id
sold out
guest
25000 start, paid en
5 6 7
```

<!-- quiz -->
1. Berapa `7 / 2` di PHP?
   - [x] 3.5
   - [ ] 3
   - [ ] 4
   > intdiv(7, 2) memberi 3.
2. Berapa `5 === "5"`?
   - [x] false
   - [ ] true
   - [ ] Error
   > === juga membandingkan tipe; == akan bilang true.
3. Apa hasil `$x ?? "none"` ketika `$x` belum pernah diatur?
   - [x] "none", tanpa warning
   - [ ] null
   - [ ] Warning dan ""
   > ?? memeriksa null atau belum diatur.
4. Apa yang dikembalikan `1 <=> 2`?
   - [x] -1
   - [ ] 1
   - [ ] false
   > Ia mengembalikan -1, 0, atau 1.
<!-- /quiz -->
