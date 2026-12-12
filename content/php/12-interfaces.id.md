---
title: Interface, class abstrak, dan trait
level: intermediate
minutes: 30
summary: Interface sebagai kontrak, class abstrak, polimorfisme lewat deklarasi tipe, trait untuk kode bersama, enum dengan method, dan generik lewat PHPDoc.
---

## Interface

**Interface** mendaftar method yang dijanjikan sebuah class, tanpa isinya. Class meng-`implements` satu interface atau lebih, dan kode yang menerima tipe interface itu bekerja dengan setiap class yang mengimplementasikannya: itulah polimorfisme. Interface bawaan seperti `Countable`, `Stringable`, dan `JsonSerializable` membuat objekmu bisa dipakai dengan `count()`, konversi ke string, dan `json_encode`.

```php run
<?php
declare(strict_types=1);

interface Shape
{
    public function area(): float;
    public function name(): string;
}

final class Circle implements Shape
{
    public function __construct(private float $r) {}
    public function area(): float { return M_PI * $this->r ** 2; }
    public function name(): string { return "circle"; }
}

final class Rect implements Shape
{
    public function __construct(private float $w, private float $h) {}
    public function area(): float { return $this->w * $this->h; }
    public function name(): string { return "rect"; }
}

function totalArea(Shape ...$shapes): float
{
    return array_sum(array_map(fn(Shape $s) => $s->area(), $shapes));
}

$shapes = [new Circle(1), new Rect(2, 3)];
foreach ($shapes as $s) {
    printf("%s %.2f\n", $s->name(), $s->area());
}
printf("total %.2f\n", totalArea(...$shapes));
```
```output
circle 3.14
rect 6.00
total 9.14
```

## Class abstrak dan trait

**Class abstrak** bisa mencampur method yang sudah jadi dengan method `abstract` yang wajib ditulis subclass; class abstrak tidak bisa dibuat objeknya. Sebuah class hanya bisa mewarisi satu induk, jadi untuk kode yang dipakai bersama oleh class-class yang tidak berhubungan, PHP punya **trait**: `trait` berisi method dan property, dan `use NamaTrait;` di dalam class menyalinnya ke sana.

```php run
<?php
trait HasTimestamps
{
    private array $log = [];

    public function touch(string $event): void
    {
        $this->log[] = $event;
    }

    public function history(): string
    {
        return implode(" > ", $this->log);
    }
}

abstract class Item implements JsonSerializable
{
    use HasTimestamps;

    public function __construct(protected string $label) {}

    abstract public function price(): int;

    public function line(): string
    {
        return "{$this->label}: " . $this->price();
    }

    public function jsonSerialize(): array
    {
        return ['label' => $this->label, 'price' => $this->price()];
    }
}

final class Food extends Item
{
    public function __construct(string $label, private int $cost) { parent::__construct($label); }
    public function price(): int { return $this->cost; }
}

final class Ticket extends Item
{
    public function __construct(string $event, private int $seats, private int $each) { parent::__construct("$event x$seats"); }
    public function price(): int { return $this->seats * $this->each; }
}

$items = [new Food("nasi", 15000), new Ticket("concert", 2, 250000)];
foreach ($items as $item) {
    echo $item->line(), "\n";
}
$items[0]->touch("created");
$items[0]->touch("paid");
echo $items[0]->history(), "\n", json_encode($items), "\n";
```
```output
nasi: 15000
concert x2: 500000
created > paid
[{"label":"nasi","price":15000},{"label":"concert x2","price":500000}]
```

## Enum dan generik

`enum` adalah himpunan nilai yang tertutup. Enum **ber-backing** (`enum Status: string`) memetakan setiap case ke string atau int, dengan `from()` dan `tryFrom()` untuk mengubah kembali. Enum bisa punya method dan mengimplementasikan interface. PHP tidak punya generik di bahasanya; perkakas seperti PHPStan dan Psalm membaca anotasi PHPDoc seperti `@template T` dan `@param list<T>` lalu memeriksanya sebelum kode berjalan.

```php run
<?php
enum Status: string
{
    case Paid = 'paid';
    case Pending = 'pending';
    case Cancelled = 'cancelled';

    public function label(): string
    {
        return match ($this) {
            Status::Paid => 'Lunas',
            Status::Pending => 'Menunggu',
            Status::Cancelled => 'Batal',
        };
    }
}

/**
 * @template T
 * @param list<T> $items
 * @param callable(T): int $key
 * @return T|null
 */
function maxBy(array $items, callable $key): mixed
{
    $best = null;
    foreach ($items as $item) {
        if ($best === null || $key($item) > $key($best)) {
            $best = $item;
        }
    }
    return $best;
}

$s = Status::from('paid');
echo $s->name, " ", $s->value, " ", $s->label(), "\n";
var_dump(Status::tryFrom('lost'));
echo implode(",", array_map(fn(Status $c) => $c->value, Status::cases())), "\n";
echo maxBy(["kiwi", "banana", "fig"], strlen(...)), "\n";
```
```output
Paid paid Lunas
NULL
paid,pending,cancelled
banana
```

<!-- quiz -->
1. Bisakah class PHP mengimplementasikan beberapa interface?
   - [x] Ya, tetapi ia hanya bisa mewarisi satu class
   - [ ] Tidak
   - [ ] Hanya class abstrak
   > Trait berbagi kode antar class.
2. Bisakah menulis `new Item(...)` ketika `Item` abstrak?
   - [x] Tidak, hanya subclass konkretnya
   - [ ] Ya
   - [ ] Hanya tanpa argumen
   > Method abstrak tidak punya isi.
3. Apa yang dikembalikan `Status::tryFrom("lost")` untuk nilai yang tidak dikenal?
   - [x] null
   - [ ] Exception
   - [ ] Case pertama
   > from() akan melempar ValueError.
4. Siapa yang memeriksa anotasi `@template T`?
   - [x] Penganalisis statis seperti PHPStan dan Psalm
   - [ ] PHP sendiri saat berjalan
   - [ ] Tidak ada
   > PHP mengabaikan komentar dokumentasi.
<!-- /quiz -->
