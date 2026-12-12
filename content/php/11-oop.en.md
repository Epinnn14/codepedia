---
title: Classes and objects
level: intermediate
minutes: 30
summary: Classes with properties and methods, constructor promotion, visibility, readonly properties, static members and class constants, inheritance with parent::, and __toString.
---

## Classes and objects

A class bundles data (**properties**) with the code that works on it (**methods**). `new Account("Sari")` creates an object and runs `__construct`. Inside a method, `$this` is the current object and `->` reaches its members. **Constructor promotion** (`public function __construct(private string $owner)`) declares and assigns a property in one place. `private` members are only reachable inside the class, `protected` also in subclasses, `public` everywhere.

<!-- diagram: class-instances -->

```php run
<?php
declare(strict_types=1);

class Account
{
    private int $balance = 0;

    public function __construct(public readonly string $owner)
    {
    }

    public function deposit(int $amount): void
    {
        $this->balance += $amount;
    }

    public function withdraw(int $amount): bool
    {
        if ($amount > $this->balance) {
            return false;
        }
        $this->balance -= $amount;
        return true;
    }

    public function balance(): int
    {
        return $this->balance;
    }
}

$acc = new Account("Sari");
$acc->deposit(100);
var_dump($acc->withdraw(30), $acc->withdraw(500));
echo "{$acc->owner}: {$acc->balance()}\n";
$acc->owner = "Budi";
```
```output
bool(true)
bool(false)
Sari: 70
Fatal error:  Uncaught Error: Cannot modify readonly property Account::$owner in index.php:36
Stack trace:
#0 {main}
  thrown in index.php on line 36
```

`readonly` properties can be set once, in the constructor, and never again; the last line throws an `Error`. `$balance` is `private`, so the only way to change it is through `deposit` and `withdraw`, which protect the rule "never below zero".

## Static members, constants and __toString

`static` properties and methods belong to the class, not to an object, and are reached with `::` (`self::` inside the class). Class constants (`const RATE = 0.11;`) are fixed values. The magic method `__toString` decides how an object looks when used as a string, for example in `echo`.

```php run
<?php
final class Money
{
    public const CURRENCY = "Rp";
    private static int $created = 0;

    public function __construct(public readonly int $amount)
    {
        self::$created++;
    }

    public function plus(Money $other): Money
    {
        return new Money($this->amount + $other->amount);
    }

    public static function created(): int
    {
        return self::$created;
    }

    public function __toString(): string
    {
        return self::CURRENCY . number_format($this->amount, 0, ",", ".");
    }
}

$total = (new Money(12500))->plus(new Money(1250000));
echo $total, "\n";
echo Money::created(), " objects, currency ", Money::CURRENCY, "\n";
```
```output
Rp1.262.500
3 objects, currency Rp
```

`Money` is **immutable**: `plus` returns a new object instead of changing `$this`, so a `Money` value can be shared safely. `final` stops other classes from extending it.

## Inheritance

`class Savings extends Account` inherits every public and protected member and can add or **override** methods. `parent::method()` calls the version from the parent class, which is how an override extends behaviour instead of copying it. `instanceof` checks the class of an object, including parents.

```php run
<?php
class Animal
{
    public function __construct(protected string $name)
    {
    }

    public function describe(): string
    {
        return "{$this->name} makes {$this->sound()}";
    }

    protected function sound(): string
    {
        return "a sound";
    }
}

class Cat extends Animal
{
    protected function sound(): string
    {
        return "meow";
    }
}

class Kitten extends Cat
{
    public function describe(): string
    {
        return parent::describe() . " (softly)";
    }
}

foreach ([new Animal("Ox"), new Cat("Tom"), new Kitten("Mimi")] as $a) {
    echo $a->describe(), "\n";
}
var_dump(new Kitten("x") instanceof Animal);
```
```output
Ox makes a sound
Tom makes meow
Mimi makes meow (softly)
bool(true)
```

<!-- quiz -->
1. What does constructor promotion `__construct(private int $x)` do?
   - [x] Declares a private property $x and assigns the argument to it
   - [ ] Only declares a parameter
   - [ ] Makes $x static
   > It saves writing the property and the assignment.
2. When can a `readonly` property be assigned?
   - [x] Once, from inside the class (usually the constructor)
   - [ ] Anytime
   - [ ] Never
   > A second assignment throws an Error.
3. How do you call the parent class's version of an overridden method?
   - [x] `parent::method()`
   - [ ] `super.method()`
   - [ ] `$this->parent()`
   > self:: refers to the current class.
4. What does `__toString` control?
   - [x] How the object looks when used as a string
   - [ ] How it is compared
   - [ ] How it is copied
   > echo $obj calls it.
<!-- /quiz -->
