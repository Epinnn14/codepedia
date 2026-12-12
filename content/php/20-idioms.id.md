---
title: Idiom dan gaya
level: advanced
minutes: 25
summary: strict_types dan kode bertipe, constructor promotion dan value object readonly, match, nullsafe ?->, argumen bernama, enum alih-alih string ajaib, penamaan PSR-12, serta perkakas seperti php-cs-fixer dan PHPStan.
---

## PHP modern dalam beberapa aturan

- Awali setiap file dengan `declare(strict_types=1);` dan beri tipe setiap parameter, nilai kembalian, dan property.
- Pakai **value object** kecil yang immutable (`final readonly class`) alih-alih array lepas untuk data yang punya makna.
- Utamakan `match` dibanding `switch`, `===` dibanding `==`, dan enum dibanding string ajaib.
- Pakai `?->` dan `??` untuk nilai yang tidak ada alih-alih `if` bersarang.
- Sebut nama argumen ketika sebuah panggilan akan menjadi deretan nilai yang tidak jelas maknanya.

```php run
<?php
declare(strict_types=1);

enum CupSize: string
{
    case Small = 'small';
    case Medium = 'medium';
    case Large = 'large';
}

final readonly class Coffee
{
    public function __construct(
        public CupSize $size = CupSize::Medium,
        public bool $extraShot = false,
        public ?string $note = null,
    ) {}

    public function price(): int
    {
        $base = match ($this->size) {
            CupSize::Small => 15000,
            CupSize::Medium => 20000,
            CupSize::Large => 26000,
        };
        return $base + ($this->extraShot ? 6000 : 0);
    }

    public function with(?CupSize $size = null, ?bool $extraShot = null): self
    {
        return new self($size ?? $this->size, $extraShot ?? $this->extraShot, $this->note);
    }
}

$order = new Coffee(extraShot: true);
$big = $order->with(size: CupSize::Large);
echo $order->size->value, " ", $order->price(), " | ", $big->size->value, " ", $big->price(), "\n";
$customer = null; // e.g. a guest checkout
echo $order->note ?? "no note", ", ", $customer?->address?->city ?? "unknown city", "\n";
```
```output
medium 26000 | large 32000
no note, unknown city
```

`readonly class` membuat setiap property readonly, jadi "mengubah" kopi berarti membangun yang baru; method `with` menjaga hal itu tetap praktis. Argumen bernama membuat `new Coffee(extraShot: true)` bisa melewati ukurannya.

## Penamaan dan perkakas

- Gaya PSR-12 dan PER: class dengan `PascalCase`, method dan variabel dengan `camelCase`, konstanta dengan `UPPER_CASE`, satu class per file, indentasi 4 spasi, kurung kurawal di baris tersendiri untuk class dan method.
- Biarkan **php-cs-fixer** atau **PHP_CodeSniffer** memformat kode, dan **PHPStan** atau **Psalm** memeriksanya, di CI.
- Fungsi kecil dengan input dan output bertipe, tanpa state global tersembunyi, return lebih awal alih-alih percabangan yang dalam.

```php run
<?php
declare(strict_types=1);

// Before: loose arrays, magic strings, nested ifs
function labelOld($order)
{
    if ($order) {
        if ($order['status'] == 'paid') {
            return 'Lunas: ' . $order['customer'];
        } else {
            if ($order['status'] == 'pending') {
                return 'Menunggu';
            }
        }
    }
    return 'Tidak dikenal';
}

// After: a value object, an enum, match and early returns
enum Status: string
{
    case Paid = 'paid';
    case Pending = 'pending';
}

final readonly class Order
{
    public function __construct(public string $customer, public Status $status) {}
}

function label(?Order $order): string
{
    if ($order === null) {
        return 'Tidak dikenal';
    }
    return match ($order->status) {
        Status::Paid => "Lunas: {$order->customer}",
        Status::Pending => 'Menunggu',
    };
}

echo labelOld(['status' => 'paid', 'customer' => 'Sari']), " | ", label(new Order('Sari', Status::Paid)), "\n";
echo labelOld(null), " | ", label(null), "\n";
echo label(new Order('Budi', Status::from('pending'))), "\n";
```
```output
Lunas: Sari | Lunas: Sari
Tidak dikenal | Tidak dikenal
Menunggu
```

<!-- quiz -->
1. Apa yang diberikan `final readonly class`?
   - [x] Class immutable yang tidak bisa diwarisi
   - [ ] Class tanpa property
   - [ ] Singleton
   > Ubah dengan membuat objek baru.
2. Apa hasil `$customer?->address?->city ?? "unknown"` ketika `$customer` bernilai null?
   - [x] "unknown", tanpa error
   - [ ] Melempar Error
   - [ ] Memberi 0
   > ?-> berhenti dengan null.
3. Penamaan mana yang dipakai PSR-12 untuk method?
   - [x] camelCase
   - [ ] snake_case
   - [ ] PascalCase
   > Class memakai PascalCase.
4. Mengapa enum lebih baik daripada string seperti "paid"?
   - [x] Salah ketik menjadi error dan match bisa memeriksa setiap case
   - [ ] Enum lebih cepat diketik
   - [ ] String sudah usang
   > Status::from() mengubah string input.
<!-- /quiz -->
