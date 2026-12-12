---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Tipe mana yang menangkap `Error` maupun `Exception`?
   - [x] Throwable
   - [ ] Exception
   - [ ] Error
   > Tangkap tipe yang lebih sempit jika bisa.
2. Apa yang dilakukan `intdiv(1, 0)`?
   - [x] Melempar DivisionByZeroError
   - [ ] Mengembalikan INF
   - [ ] Mengembalikan 0
   > fdiv(1, 0) mengembalikan INF.
3. Bagaimana menangkap dua tipe exception dalam satu blok?
   - [x] `catch (A | B $e)`
   - [ ] `catch (A, B $e)`
   - [ ] `catch (A && B $e)`
   > Nama variabelnya dipakai bersama.
<!-- /quiz -->

<!-- task -->
## Validator konfigurasi

Setiap baris berisi `key=value`. Tulis `function parseLine(string $line): array` yang mengembalikan `[$key, $value]` atau melempar `ConfigError` buatan sendiri (mewarisi `Exception`) dengan pesan `missing '='`, `empty key`, atau `bad number` (nilainya harus bilangan bulat dari 0 sampai 65535). Pangkas spasi di sekitar key dan value. Tangkap error-nya per baris lalu cetak `<key> = <value>` atau `line <n>: <pesan>`.

```php starter
<?php
final class ConfigError extends Exception {}

function parseLine(string $line): array
{
    // tulis kodemu di sini
    return ["", 0];
}

$n = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
}
```

```php solution
<?php
final class ConfigError extends Exception {}

function parseLine(string $line): array
{
    if (!str_contains($line, "=")) {
        throw new ConfigError("missing '='");
    }
    [$key, $value] = array_map('trim', explode("=", $line, 2));
    if ($key === "") {
        throw new ConfigError("empty key");
    }
    $number = filter_var($value, FILTER_VALIDATE_INT, ['options' => ['min_range' => 0, 'max_range' => 65535]]);
    if ($number === false) {
        throw new ConfigError("bad number");
    }
    return [$key, $number];
}

$n = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
    try {
        [$key, $value] = parseLine(rtrim($line, "\n"));
        echo "$key = $value\n";
    } catch (ConfigError $e) {
        echo "line $n: ", $e->getMessage(), "\n";
    }
}
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Teori.** Class exception buatan sendiri membuat pemanggil bisa menangkap tepat error yang dilaporkan parser ini, sementara masalah lain, yang berarti bug, tetap muncul. `explode("=", $line, 2)` hanya memecah di `=` pertama. `filter_var` dengan `min_range` dan `max_range` memvalidasi bilangan dan rentangnya dalam satu panggilan dan mengembalikan `false` jika tidak valid. `try` berada di dalam loop, jadi satu baris yang buruk tidak menghentikan sisanya.

**Praktik.** `array_map('trim', …)` memangkas key dan value sekaligus.
<!-- /task -->

<!-- task -->
## Rantai pembagian aman

Setiap baris berisi bilangan awal diikuti para pembagi (bilangan bulat). Bagi bilangan awal dengan setiap pembagi secara berurutan memakai `intdiv`. Tulis `function chain(array $words): int` yang melempar `InvalidArgumentException` ketika ada kata yang bukan bilangan bulat (diperiksa untuk setiap kata sebelum membagi) dan membiarkan `intdiv` melempar `DivisionByZeroError`. Cetak hasilnya, `invalid`, atau `undefined`.

```php starter
<?php
function chain(array $words): int
{
    // tulis kodemu di sini
    return 0;
}

while (($line = fgets(STDIN)) !== false) {
    $words = preg_split('/\s+/', trim($line));
}
```

```php solution
<?php
function chain(array $words): int
{
    $nums = [];
    foreach ($words as $w) {
        $n = filter_var($w, FILTER_VALIDATE_INT);
        if ($n === false) {
            throw new InvalidArgumentException("not a number: $w");
        }
        $nums[] = $n;
    }
    $value = array_shift($nums);
    foreach ($nums as $d) {
        $value = intdiv($value, $d);
    }
    return $value;
}

while (($line = fgets(STDIN)) !== false) {
    $words = preg_split('/\s+/', trim($line));
    try {
        echo chain($words), "\n";
    } catch (InvalidArgumentException) {
        echo "invalid\n";
    } catch (DivisionByZeroError) {
        echo "undefined\n";
    }
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Teori.** Dua jenis kegagalan melewati panggilan yang sama: `InvalidArgumentException` (sebuah `Exception`, input buruk) dan `DivisionByZeroError` (sebuah `Error`, dilempar `intdiv`). Blok `catch` terpisah setelah satu `try` menangani masing-masing dengan berbeda. Memvalidasi setiap kata lebih dulu berarti kata yang buruk tetap dilaporkan walaupun ada nol lebih awal.

**Praktik.** Sejak PHP 8, `catch` boleh tidak menyebut variabel ketika objek exception-nya tidak dipakai.
<!-- /task -->
