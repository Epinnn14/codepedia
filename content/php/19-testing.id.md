---
title: Testing dan debugging
level: advanced
minutes: 25
summary: Unit test dengan PHPUnit, assertion dan data provider, menguji exception, fungsi bantu pemeriksa kecil, assert(), var_dump dan perkakas debugging, serta analisis statis.
---

## Unit test dengan PHPUnit

**PHPUnit** adalah framework tes standar (Pest adalah lapisan populer di atasnya). Class tes mewarisi `TestCase`; setiap method publik yang namanya diawali `test` (atau punya atribut `#[Test]`) adalah sebuah tes. `assertSame($harapan, $hasil)` membandingkan dengan `===`, `expectException` memeriksa bahwa kode melempar exception, dan `#[DataProvider]` menjalankan satu tes dengan banyak input. Tes dijalankan dengan `vendor/bin/phpunit`.

```php
<?php
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class PriceTest extends TestCase
{
    public function testTenPercent(): void
    {
        $this->assertSame(45000, discount(50000, 10));
    }

    public static function cases(): array
    {
        return [[1000, 0, 1000], [999, 50, 500]];
    }

    #[DataProvider('cases')]
    public function testDiscounts(int $price, int $percent, int $expected): void
    {
        $this->assertSame($expected, discount($price, $percent));
    }

    public function testNegativePercent(): void
    {
        $this->expectException(InvalidArgumentException::class);
        discount(100, -5);
    }
}
```

```text
$ vendor/bin/phpunit tests
OK (4 tests, 4 assertions)
```

## Fungsi bantu pemeriksa

Inti framework tes itu kecil: jalankan kode, bandingkan dengan nilai yang diharapkan, dan laporkan kedua nilai ketika berbeda. Fungsi bantu yang mencetak nama, nilai sebenarnya, dan nilai yang diharapkan membuat pemeriksaan yang gagal mudah didiagnosis.

```php run
<?php
function discount(int $price, int $percent): int
{
    return $price - intdiv($price * $percent, 100);
}

function initials(string $name): string
{
    $words = preg_split('/\s+/', trim($name));
    return implode("", array_map(fn($w) => $w[0] . ".", $words));
}

$run = 0;
$failed = 0;
function check(string $name, mixed $got, mixed $want): void
{
    global $run, $failed;
    $run++;
    if ($got !== $want) {
        $failed++;
        echo "FAIL $name: got ", var_export($got, true), ", want ", var_export($want, true), "\n";
    }
}

check("10% off", discount(50000, 10), 45000);
check("half of 999", discount(999, 50), 499);
check("initials", initials("budi santoso"), "B.S.");
check("one word", initials("Ana"), "A.");
echo "$run run, $failed failed\n";
```
```output
FAIL half of 999: got 500, want 499
FAIL initials: got 'b.s.', want 'B.S.'
4 run, 2 failed
```

Dua pemeriksaan gagal dengan alasan berbeda. `discount(999, 50)` bernilai `500` karena `intdiv` membulatkan potongannya ke bawah, jadi **harapannya** yang salah. `initials("budi santoso")` menyalin huruf apa adanya, jadi **kodenya** butuh `strtoupper`. Mencetak kedua nilai memberi tahu mana yang harus diperbaiki.

## Debugging dan analisis statis

- `var_dump`, `print_r`, dan `var_export` menampilkan nilai beserta strukturnya; `debug_print_backtrace()` menunjukkan jalur kode sampai ke titik itu.
- `assert($kondisi)` memeriksa asumsi saat pengembangan (dimatikan di produksi dengan `zend.assertions=-1`).
- **Xdebug** menambahkan breakpoint dan debugging langkah demi langkah di VS Code atau PhpStorm.
- **PHPStan** dan **Psalm** membaca kodemu tanpa menjalankannya dan menemukan error tipe, panggilan yang salah, dan kode mati; bersama `strict_types` keduanya menangkap banyak bug sebelum tes apa pun berjalan.

```php run
<?php
function average(array $xs): float
{
    assert(count($xs) > 0, "average() needs at least one value");
    return array_sum($xs) / count($xs);
}

echo average([2, 4, 9]), "\n";
var_dump(["id" => 7, "tags" => ["home"]]);
echo average([]), "\n";
```
```output
5
array(2) {
  ["id"]=>
  int(7)
  ["tags"]=>
  array(1) {
    [0]=>
    string(4) "home"
  }
}
Fatal error:  Uncaught AssertionError: average() needs at least one value in index.php:4
Stack trace:
#0 index.php(4): assert(false, 'average() needs...')
#1 index.php(10): average(Array)
#2 {main}
  thrown in index.php on line 4
```

<!-- quiz -->
1. Assertion PHPUnit mana yang membandingkan dengan `===`?
   - [x] assertSame
   - [ ] assertEquals
   - [ ] assertTrue
   > assertEquals membandingkan secara longgar.
2. Bagaimana menguji bahwa sebuah fungsi melempar exception?
   - [x] `$this->expectException(X::class)` sebelum memanggilnya
   - [ ] Membungkusnya dengan echo
   - [ ] Tidak bisa
   > Tesnya gagal jika tidak ada yang dilempar.
3. Apa yang dilakukan PHPStan?
   - [x] Menemukan bug dengan menganalisis kode tanpa menjalankannya
   - [ ] Menjalankan tes
   - [ ] Memformat kode
   > php-cs-fixer memformat kode.
4. Sebuah pemeriksaan gagal. Apa yang mungkin salah?
   - [x] Kodenya atau harapannya
   - [ ] Hanya kodenya
   - [ ] Hanya PHP
   > Baca kedua nilai untuk memutuskan.
<!-- /quiz -->
