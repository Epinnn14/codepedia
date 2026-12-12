---
title: Fungsi
level: beginner
minutes: 25
summary: Mendeklarasikan fungsi dengan tipe, argumen bawaan dan bernama, tipe nullable dan union, variadic, pengiriman berdasarkan nilai dan referensi, variabel static, dan rekursi.
---

## Mendeklarasikan fungsi

`function nama(Tipe $param): TipeKembalian { … }` mendeklarasikan fungsi; tipe bersifat opsional tetapi membuat kesalahan terlihat lebih awal. Parameter bisa punya nilai bawaan, dan sejak PHP 8 pemanggil bisa mengirim **argumen bernama** (`greet(name: "Sari")`), sambil melewati yang opsional. `?string` berarti "string atau null", `int|float` adalah tipe union, `void` berarti tidak ada nilai kembalian, dan `...$values` mengumpulkan berapa pun argumen ke dalam array.

```php run
<?php
declare(strict_types=1);

function greet(string $name, string $greeting = "Hello", ?string $title = null): string
{
    $who = $title === null ? $name : "$title $name";
    return "$greeting, $who!";
}

function average(int|float ...$values): float
{
    return count($values) === 0 ? 0.0 : array_sum($values) / count($values);
}

echo greet("Sari"), "\n";
echo greet("Budi", title: "Pak"), "\n";
echo greet(greeting: "Hi", name: "Cici"), "\n";
echo average(3, 9, 4), " ", average(), " ", average(...[1, 2.5]), "\n";
```
```output
Hello, Sari!
Hello, Pak Budi!
Hi, Cici!
5.3333333333333 0 1.75
```

`...` juga bekerja ke arah sebaliknya: `average(...$array)` menyebarkan array menjadi argumen-argumen terpisah.

## Berdasarkan nilai dan referensi

Argumen dikirim **berdasarkan nilai**: fungsi mendapat salinan, dan array juga disalin (secara malas, hanya ketika diubah). `&` sebelum parameter mengirim **berdasarkan referensi**, jadi fungsi mengubah variabel milik pemanggil. Objek berperilaku berbeda karena variabel memegang handle ke objek itu (pelajaran 17). Utamakan mengembalikan nilai baru; pakai `&` ketika fungsi bawaan juga begitu (`sort`, `preg_match`).

<!-- diagram: call-stack -->

```php run
<?php
function addItemCopy(array $cart, string $item): array
{
    $cart[] = $item;
    return $cart;
}

function addItemInPlace(array &$cart, string $item): void
{
    $cart[] = $item;
}

$cart = ["rice"];
$newCart = addItemCopy($cart, "tea");
echo count($cart), " ", count($newCart), "\n";
addItemInPlace($cart, "eggs");
echo implode(",", $cart), "\n";

function nextTicket(): int
{
    static $counter = 0; // keeps its value between calls
    return ++$counter;
}
echo nextTicket(), nextTicket(), nextTicket(), "\n";
```
```output
1 2
rice,eggs
123
```

## Rekursi

Fungsi bisa memanggil dirinya sendiri; setiap panggilan mendapat variabel lokalnya sendiri di call stack. Setiap fungsi rekursif butuh kasus dasar yang menghentikannya. PHP tidak punya optimasi tail call dan stack-nya terbatas, jadi untuk rantai yang panjang loop lebih aman.

```php run
<?php
function factorial(int $n): int
{
    return $n <= 1 ? 1 : $n * factorial($n - 1);
}

function countDown(int $n): string
{
    if ($n === 0) {
        return "liftoff";
    }
    return "$n " . countDown($n - 1);
}

function sumDigits(int $n): int
{
    return $n < 10 ? $n : $n % 10 + sumDigits(intdiv($n, 10));
}

echo factorial(5), " ", factorial(20), "\n";
echo countDown(3), "\n";
echo sumDigits(98765), "\n";
```
```output
120 2432902008176640000
3 2 1 liftoff
35
```

<!-- quiz -->
1. Bagaimana memanggil `greet(string $name, string $greeting = "Hi")` dengan menyebut nama argumen greeting?
   - [x] `greet("Sari", greeting: "Halo")`
   - [ ] `greet(greeting = "Halo", "Sari")`
   - [ ] `greet($greeting: "Halo")`
   > Argumen bernama memakai nama parameter tanpa $.
2. Sebuah fungsi menerima array lalu menambah isinya. Apakah pemanggil melihat perubahannya?
   - [x] Tidak, kecuali parameternya dideklarasikan dengan &
   - [ ] Ya, selalu
   - [ ] Hanya untuk array asosiatif
   > Array dikirim berdasarkan nilai.
3. Apa arti `?int` sebagai tipe parameter?
   - [x] int atau null
   - [ ] Tipe apa pun
   - [ ] Parameter opsional
   > Nilai bawaan itulah yang membuat parameter opsional.
4. Apa yang dilakukan variabel `static` di dalam fungsi?
   - [x] Mempertahankan nilainya di antara panggilan
   - [ ] Menjadikannya konstanta
   - [ ] Membagikannya ke semua fungsi
   > Ia diinisialisasi sekali.
<!-- /quiz -->
