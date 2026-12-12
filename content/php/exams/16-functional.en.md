---
title: Exam: Functional programming
---

<!-- quiz -->
1. What does `array_map(fn($x) => $x * 2, [1, 2])` return?
   - [x] [2, 4]
   - [ ] 6
   - [ ] [1, 2, 1, 2]
   > array_reduce would fold to one value.
2. What does `array_column($rows, "name")` do?
   - [x] Collects the name field of every row
   - [ ] Sorts by name
   - [ ] Removes the name field
   > A shortcut for a map over records.
3. What does a function return when it contains `yield`?
   - [x] A Generator object
   - [ ] An array
   - [ ] null
   > Values are produced on demand.
<!-- /quiz -->

<!-- task -->
## Order pipeline

Each line is `customer amount status`. Using `array_filter`, `array_map`, `array_reduce` and `array_column` (no hand-written loops over the orders after reading them), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.

```php starter
<?php
$lines = preg_split('/\R/', trim(stream_get_contents(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
$orders = array_map(function (string $line): array {
    [$customer, $amount, $status] = explode(" ", $line);
    return ["customer" => $customer, "amount" => (int) $amount, "status" => $status];
}, $lines);
// your code here
```

```php solution
<?php
$lines = preg_split('/\R/', trim(stream_get_contents(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
$orders = array_map(function (string $line): array {
    [$customer, $amount, $status] = explode(" ", $line);
    return ["customer" => $customer, "amount" => (int) $amount, "status" => $status];
}, $lines);

$paid = array_values(array_filter($orders, fn($o) => $o["status"] === "paid"));
$cancelled = count(array_filter($orders, fn($o) => $o["status"] === "cancelled"));
$total = array_sum(array_column($paid, "amount"));
$largest = array_reduce($paid, fn($best, $o) => $best === null || $o["amount"] > $best["amount"] ? $o : $best);
$names = array_unique(array_column($paid, "customer"));
sort($names);

echo "paid total $total\n";
echo "cancelled $cancelled\n";
echo $largest === null ? "largest none" : "largest {$largest['customer']} {$largest['amount']}", "\n";
echo "customers ", $names === [] ? "none" : implode(",", $names), "\n";
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Theory.** Each function names one step: `array_filter` selects, `array_column` extracts a field, `array_sum` and `array_reduce` fold to one value, `array_unique` removes duplicates. `array_reduce` without an initial value starts from `null`, so the callback treats `null` as "nothing yet"; the strict `>` keeps the first order on ties.

**Practice.** `preg_split('/\R/', …)` splits the whole input into lines in one call; `\R` matches any kind of line break.
<!-- /task -->

<!-- task -->
## Function composer

The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build an array of `[name, closure]` pairs from the valid steps (closures capturing N), printing `skip <step>` for unknown or malformed steps, which are left out. Then apply the closures in order, printing `<step> -> <value>` after each, and finally `result <value>`.

```php starter
<?php
$x = (int) readline();
$steps = preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
$pipeline = [];
// your code here
echo "result $x\n";
```

```php solution
<?php
function build(string $step): ?Closure
{
    $parts = explode(":", $step);
    if (count($parts) === 1) {
        return match ($step) {
            "neg" => fn(int $v) => -$v,
            "sq" => fn(int $v) => $v * $v,
            default => null,
        };
    }
    $n = filter_var($parts[1], FILTER_VALIDATE_INT);
    if (count($parts) !== 2 || $n === false) {
        return null;
    }
    return match ($parts[0]) {
        "add" => fn(int $v) => $v + $n,
        "mul" => fn(int $v) => $v * $n,
        default => null,
    };
}

$x = (int) readline();
$steps = preg_split('/\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
$pipeline = [];
foreach ($steps as $step) {
    $fn = build($step);
    if ($fn === null) {
        echo "skip $step\n";
    } else {
        $pipeline[] = [$step, $fn];
    }
}
foreach ($pipeline as [$name, $fn]) {
    $x = $fn($x);
    echo "$name -> $x\n";
}
echo "result $x\n";
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Theory.** An arrow function captures outer variables by value when it is created, so `fn(int $v) => $v + $n` remembers its own `$n` after `build` returns. Returning `null` for an invalid step keeps parsing in one place, and the `?Closure` return type documents that. Functions stored in an array are called like any other: `$fn($x)`.

**Practice.** Keeping the step name next to the closure lets the second loop print what it applies.
<!-- /task -->
