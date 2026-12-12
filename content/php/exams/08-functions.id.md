---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Apa yang diterima `function f(int ...$xs)`?
   - [x] Berapa pun int, dikumpulkan ke dalam array
   - [ ] Tepat satu array
   - [ ] Tidak ada
   > f(...$array) menyebarkan array ke dalamnya.
2. Apa arti `&` pada `function add(array &$cart)`?
   - [x] Array milik pemanggil diubah secara langsung
   - [ ] Array-nya disalin
   - [ ] Parameternya opsional
   > Tanpa &, array dikirim berdasarkan nilai.
3. Apa yang diizinkan tipe kembalian `?array`?
   - [x] Array atau null
   - [ ] Tipe apa pun
   - [ ] Hanya array kosong
   > Pemanggil harus memeriksa null.
<!-- /quiz -->

<!-- task -->
## Pemeriksa bilangan prima

Tulis `function isPrime(int $n): bool` lalu pakai: untuk setiap bilangan input `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua bilangan, cetak `primes: <jumlah>`.

```php starter
<?php
declare(strict_types=1);

function isPrime(int $n): bool
{
    // tulis kodemu di sini
    return false;
}

$count = 0;
while (($line = fgets(STDIN)) !== false) {
    $n = (int) $line;
}
echo "primes: $count\n";
```

```php solution
<?php
declare(strict_types=1);

function isPrime(int $n): bool
{
    if ($n < 2) {
        return false;
    }
    for ($d = 2; $d * $d <= $n; $d++) {
        if ($n % $d === 0) {
            return false;
        }
    }
    return true;
}

$count = 0;
while (($line = fgets(STDIN)) !== false) {
    $n = (int) $line;
    if (isPrime($n)) {
        $count++;
        echo "$n prime\n";
    } else {
        echo "$n not prime\n";
    }
}
echo "primes: $count\n";
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Teori.** Pembagi yang lebih besar dari √n pasti berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji sampai `$d * $d <= $n` sudah cukup: sekitar 31.623 langkah untuk 1.000.000.007. `return` di dalam loop berhenti begitu pembagi ditemukan. Memberi tipe pada parameter dan nilai kembalian mendokumentasikan fungsinya dan, dengan `strict_types`, menolak argumen string.

**Praktik.** Membandingkan `$d * $d <= $n` menghindari `sqrt` dan pembulatan floating point-nya.
<!-- /task -->

<!-- task -->
## Minimum, maksimum, dan rata-rata

Tulis `function stats(array $values): ?array` yang mengembalikan `['min' => …, 'max' => …, 'mean' => …]`, atau `null` untuk array kosong. Setiap baris input berisi bilangan bulat dipisah spasi (boleh tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu angka desimal, atau `empty`.

```php starter
<?php
function stats(array $values): ?array
{
    // tulis kodemu di sini
    return null;
}

while (($line = fgets(STDIN)) !== false) {
    $values = array_map('intval', preg_split('/\s+/', trim($line), flags: PREG_SPLIT_NO_EMPTY));
}
```

```php solution
<?php
function stats(array $values): ?array
{
    if ($values === []) {
        return null;
    }
    return ['min' => min($values), 'max' => max($values), 'mean' => array_sum($values) / count($values)];
}

while (($line = fgets(STDIN)) !== false) {
    $values = array_map('intval', preg_split('/\s+/', trim($line), flags: PREG_SPLIT_NO_EMPTY));
    $s = stats($values);
    if ($s === null) {
        echo "empty\n";
    } else {
        printf("min=%d max=%d mean=%.1f\n", $s['min'], $s['max'], $s['mean']);
    }
}
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Teori.** `?array` menyatakan bahwa fungsi mengembalikan array atau `null`, dan `null` adalah jawaban jujur untuk "tidak ada statistik". `min` dan `max` pada array kosong melempar `ValueError`, jadi pemeriksaan kosong harus didahulukan. `PREG_SPLIT_NO_EMPTY` membuat baris kosong menghasilkan `[]` alih-alih `[""]`.

**Praktik.** Memeriksa `=== null` sebelum memakai hasilnya menjaga kedua kasus tetap terlihat di kode pemanggil.
<!-- /task -->
