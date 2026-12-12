---
title: Idioms and style
level: advanced
minutes: 25
summary: strict_types and typed code, constructor promotion and readonly value objects, match, nullsafe ?->, named arguments, enums instead of magic strings, PSR-12 naming, and tools like php-cs-fixer and PHPStan.
---

## Modern PHP in a few rules

- Start every file with `declare(strict_types=1);` and type every parameter, return value and property.
- Use small immutable **value objects** (`final readonly class`) instead of loose arrays for data with meaning.
- Prefer `match` to `switch`, `===` to `==`, and enums to magic strings.
- Use `?->` and `??` for missing values instead of nested `if`s.
- Name arguments when a call would otherwise be a row of unexplained values.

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

`readonly class` makes every property readonly, so "changing" a coffee means building a new one; the `with` method keeps that convenient. Named arguments let `new Coffee(extraShot: true)` skip the size.

## Naming and tools

- PSR-12 and PER coding style: classes in `PascalCase`, methods and variables in `camelCase`, constants in `UPPER_CASE`, one class per file, 4-space indentation, braces on their own line for classes and methods.
- Let **php-cs-fixer** or **PHP_CodeSniffer** format the code, and **PHPStan** or **Psalm** check it, in CI.
- Small functions with typed inputs and outputs, no hidden global state, early returns instead of deep nesting.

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
1. What does `final readonly class` give you?
   - [x] An immutable class that cannot be extended
   - [ ] A class with no properties
   - [ ] A singleton
   > Change it by creating a new object.
2. What does `$customer?->address?->city ?? "unknown"` give when `$customer` is null?
   - [x] "unknown", without an error
   - [ ] Throws an Error
   - [ ] Gives 0
   > ?-> short-circuits to null.
3. Which naming does PSR-12 use for methods?
   - [x] camelCase
   - [ ] snake_case
   - [ ] PascalCase
   > Classes use PascalCase.
4. Why prefer an enum over strings like "paid"?
   - [x] Typos become errors and match can check every case
   - [ ] Enums are faster to type
   - [ ] Strings are deprecated
   > Status::from() converts input strings.
<!-- /quiz -->
