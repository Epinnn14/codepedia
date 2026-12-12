---
title: Exam: Interfaces, abstract classes and traits
---

<!-- quiz -->
1. What must a class do when it `implements` an interface?
   - [x] Define every method the interface declares
   - [ ] Nothing
   - [ ] Extend another class
   > A missing method is a fatal error.
2. What is a trait for?
   - [x] Sharing methods between classes that do not share a parent
   - [ ] Declaring types
   - [ ] Creating objects
   > use TraitName; copies it into the class.
3. How does PHP compare the strings "Ada" and "ada" with `<=>`?
   - [x] By byte value, so "ada" is larger
   - [ ] Case-insensitively, so they are equal
   - [ ] By length
   > Lower-case letters have larger codes.
<!-- /quiz -->

<!-- task -->
## Priced items

Write `interface Priced` with `price(): int` and `label(): string`, and a trait `PricedLine` with `line(): string` returning `<label>: <price>`. Implement them in `Food` (label is the name) and `Ticket` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them in an array, print each `line()`, then `total <sum>`.

```php starter
<?php
interface Priced
{
    // your code here
}

$items = [];
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line));
}
```

```php solution
<?php
interface Priced
{
    public function price(): int;
    public function label(): string;
}

trait PricedLine
{
    public function line(): string
    {
        return $this->label() . ": " . $this->price();
    }
}

final class Food implements Priced
{
    use PricedLine;

    public function __construct(private string $name, private int $cost) {}
    public function price(): int { return $this->cost; }
    public function label(): string { return $this->name; }
}

final class Ticket implements Priced
{
    use PricedLine;

    public function __construct(private string $event, private int $seats, private int $each) {}
    public function price(): int { return $this->seats * $this->each; }
    public function label(): string { return "{$this->event} x{$this->seats}"; }
}

$items = [];
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line));
    $items[] = $p[0] === "food"
        ? new Food($p[1], (int) $p[2])
        : new Ticket($p[1], (int) $p[2], (int) $p[3]);
}
foreach ($items as $item) {
    echo $item->line(), "\n";
}
echo "total ", array_sum(array_map(fn(Priced $i) => $i->price(), $items)), "\n";
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Theory.** The interface says what every item can do; `Food` and `Ticket` decide how. The trait supplies `line()` once, written only in terms of `label()` and `price()`, so both classes get the same formatting without a common parent class. Code that takes `Priced` works for any new kind of item.

**Practice.** The total maps every item to its price through the interface, so it never checks which class an item is.
<!-- /task -->

<!-- task -->
## Largest of any type

Write `function largest(array $items): mixed` returning the largest element compared with `<=>` (the first one on ties), or `null` for an empty array. The input has three lines: integers, then decimals, then words (any may be empty). Convert the first line with `intval` and the second with `floatval`, keep the words as strings, and print `largest: <value>` or `largest: none` for each line.

```php starter
<?php
/**
 * @template T
 * @param list<T> $items
 * @return T|null
 */
function largest(array $items): mixed
{
    // your code here
    return null;
}

function words(): array
{
    return preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
}
```

```php solution
<?php
/**
 * @template T
 * @param list<T> $items
 * @return T|null
 */
function largest(array $items): mixed
{
    $best = null;
    foreach ($items as $item) {
        if ($best === null || ($item <=> $best) > 0) {
            $best = $item;
        }
    }
    return $best;
}

function words(): array
{
    return preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
}

$lines = [array_map('intval', words()), array_map('floatval', words()), words()];
foreach ($lines as $items) {
    $best = largest($items);
    echo "largest: ", $best ?? "none", "\n";
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Theory.** PHP has no generics, so `largest` takes `mixed` and relies on `<=>`, which works for ints, floats and strings: two non-numeric strings are compared byte by byte, so `ada` is larger than `Ada`. The `@template T` doc comment tells PHPStan or Psalm that the result has the type of the elements. Using `> 0` keeps the first element on ties.

**Practice.** `$best ?? "none"` prints the fallback only for `null`, so a real `0` or `0.0` would still be printed.
<!-- /task -->
