---
title: Exam: Namespaces, files and Composer
---

<!-- quiz -->
1. Why use `require_once` for a file of class definitions?
   - [x] Loading it twice would declare the class twice, a fatal error
   - [ ] It is faster
   - [ ] It ignores errors
   > Composer's autoloader removes the need for it.
2. What does `use App\Billing\Invoice;` do?
   - [x] Lets the file refer to the class as Invoice
   - [ ] Loads the file
   - [ ] Creates an Invoice
   > Loading is the autoloader's job.
3. Which file records the exact installed package versions?
   - [x] composer.lock
   - [ ] composer.json
   - [ ] vendor/autoload.php
   > Commit both files.
<!-- /quiz -->

<!-- task -->
## Temperature module

In a namespace `Units`, write `final class Temperature` with public static methods `cToF`, `fToC` and `cToK` (all `float -> float`) and a private static helper `round1` used by all three to round to one decimal. Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.

```php starter
<?php
namespace Units {
    final class Temperature
    {
        // your code here
    }
}

namespace {
    while (($line = fgets(STDIN)) !== false) {
        [$value, $conversion] = explode(" ", trim($line));
    }
}
```

```php solution
<?php
namespace Units {
    final class Temperature
    {
        public static function cToF(float $c): float { return self::round1($c * 9 / 5 + 32); }
        public static function fToC(float $f): float { return self::round1(($f - 32) * 5 / 9); }
        public static function cToK(float $c): float { return self::round1($c + 273.15); }

        private static function round1(float $x): float
        {
            return round($x, 1);
        }
    }
}

namespace {
    use Units\Temperature;

    while (($line = fgets(STDIN)) !== false) {
        [$value, $conversion] = explode(" ", trim($line));
        $result = match ($conversion) {
            "C>F" => Temperature::cToF((float) $value),
            "F>C" => Temperature::fToC((float) $value),
            "C>K" => Temperature::cToK((float) $value),
            default => null,
        };
        echo $result === null ? "unsupported" : sprintf("%.1f", $result), "\n";
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Theory.** The namespace keeps `Temperature` from clashing with another library's class of the same name, and `use Units\Temperature;` shortens it. `public` methods are the module's interface; `private static round1` is a detail no caller can depend on. PHP's `round` rounds halves away from zero, the school rule.

**Practice.** One file with several namespaces needs the braced syntax; real projects put each namespace in its own file.
<!-- /task -->

<!-- task -->
## Inventory class

In a namespace `Store`, write `final class Inventory` with a private array of stock and public methods `add(string $item, int $qty): void`, `take(string $item, int $qty): bool` (false and no change if not enough) and `report(): string` (`item:qty` pairs joined by spaces, sorted by item, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.

```php starter
<?php
namespace Store {
    final class Inventory
    {
        // your code here
    }
}

namespace {
    $inventory = new Store\Inventory();
    while (($line = fgets(STDIN)) !== false) {
        [$command, $item, $qty] = explode(" ", trim($line));
    }
}
```

```php solution
<?php
namespace Store {
    final class Inventory
    {
        /** @var array<string, int> */
        private array $stock = [];

        public function add(string $item, int $qty): void
        {
            $this->stock[$item] = ($this->stock[$item] ?? 0) + $qty;
        }

        public function take(string $item, int $qty): bool
        {
            if (($this->stock[$item] ?? 0) < $qty) {
                return false;
            }
            $this->stock[$item] -= $qty;
            if ($this->stock[$item] === 0) {
                unset($this->stock[$item]);
            }
            return true;
        }

        public function report(): string
        {
            if ($this->stock === []) {
                return "empty";
            }
            $stock = $this->stock;
            ksort($stock, SORT_STRING);
            $pairs = [];
            foreach ($stock as $item => $qty) {
                $pairs[] = "$item:$qty";
            }
            return implode(" ", $pairs);
        }
    }
}

namespace {
    $inventory = new Store\Inventory();
    while (($line = fgets(STDIN)) !== false) {
        [$command, $item, $qty] = explode(" ", trim($line));
        if ($command === "add") {
            $inventory->add($item, (int) $qty);
        } elseif (!$inventory->take($item, (int) $qty)) {
            echo "no\n";
        }
    }
    echo $inventory->report(), "\n";
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Theory.** The stock array is `private`, so the only way to change it is through `add` and `take`, which keep the rule "never below zero". Removing an item when it reaches zero means `report` never has to filter. `report` sorts a **copy** (arrays are values), so reading the report does not reorder the stored stock.

**Practice.** `SORT_STRING` sorts keys as text even when an item name looks like a number.
<!-- /task -->
