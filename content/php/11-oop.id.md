---
title: Class dan objek
level: intermediate
minutes: 30
summary: Class dengan property dan method, constructor promotion, visibilitas, property readonly, member static dan konstanta class, pewarisan dengan parent::, dan __toString.
---

## Class dan objek

Class membungkus data (**property**) bersama kode yang mengolahnya (**method**). `new Account("Sari")` membuat objek dan menjalankan `__construct`. Di dalam method, `$this` adalah objek saat ini dan `->` menjangkau member-nya. **Constructor promotion** (`public function __construct(private string $owner)`) mendeklarasikan dan mengisi property di satu tempat. Member `private` hanya bisa dijangkau di dalam class, `protected` juga di subclass, `public` di mana saja.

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

Property `readonly` bisa diatur sekali, di constructor, dan tidak pernah lagi; baris terakhir melempar `Error`. `$balance` bersifat `private`, jadi satu-satunya cara mengubahnya adalah lewat `deposit` dan `withdraw`, yang menjaga aturan "tidak pernah di bawah nol".

## Member static, konstanta, dan __toString

Property dan method `static` milik class, bukan milik objek, dan dijangkau dengan `::` (`self::` di dalam class). Konstanta class (`const RATE = 0.11;`) adalah nilai tetap. Method ajaib `__toString` menentukan bagaimana objek tampil ketika dipakai sebagai string, misalnya di `echo`.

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

`Money` bersifat **immutable**: `plus` mengembalikan objek baru alih-alih mengubah `$this`, sehingga nilai `Money` aman dibagikan. `final` mencegah class lain mewarisinya.

## Pewarisan

`class Savings extends Account` mewarisi setiap member public dan protected dan bisa menambah atau **meng-override** method. `parent::method()` memanggil versi dari class induk, begitulah override memperluas perilaku alih-alih menyalinnya. `instanceof` memeriksa class sebuah objek, termasuk induknya.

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
1. Apa yang dilakukan constructor promotion `__construct(private int $x)`?
   - [x] Mendeklarasikan property privat $x dan mengisinya dengan argumen
   - [ ] Hanya mendeklarasikan parameter
   - [ ] Membuat $x static
   > Ia menghemat penulisan property dan pengisiannya.
2. Kapan property `readonly` bisa diisi?
   - [x] Sekali, dari dalam class (biasanya constructor)
   - [ ] Kapan saja
   - [ ] Tidak pernah
   > Pengisian kedua melempar Error.
3. Bagaimana memanggil versi class induk dari method yang di-override?
   - [x] `parent::method()`
   - [ ] `super.method()`
   - [ ] `$this->parent()`
   > self:: merujuk ke class saat ini.
4. Apa yang dikendalikan `__toString`?
   - [x] Bagaimana objek tampil ketika dipakai sebagai string
   - [ ] Bagaimana ia dibandingkan
   - [ ] Bagaimana ia disalin
   > echo $obj memanggilnya.
<!-- /quiz -->
