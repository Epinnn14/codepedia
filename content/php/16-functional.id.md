---
title: Pemrograman fungsional
level: advanced
minutes: 25
summary: Closure dan arrow function, callable dan sintaks first-class callable, array_map, array_filter, dan array_reduce, menyusun fungsi, generator untuk pipeline malas, dan fungsi murni.
---

## Fungsi sebagai nilai

Di PHP sebuah fungsi bisa disimpan dalam variabel, dikirim sebagai argumen, dan dikembalikan. **Arrow function** `fn($x) => $x * 2` adalah closure satu ekspresi yang menangkap variabel luar secara otomatis; `function ($x) use ($rate) { … }` adalah bentuk panjangnya. `strlen(...)` (sintaks first-class callable) mengubah fungsi atau method yang sudah ada menjadi `Closure`. Parameter bertipe `callable` menerima semua bentuk itu.

```php run
<?php
$square = fn(int $x): int => $x * $x;
$rate = 0.11;
$withTax = fn(int $price): float => $price * (1 + $rate);
$upper = strtoupper(...);

function applyTwice(callable $f, mixed $x): mixed
{
    return $f($f($x));
}

function multiplier(int $factor): Closure
{
    return fn(int $x) => $x * $factor;
}

$triple = multiplier(3);
echo $square(5), " ", $withTax(10000), " ", $upper("halo"), "\n";
echo applyTwice($square, 3), " ", applyTwice($triple, 2), " ", applyTwice(fn($s) => "[$s]", "x"), "\n";
```
```output
25 11100 HALO
81 18 [[x]]
```

`multiplier(3)` mengembalikan closure yang mengingat `$factor = 3`: setiap panggilan `multiplier` membuat fungsi baru yang mandiri.

## map, filter, reduce

`array_map($fn, $array)` mengubah setiap elemen, `array_filter($array, $fn)` menyimpan elemen yang membuat `$fn` mengembalikan true (beserta key-nya), dan `array_reduce($array, $fn, $awal)` melipat semuanya menjadi satu nilai. Bersama-sama mereka menggambarkan *apa* yang terjadi pada data. `foreach` biasa tetap boleh ketika itu lebih jelas.

<!-- diagram: pipeline -->

```php run
<?php
$orders = [
    ["customer" => "ana", "amount" => 50000, "status" => "paid"],
    ["customer" => "budi", "amount" => 20000, "status" => "cancelled"],
    ["customer" => "ana", "amount" => 75000, "status" => "paid"],
    ["customer" => "cici", "amount" => 30000, "status" => "paid"],
];

$paid = array_filter($orders, fn($o) => $o["status"] === "paid");
$amounts = array_map(fn($o) => $o["amount"], $paid);
$total = array_reduce($amounts, fn($sum, $a) => $sum + $a, 0);
$customers = array_values(array_unique(array_column($paid, "customer")));
$biggest = array_reduce($paid, fn($best, $o) => $best === null || $o["amount"] > $best["amount"] ? $o : $best);

echo "paid total $total\n";
echo "customers ", implode(",", $customers), "\n";
echo "largest {$biggest['customer']} {$biggest['amount']}\n";
```
```output
paid total 155000
customers ana,cici
largest ana 75000
```

`array_column` mengambil satu field dari setiap baris, jalan pintas yang umum untuk `array_map` atas record.

## Generator: pipeline malas

Fungsi yang berisi `yield` adalah **generator**: memanggilnya mengembalikan objek yang menghasilkan nilai satu per satu, hanya ketika diminta. Pipeline berisi generator memproses file yang sangat besar atau deret tanpa akhir tanpa menyimpan semuanya di memori, karena setiap nilai melewati semua langkah sebelum nilai berikutnya dibaca.

```php run
<?php
function naturals(): Generator
{
    $n = 1;
    while (true) {
        yield $n++;
    }
}

function mapG(callable $f, iterable $xs): Generator
{
    foreach ($xs as $x) {
        yield $f($x);
    }
}

function filterG(callable $keep, iterable $xs): Generator
{
    foreach ($xs as $x) {
        if ($keep($x)) {
            yield $x;
        }
    }
}

function take(int $n, iterable $xs): array
{
    $out = [];
    foreach ($xs as $x) {
        if (count($out) === $n) {
            break;
        }
        $out[] = $x;
    }
    return $out;
}

$evenSquares = filterG(fn($n) => $n % 2 === 0, mapG(fn($n) => $n * $n, naturals()));
echo implode(" ", take(5, $evenSquares)), "\n";
```
```output
4 16 36 64 100
```

`naturals()` tidak pernah berakhir, tetapi programnya selesai: `take` berhenti meminta setelah lima nilai, jadi hanya sepuluh bilangan pertama yang pernah dihasilkan.

<!-- quiz -->
1. Apa yang ditangkap `fn($x) => $x + $y`?
   - [x] $y berdasarkan nilai, secara otomatis
   - [ ] Tidak ada
   - [ ] $y berdasarkan referensi
   > Closure panjang butuh use ($y).
2. Apa yang dikembalikan `array_reduce([1, 2, 3], fn($c, $x) => $c + $x, 0)`?
   - [x] 6
   - [ ] [1, 3, 6]
   - [ ] 0
   > Callback menerima nilai bawaan (carry) dan itemnya.
3. Apa yang dibuat `strlen(...)`?
   - [x] Closure untuk strlen
   - [ ] Panggilan tanpa argumen
   - [ ] Error sintaks
   > Ini sintaks first-class callable.
4. Kapan generator menghitung nilainya?
   - [x] Satu per satu, ketika pemakainya meminta yang berikutnya
   - [ ] Semuanya sekaligus saat dipanggil
   - [ ] Tidak pernah
   > Itulah sebabnya generator tanpa akhir bisa bekerja.
<!-- /quiz -->
