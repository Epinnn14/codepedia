---
title: Namespaces, files and Composer
level: intermediate
minutes: 25
summary: Splitting code into files with require_once, namespaces and use, PSR-4 autoloading, Composer for dependencies, and closures with use for private helpers.
---

## Files and require

A PHP project is split into files. `require 'file.php';` runs another file at that point (and stops with a fatal error if it is missing); `require_once` skips files already loaded, which is what you want for function and class definitions; `include` only warns when the file is missing. A file can also `return` a value, which is a common way to write configuration.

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

This example writes the two files first so that it can run on its own; in a real project they already sit next to `index.php`.

## Namespaces and use

A **namespace** groups classes, functions and constants under a name such as `App\Billing`, so two libraries can both have a class called `Invoice`. `use App\Billing\Invoice;` imports a name, `use … as Alias` renames it, and a leading `\` (`\strlen`) means the global namespace. By convention the namespace mirrors the folder: `App\Billing\Invoice` lives in `src/Billing/Invoice.php`.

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

Several namespaces in one file need the braced form shown here; in a real project each file starts with one `namespace App\Billing;` line. `Invoice::class` gives the fully qualified name as a string.

## Composer and autoloading

**Composer** is PHP's package manager. `composer require guzzlehttp/guzzle` downloads a library into `vendor/` and records it in `composer.json` and `composer.lock`. Composer also writes an **autoloader**: with a PSR-4 rule such as `"App\\": "src/"`, PHP loads `src/Billing/Invoice.php` the first time `App\Billing\Invoice` is used, so you never write `require` for classes. Packages come from packagist.org.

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

## Keeping helpers private

PHP has no `private` for functions in a file. Two common ways to keep a helper out of the public API are a `private static` method on a class, or a closure stored in a variable. A closure captures outer variables with `use ($x)` (by value) or `use (&$x)` (by reference); an arrow function `fn` captures automatically.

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
1. What is the difference between `require` and `include`?
   - [x] require stops with a fatal error when the file is missing; include only warns
   - [ ] None
   - [ ] include is faster
   > _once variants skip files already loaded.
2. What does PSR-4 autoloading do?
   - [x] Loads a class file from a path derived from its namespace on first use
   - [ ] Compiles PHP
   - [ ] Downloads packages
   > Composer writes the autoloader.
3. What does `Invoice::class` give?
   - [x] The fully qualified class name as a string
   - [ ] A new Invoice
   - [ ] The file path
   > Useful for logs and factories.
4. How does a closure capture `$count` so it can change it?
   - [x] `use (&$count)`
   - [ ] `use ($count)`
   - [ ] `global $count`
   > use ($count) copies the value.
<!-- /quiz -->
