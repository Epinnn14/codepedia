---
title: Ujian: Idiom dan gaya
---

<!-- quiz -->
1. Apa pernyataan pertama file PHP modern yang biasanya dipakai?
   - [x] `declare(strict_types=1);`
   - [ ] `error_reporting(0);`
   - [ ] `global $config;`
   > Ia mengubah tipe yang tidak cocok menjadi error.
2. Bagaimana "mengubah" property dari value object readonly?
   - [x] Membuat objek baru dengan nilai baru
   - [ ] Memberinya nilai lagi
   - [ ] Pakai unset dulu
   > Method with membuatnya praktis.
3. Penamaan mana yang cocok untuk konstanta class PHP?
   - [x] `MAX_ITEMS`
   - [ ] `maxItems`
   - [ ] `$MaxItems`
   > Method memakai camelCase.
<!-- /quiz -->

<!-- task -->
## Refaktor ke idiom

Starter-nya berjalan tetapi ditulis dengan gaya lama (loop indeks, bilangan ajaib sebagai penanda maksimum, penggabungan string). Tulis ulang `function summary(array $nums): string` dengan fungsi array dan `sprintf`. Ia mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berisi `-` jika kosong. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat, lalu cetak ringkasannya.

```php starter
<?php
function summary(array $nums): string
{
    // tulis kodemu di sini
    $sum = 0;
    $max = -999999999999;
    $evens = 0;
    for ($i = 0; $i < count($nums); $i++) {
        $sum = $sum + $nums[$i];
        if ($nums[$i] > $max) {
            $max = $nums[$i];
        }
        if ($nums[$i] % 2 == 0) {
            $evens = $evens + 1;
        }
    }
    $maxText = $max == -999999999999 ? "-" : $max;
    return "count=" . count($nums) . " sum=" . $sum . " max=" . $maxText . " evens=" . $evens;
}

$nums = [];
while (($line = fgets(STDIN)) !== false) {
    $value = filter_var(trim($line), FILTER_VALIDATE_INT);
    if ($value !== false) {
        $nums[] = $value;
    }
}
echo summary($nums), "\n";
```

```php solution
<?php
declare(strict_types=1);

/** @param list<int> $nums */
function summary(array $nums): string
{
    return sprintf(
        "count=%d sum=%d max=%s evens=%d",
        count($nums),
        array_sum($nums),
        $nums === [] ? "-" : (string) max($nums),
        count(array_filter($nums, fn(int $n) => $n % 2 === 0)),
    );
}

$nums = [];
while (($line = fgets(STDIN)) !== false) {
    $value = filter_var(trim($line), FILTER_VALIDATE_INT);
    if ($value !== false) {
        $nums[] = $value;
    }
}
echo summary($nums), "\n";
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Teori.** Penanda `-999999999999` adalah bug yang tinggal menunggu waktu: list yang benar-benar berisi bilangan itu akan mencetak `-`. Memeriksa `$nums === []` menyatakan kondisi sebenarnya, dan `array_sum`, `max`, serta `count(array_filter(…))` masing-masing menamai apa yang dilakukan loop lama. Satu `sprintf` menggantikan rantai `.` dan menunjukkan format output di satu tempat.

**Praktik.** Koma setelah argumen terakhir diperbolehkan, yang menjaga diff tetap kecil ketika argumen ditambahkan.
<!-- /task -->

<!-- task -->
## Pesanan dengan nilai bawaan

Definisikan `final readonly class Order` dengan parameter constructor yang dipromosikan dan nilai bawaan: `string $item = "unknown"`, `int $qty = 1`, `bool $express = false`, `?string $note = null`, serta `__toString` yang mengembalikan `<qty>x <item>`, diikuti ` (express)` jika express bernilai true, lalu ` - <note>` jika ada catatan. Setiap baris input berisi pasangan `key=value` dipisah spasi (`item`, `qty`, `express`, `note`); kumpulkan yang valid ke dalam array argumen bernama lalu buat pesanannya dengan `new Order(...$args)`. Key yang tidak dikenal dan nilai yang buruk diabaikan.

```php starter
<?php
final readonly class Order
{
    // tulis kodemu di sini
}

while (($line = fgets(STDIN)) !== false) {
    $args = [];
}
```

```php solution
<?php
declare(strict_types=1);

final readonly class Order
{
    public function __construct(
        public string $item = "unknown",
        public int $qty = 1,
        public bool $express = false,
        public ?string $note = null,
    ) {}

    public function __toString(): string
    {
        return "{$this->qty}x {$this->item}"
            . ($this->express ? " (express)" : "")
            . ($this->note === null ? "" : " - {$this->note}");
    }
}

while (($line = fgets(STDIN)) !== false) {
    $args = [];
    foreach (preg_split('/\s+/', trim($line), flags: PREG_SPLIT_NO_EMPTY) as $pair) {
        [$key, $value] = array_pad(explode("=", $pair, 2), 2, null);
        $parsed = match ($key) {
            "item", "note" => $value,
            "qty" => filter_var($value, FILTER_VALIDATE_INT, FILTER_NULL_ON_FAILURE),
            "express" => filter_var($value, FILTER_VALIDATE_BOOLEAN, FILTER_NULL_ON_FAILURE),
            default => null,
        };
        if ($parsed !== null) {
            $args[$key] = $parsed;
        }
    }
    echo new Order(...$args), "\n";
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Teori.** Menyebarkan array berkey string (`new Order(...$args)`) mengirim **argumen bernama**, jadi setiap key yang tidak ada mempertahankan nilai bawaannya dari constructor. `readonly class` membuat pesanan immutable setelah dibangun. `filter_var` dengan `FILTER_NULL_ON_FAILURE` mengembalikan `null` untuk nilai yang buruk, jadi satu pemeriksaan `!== null` membuang bilangan dan boolean yang buruk sekaligus.

**Praktik.** `__toString` menaruh aturan tampilan di samping datanya, sehingga `echo new Order(...)` mencetak barisnya.
<!-- /task -->
