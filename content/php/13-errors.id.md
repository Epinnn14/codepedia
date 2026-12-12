---
title: Error dan exception
level: intermediate
minutes: 25
summary: try, catch, dan finally, hierarki Throwable berisi Error dan Exception, melempar class exception buatan sendiri, menangkap beberapa tipe, warning dibanding exception, dan melempar ulang dengan exception sebelumnya.
---

## try, catch, finally

Kode yang mungkin gagal ditaruh di `try`. Ketika sesuatu **dilempar**, PHP melompat ke `catch` pertama yang tipenya cocok, dan `finally` berjalan dalam setiap keadaan, tempat untuk melepas sumber daya. Semua yang bisa dilempar mengimplementasikan `Throwable`, yang punya dua cabang: **`Error`** untuk masalah di kode itu sendiri (`TypeError`, `DivisionByZeroError`, memanggil fungsi yang tidak ada) dan **`Exception`** untuk kondisi yang memang diharapkan ditangani program (`InvalidArgumentException`, `RuntimeException`, `JsonException`).

<!-- diagram: exception-flow -->

```php run
<?php
function perItem(int $total, int $count): int
{
    return intdiv($total, $count);
}

foreach ([[100000, 4], [5000, 0]] as [$total, $count]) {
    try {
        $share = perItem($total, $count);
        echo "share: $share\n";
    } catch (DivisionByZeroError $e) {
        echo "cannot split: ", $e->getMessage(), "\n";
    } finally {
        echo "checked $total/$count\n";
    }
}

try {
    $data = json_decode("{bad json", flags: JSON_THROW_ON_ERROR);
} catch (JsonException $e) {
    echo get_class($e), ": ", $e->getMessage(), "\n";
}
```
```output
share: 25000
checked 100000/4
cannot split: Division by zero
checked 5000/0
JsonException: Syntax error
```

`JSON_THROW_ON_ERROR` membuat `json_decode` melempar exception alih-alih diam-diam mengembalikan `null`, kebiasaan baik untuk setiap fungsi yang menyediakannya.

## Melempar exception sendiri

`throw new SomeException("pesan")` menghentikan fungsi saat ini dan membongkar call stack sampai ada `catch` yang cocok. Definisikan class sendiri dengan mewarisi `Exception` (atau `DomainException`, `InvalidArgumentException`…) agar pemanggil bisa menangkap tepat error milikmu. Satu `catch (A | B $e)` menangani beberapa tipe, dan `getMessage`, `getCode`, `getLine`, serta `getPrevious` milik exception memberi detailnya.

```php run
<?php
declare(strict_types=1);

final class InsufficientFunds extends DomainException
{
    public function __construct(public readonly int $balance, public readonly int $wanted)
    {
        parent::__construct("insufficient funds: balance $balance, wanted $wanted");
    }
}

function withdraw(int $balance, int $amount): int
{
    if ($amount <= 0) {
        throw new InvalidArgumentException("amount must be positive, got $amount");
    }
    if ($amount > $balance) {
        throw new InsufficientFunds($balance, $amount);
    }
    return $balance - $amount;
}

foreach ([30, 80, -5] as $amount) {
    try {
        $left = withdraw(50, $amount);
        echo "left $left\n";
    } catch (InsufficientFunds $e) {
        echo $e->getMessage(), " (short by ", $e->wanted - $e->balance, ")\n";
    } catch (InvalidArgumentException | TypeError $e) {
        echo "bad input: ", $e->getMessage(), "\n";
    }
}
```
```output
left 20
insufficient funds: balance 50, wanted 80 (short by 30)
bad input: amount must be positive, got -5
```

## Warning, melempar ulang, dan jalan terakhir

Beberapa fungsi lama melaporkan masalah sebagai **warning** alih-alih exception: `file_get_contents` pada file yang tidak ada mencetak warning dan mengembalikan `false`. Periksa nilai kembaliannya (atau bungkus dan lempar exception). Ketika kamu menangkap exception hanya untuk menambah konteks, lempar exception baru dengan yang asli sebagai `previous`, agar penyebab sebenarnya tidak hilang. Hindari `catch (Throwable $e)` di sekitar segalanya: itu menyembunyikan bug. Tangkap tipe spesifik yang bisa kamu tangani, dan biarkan sisanya mencapai satu penangan di tingkat atas.

```php run
<?php
final class ConfigError extends RuntimeException {}

function loadConfig(string $path): array
{
    $text = @file_get_contents($path); // @ hides the warning; the false is checked instead
    if ($text === false) {
        throw new ConfigError("cannot read $path");
    }
    try {
        return json_decode($text, true, flags: JSON_THROW_ON_ERROR);
    } catch (JsonException $e) {
        throw new ConfigError("invalid JSON in $path", previous: $e);
    }
}

file_put_contents("app.json", '{"port": 8080');
foreach (["missing.json", "app.json"] as $path) {
    try {
        loadConfig($path);
    } catch (ConfigError $e) {
        $cause = $e->getPrevious();
        echo $e->getMessage(), $cause ? " (cause: {$cause->getMessage()})" : "", "\n";
    }
}
```
```output
cannot read missing.json
invalid JSON in app.json (cause: Syntax error)
```

<!-- quiz -->
1. Cabang Throwable mana yang ditujukan untuk kondisi yang seharusnya ditangani program?
   - [x] Exception
   - [ ] Error
   - [ ] Warning
   > Error untuk bug seperti TypeError.
2. Kapan `finally` berjalan?
   - [x] Selalu, baik ada yang dilempar maupun tidak
   - [ ] Hanya setelah exception
   - [ ] Hanya ketika tidak ada yang gagal
   > Pakai untuk melepas sumber daya.
3. Bagaimana mempertahankan penyebab asli ketika melempar exception baru?
   - [x] Kirim sebagai argumen previous
   - [ ] Cetak dulu
   - [ ] Tidak bisa
   > getPrevious() membacanya kembali.
4. Apa yang dilakukan `file_get_contents("missing.txt")`?
   - [x] Memunculkan warning dan mengembalikan false
   - [ ] Melempar Exception
   - [ ] Mengembalikan ""
   > Periksa dengan === false.
<!-- /quiz -->
