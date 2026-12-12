---
title: Exam: Idioms and style
---

<!-- quiz -->
1. What should the first statement of a modern PHP file usually be?
   - [x] `declare(strict_types=1);`
   - [ ] `error_reporting(0);`
   - [ ] `global $config;`
   > It turns type mismatches into errors.
2. How do you "change" a property of a readonly value object?
   - [x] Create a new object with the new value
   - [ ] Assign to it again
   - [ ] Use unset first
   > A with-method makes this convenient.
3. Which naming fits a PHP class constant?
   - [x] `MAX_ITEMS`
   - [ ] `maxItems`
   - [ ] `$MaxItems`
   > Methods use camelCase.
<!-- /quiz -->

<!-- task -->
## Refactor to idioms

The starter works but is written in an old style (index loops, a magic sentinel for the maximum, string concatenation). Rewrite `function summary(array $nums): string` with array functions and `sprintf`. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that are whole numbers, and print the summary.

```php starter
<?php
function summary(array $nums): string
{
    // your code here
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
**Theory.** The sentinel `-999999999999` is a bug waiting to happen: a list that really contains that number would print `-`. Checking `$nums === []` states the real condition, and `array_sum`, `max` and `count(array_filter(…))` each name what the old loop did. One `sprintf` replaces a chain of `.` and shows the output format in one place.

**Practice.** A trailing comma after the last argument is allowed, which keeps diffs small when arguments are added.
<!-- /task -->

<!-- task -->
## Orders with defaults

Define `final readonly class Order` with promoted constructor parameters and defaults: `string $item = "unknown"`, `int $qty = 1`, `bool $express = false`, `?string $note = null`, and a `__toString` returning `<qty>x <item>`, followed by ` (express)` when express is true, then ` - <note>` when a note is present. Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); collect the valid ones into an array of named arguments and create the order with `new Order(...$args)`. Unknown keys and bad values are ignored.

```php starter
<?php
final readonly class Order
{
    // your code here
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
**Theory.** Spreading an array with string keys (`new Order(...$args)`) passes **named arguments**, so every key that is missing keeps its default from the constructor. `readonly class` makes the order immutable once built. `filter_var` with `FILTER_NULL_ON_FAILURE` returns `null` for a bad value, so one `!== null` check drops bad numbers and booleans alike.

**Practice.** `__toString` keeps the display rule next to the data, so `echo new Order(...)` prints the line.
<!-- /task -->
