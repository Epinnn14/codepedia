---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Apa yang dilakukan `assertSame(5, "5")` di PHPUnit?
   - [x] Gagal, karena tipenya berbeda
   - [ ] Lulus
   - [ ] Melempar TypeError
   > assertEquals akan lulus.
2. Untuk apa data provider?
   - [x] Menjalankan satu method tes dengan banyak set argumen
   - [ ] Terhubung ke database
   - [ ] Membuat pengguna palsu
   > Setiap baris dilaporkan terpisah.
3. Perkakas mana yang menemukan error tipe tanpa menjalankan kode?
   - [x] PHPStan
   - [ ] PHPUnit
   - [ ] Composer
   > Psalm melakukan hal yang sama.
<!-- /quiz -->

<!-- task -->
## Perbaiki pembagi tagihan

`splitBill(int $total, int $people): ?array` seharusnya mengembalikan bagian setiap orang, dengan `$total % $people` orang pertama membayar satu lebih banyak agar jumlah semua bagian sama dengan total, atau `null` untuk 0 orang. Starter berisi versi yang salah dan test runner yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki fungsinya agar semua tes lulus. Lalu, untuk setiap baris input `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris dari runner harus tetap paling awal.

```php starter
<?php
function splitBill(int $total, int $people): ?array
{
    // tulis kodemu di sini
    if ($people === 0) {
        return null;
    }
    return array_fill(0, $people, intdiv($total, $people));
}

function runTests(): int
{
    $passed = 0;
    $passed += splitBill(100, 4) === [25, 25, 25, 25] ? 1 : 0;
    $passed += splitBill(10, 3) === [4, 3, 3] ? 1 : 0;
    $passed += splitBill(5, 0) === null ? 1 : 0;
    return $passed;
}

echo "tests ", runTests(), "/3\n";
```

```php solution
<?php
function splitBill(int $total, int $people): ?array
{
    if ($people === 0) {
        return null;
    }
    $base = intdiv($total, $people);
    $extra = $total % $people;
    return array_map(fn(int $i) => $i < $extra ? $base + 1 : $base, range(0, $people - 1));
}

function runTests(): int
{
    $passed = 0;
    $passed += splitBill(100, 4) === [25, 25, 25, 25] ? 1 : 0;
    $passed += splitBill(10, 3) === [4, 3, 3] ? 1 : 0;
    $passed += splitBill(5, 0) === null ? 1 : 0;
    return $passed;
}

echo "tests ", runTests(), "/3\n";
while (($line = fgets(STDIN)) !== false) {
    [$total, $people] = array_map('intval', explode(" ", trim($line)));
    $shares = splitBill($total, $people);
    echo $shares === null ? "error: no people" : implode(" ", $shares), "\n";
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Teori.** Starter lulus 2 dari 3 tes: kasus yang gagal `splitBill(10, 3)` menunjukkan bahwa sisanya hilang (3 + 3 + 3 = 9). Membagikan `$total % $people` unit tambahan ke orang-orang pertama membuat jumlah semua bagian pas. Menjalankan tes sebelum membaca input berarti fungsi yang rusak ketahuan lebih dulu.

**Praktik.** `===` pada array memeriksa key, nilai, tipe, dan urutan yang sama, jadi `[4, 3, 3]` harus cocok persis.
<!-- /task -->

<!-- task -->
## Fungsi bantu pemeriksa

Tulis `final class Checker` dengan `check(string $name, mixed $got, mixed $want): void` yang mencetak `ok <nama>` ketika nilainya identik (`===`), atau `FAIL <nama>: got <hasil>, want <harapan>`, dan menghitung yang lulus dan gagal, serta `summary(): string` yang mengembalikan `<lulus> passed, <gagal> failed`. Setiap baris input berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` berisi bilangan bulat (yang pertama boleh negatif). Hitung sebagai `int`, panggil `check` dengan nilai harapan sebagai `int`, lalu akhiri dengan ringkasannya.

```php starter
<?php
final class Checker
{
    // tulis kodemu di sini
    public function summary(): string
    {
        return "";
    }
}

$checker = new Checker();
while (($line = fgets(STDIN)) !== false) {
    [$name, $expr, $want] = explode(" ", trim($line));
}
echo $checker->summary(), "\n";
```

```php solution
<?php
final class Checker
{
    private int $passed = 0;
    private int $failed = 0;

    public function check(string $name, mixed $got, mixed $want): void
    {
        if ($got === $want) {
            $this->passed++;
            echo "ok $name\n";
            return;
        }
        $this->failed++;
        echo "FAIL $name: got ", var_export($got, true), ", want ", var_export($want, true), "\n";
    }

    public function summary(): string
    {
        return "{$this->passed} passed, {$this->failed} failed";
    }
}

function evaluate(string $expr): int
{
    preg_match('/^(-?\d+)([-+*])(-?\d+)$/', $expr, $m);
    [, $a, $op, $b] = $m;
    return match ($op) {
        "+" => (int) $a + (int) $b,
        "-" => (int) $a - (int) $b,
        "*" => (int) $a * (int) $b,
    };
}

$checker = new Checker();
while (($line = fgets(STDIN)) !== false) {
    [$name, $expr, $want] = explode(" ", trim($line));
    $checker->check($name, evaluate($expr), (int) $want);
}
echo $checker->summary(), "\n";
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Teori.** Membandingkan dengan `===` berarti `20` dan `"20"` berbeda, persis hal yang seharusnya disadari sebuah tes; itulah sebabnya nilai harapan diubah ke `int` lebih dulu. Mencetak kedua nilai dengan `var_export` saat gagal itulah yang membuat tes berguna. Menyimpan penghitung di dalam objek menghindari variabel global.

**Praktik.** Pola `^(-?\d+)([-+*])(-?\d+)$` menangkap bilangan pertama beserta minus opsionalnya, operator, dan bilangan kedua, jadi `-3+1` terbaca dengan benar.
<!-- /task -->
