---
title: Namespace, file, dan Composer
level: intermediate
minutes: 25
summary: Memecah kode ke beberapa file dengan require_once, namespace dan use, autoloading PSR-4, Composer untuk dependensi, dan closure dengan use untuk fungsi bantu privat.
---

## File dan require

Proyek PHP dipecah menjadi beberapa file. `require 'file.php';` menjalankan file lain di titik itu (dan berhenti dengan fatal error jika file-nya tidak ada); `require_once` melewati file yang sudah dimuat, itulah yang kamu inginkan untuk definisi fungsi dan class; `include` hanya memberi warning ketika file-nya tidak ada. Sebuah file juga bisa melakukan `return` sebuah nilai, cara yang umum untuk menulis konfigurasi.

```php run
<?php
file_put_contents("config.php", "<?php return ['shop' => 'Warung Sari', 'tax' => 0.11];");
file_put_contents("money.php", <<<'PHP'
    <?php
    function rupiah(int $amount): string
    {
        return "Rp" . number_format($amount, 0, ",", ".");
    }
    PHP);

$config = require "config.php";
require_once "money.php";
require_once "money.php"; // skipped: already loaded
echo $config['shop'], " ", rupiah(1250000), " tax ", $config['tax'], "\n";
```
```output
Warung Sari Rp1.250.000 tax 0.11
```

Contoh ini menulis kedua file itu lebih dulu agar bisa berjalan sendiri; di proyek sungguhan file-file itu sudah ada di samping `index.php`.

## Namespace dan use

**Namespace** mengelompokkan class, fungsi, dan konstanta di bawah sebuah nama seperti `App\Billing`, sehingga dua pustaka sama-sama bisa punya class bernama `Invoice`. `use App\Billing\Invoice;` mengimpor sebuah nama, `use … as Alias` menggantinya, dan `\` di depan (`\strlen`) berarti namespace global. Menurut konvensi namespace mencerminkan folder: `App\Billing\Invoice` berada di `src/Billing/Invoice.php`.

```php run
<?php
namespace App\Billing {
    final class Invoice
    {
        public function __construct(public readonly int $total) {}
    }

    function vat(int $amount): int
    {
        return intdiv($amount * 11, 100);
    }
}

namespace App\Shipping {
    final class Invoice // same short name, different namespace
    {
        public function __construct(public readonly string $courier) {}
    }
}

namespace {
    use App\Billing\Invoice;
    use App\Shipping\Invoice as ShippingInvoice;
    use function App\Billing\vat;

    $bill = new Invoice(100000);
    $ship = new ShippingInvoice("JNE");
    echo Invoice::class, " ", $bill->total, " vat ", vat($bill->total), "\n";
    echo ShippingInvoice::class, " ", $ship->courier, "\n";
}
```
```output
App\Billing\Invoice 100000 vat 11000
App\Shipping\Invoice JNE
```

Beberapa namespace dalam satu file butuh bentuk berkurung seperti di sini; di proyek sungguhan setiap file diawali satu baris `namespace App\Billing;`. `Invoice::class` memberi nama lengkapnya sebagai string.

## Composer dan autoloading

**Composer** adalah package manager PHP. `composer require guzzlehttp/guzzle` mengunduh pustaka ke `vendor/` lalu mencatatnya di `composer.json` dan `composer.lock`. Composer juga menulis **autoloader**: dengan aturan PSR-4 seperti `"App\\": "src/"`, PHP memuat `src/Billing/Invoice.php` saat `App\Billing\Invoice` pertama kali dipakai, jadi kamu tidak pernah menulis `require` untuk class. Paket berasal dari packagist.org.

```json
{
    "require": {
        "php": "^8.3",
        "guzzlehttp/guzzle": "^7.9"
    },
    "autoload": {
        "psr-4": { "App\\": "src/" }
    }
}
```

```php
<?php
require __DIR__ . '/vendor/autoload.php';

use App\Billing\Invoice;      // loaded from src/Billing/Invoice.php on first use
use GuzzleHttp\Client;

$client = new Client(['timeout' => 5]);
$invoice = new Invoice(100000);
```

## Menjaga fungsi bantu tetap privat

PHP tidak punya `private` untuk fungsi di dalam file. Dua cara umum untuk menjauhkan fungsi bantu dari API publik adalah method `private static` di sebuah class, atau closure yang disimpan dalam variabel. Closure menangkap variabel luar dengan `use ($x)` (berdasarkan nilai) atau `use (&$x)` (berdasarkan referensi); arrow function `fn` menangkap secara otomatis.

```php run
<?php
final class Temperature
{
    public static function cToF(float $c): float { return self::round1($c * 9 / 5 + 32); }
    public static function fToC(float $f): float { return self::round1(($f - 32) * 5 / 9); }

    private static function round1(float $x): float
    {
        return round($x, 1); // PHP rounds halves away from zero
    }
}

echo Temperature::cToF(36.6), " ", Temperature::fToC(98.6), "\n";

$count = 0;
$increment = function () use (&$count): int {
    return ++$count;
};
$increment();
$increment();
$rate = 0.11;
$withTax = fn(int $p) => $p + $p * $rate; // captures $rate by value
echo $count, " ", $withTax(10000), "\n";
```
```output
97.9 37
2 11100
```

<!-- quiz -->
1. Apa beda `require` dan `include`?
   - [x] require berhenti dengan fatal error ketika file-nya tidak ada; include hanya memberi warning
   - [ ] Tidak ada
   - [ ] include lebih cepat
   > Varian _once melewati file yang sudah dimuat.
2. Apa yang dilakukan autoloading PSR-4?
   - [x] Memuat file class dari path yang diturunkan dari namespace-nya saat pertama dipakai
   - [ ] Mengompilasi PHP
   - [ ] Mengunduh paket
   > Composer menulis autoloader-nya.
3. Apa yang diberikan `Invoice::class`?
   - [x] Nama class lengkap sebagai string
   - [ ] Invoice baru
   - [ ] Path file-nya
   > Berguna untuk log dan factory.
4. Bagaimana closure menangkap `$count` agar bisa mengubahnya?
   - [x] `use (&$count)`
   - [ ] `use ($count)`
   - [ ] `global $count`
   > use ($count) menyalin nilainya.
<!-- /quiz -->
