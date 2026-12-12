---
title: Exam: Classes and objects
---

<!-- quiz -->
1. Where can a `private` property be read?
   - [x] Only inside its own class
   - [ ] In subclasses too
   - [ ] Everywhere
   > protected also allows subclasses.
2. What does `$a == $b` compare for two objects?
   - [x] Their class and property values
   - [ ] Whether they are the same instance
   - [ ] Nothing
   > === checks for the same instance.
3. What does `self::$count` refer to?
   - [x] A static property of the current class
   - [ ] A property of $this
   - [ ] A global variable
   > Static members belong to the class.
<!-- /quiz -->

<!-- task -->
## Bank account

Write `class Account` with a readonly public `owner` set by the constructor, a private `balance` starting at 0, `deposit(int $amount): void`, `withdraw(int $amount): bool` (returns false and changes nothing when funds are short) and `balance(): int`. The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.

```php starter
<?php
class Account
{
    // your code here
    public function __construct(public readonly string $owner)
    {
    }
}

$account = new Account(readline());
while (($line = fgets(STDIN)) !== false) {
    [$command, $amount] = explode(" ", trim($line));
}
```

```php solution
<?php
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

$account = new Account(readline());
while (($line = fgets(STDIN)) !== false) {
    [$command, $amount] = explode(" ", trim($line));
    $ok = true;
    if ($command === "deposit") {
        $account->deposit((int) $amount);
    } else {
        $ok = $account->withdraw((int) $amount);
    }
    echo $ok ? "ok {$account->balance()}" : "error: insufficient funds ({$account->balance()})", "\n";
}
echo "{$account->owner}: {$account->balance()}\n";
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Theory.** `private int $balance` can only be changed by the class's own methods, so the only way to lower it is `withdraw`, which refuses to go below zero: no caller can break that rule. `public readonly string $owner` can be read by anyone but set only once, by constructor promotion.

**Practice.** Returning `bool` from `withdraw` lets the caller decide what to print; the class does not echo anything itself.
<!-- /task -->

<!-- task -->
## Money type

Write `final class Money` holding rupiah in a readonly `int $amount`, with `plus(Money $o): Money`, `times(int $n): Money`, `compare(Money $o): int` (using `<=>`) and `__toString()` returning `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.

```php starter
<?php
final class Money
{
    public function __construct(public readonly int $amount)
    {
    }
    // your code here
}

$lines = [];
while (($line = fgets(STDIN)) !== false) {
    [$price, $qty] = array_map('intval', explode(" ", trim($line)));
}
```

```php solution
<?php
final class Money
{
    public function __construct(public readonly int $amount)
    {
    }

    public function plus(Money $o): Money
    {
        return new Money($this->amount + $o->amount);
    }

    public function times(int $n): Money
    {
        return new Money($this->amount * $n);
    }

    public function compare(Money $o): int
    {
        return $this->amount <=> $o->amount;
    }

    public function __toString(): string
    {
        return "Rp" . number_format($this->amount, 0, ",", ".");
    }
}

$lines = [];
while (($line = fgets(STDIN)) !== false) {
    [$price, $qty] = array_map('intval', explode(" ", trim($line)));
    $unit = new Money($price);
    $total = $unit->times($qty);
    $lines[] = $total;
    echo "$qty x $unit = $total\n";
}
$sum = array_reduce($lines, fn(Money $carry, Money $m) => $carry->plus($m), new Money(0));
$max = array_reduce($lines, fn(?Money $best, Money $m) => $best === null || $m->compare($best) > 0 ? $m : $best);
echo "total $sum\n";
echo "max $max\n";
```

```tests
in:
12500 3
5000 2
out:
3 x Rp12.500 = Rp37.500
2 x Rp5.000 = Rp10.000
total Rp47.500
max Rp37.500
---
in:
1250000 1
out:
1 x Rp1.250.000 = Rp1.250.000
total Rp1.250.000
max Rp1.250.000
---
in:
999 1
1 1000
out:
1 x Rp999 = Rp999
1000 x Rp1 = Rp1.000
total Rp1.999
max Rp1.000
```

<!-- explain -->
**Theory.** `Money` is immutable: `plus` and `times` return new objects, so a value can be shared safely. `__toString` is what string interpolation calls, which is why `"$qty x $unit = $total"` prints formatted money. `number_format($amount, 0, ",", ".")` sets no decimals, `,` as the decimal point and `.` between thousands.

**Practice.** `array_reduce` with `plus` sums the lines, and a second reduce with `compare` finds the largest without sorting.
<!-- /task -->
