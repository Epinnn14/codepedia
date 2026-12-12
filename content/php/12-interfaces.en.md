---
title: Interfaces, abstract classes and traits
level: intermediate
minutes: 30
summary: Interfaces as contracts, abstract classes, polymorphism through type declarations, traits for shared code, enums with methods, and generics through PHPDoc.
---

## Interfaces

An **interface** lists methods a class promises to have, without their bodies. A class `implements` one or more interfaces, and code that accepts the interface type works with every class that implements it: that is polymorphism. Built-in interfaces such as `Countable`, `Stringable` and `JsonSerializable` let your objects plug into `count()`, string conversion and `json_encode`.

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

## Abstract classes and traits

An **abstract class** can mix finished methods with `abstract` ones that subclasses must write; it cannot be instantiated. A class extends only one parent, so for code shared across unrelated classes PHP has **traits**: a `trait` holds methods and properties, and `use TraitName;` inside a class copies them in.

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

## Enums and generics

An `enum` is a closed set of values. A **backed** enum (`enum Status: string`) maps each case to a string or int, with `from()` and `tryFrom()` to convert back. Enums can have methods and implement interfaces. PHP has no generics in the language; tools such as PHPStan and Psalm read PHPDoc annotations like `@template T` and `@param list<T>` and check them before the code runs.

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
1. Can a PHP class implement several interfaces?
   - [x] Yes, but it can extend only one class
   - [ ] No
   - [ ] Only abstract classes
   > Traits share code across classes.
2. Can you write `new Item(...)` when `Item` is abstract?
   - [x] No, only its concrete subclasses
   - [ ] Yes
   - [ ] Only without arguments
   > Abstract methods have no body.
3. What does `Status::tryFrom("lost")` return for an unknown value?
   - [x] null
   - [ ] An exception
   - [ ] The first case
   > from() would throw a ValueError.
4. Who checks `@template T` annotations?
   - [x] Static analysers like PHPStan and Psalm
   - [ ] PHP itself at run time
   - [ ] Nobody
   > PHP ignores doc comments.
<!-- /quiz -->
