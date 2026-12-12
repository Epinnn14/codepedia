---
title: Functional programming
level: advanced
minutes: 25
summary: Closures and arrow functions, callables and first-class callable syntax, array_map, array_filter and array_reduce, composing functions, generators for lazy pipelines, and pure functions.
---

## Functions as values

In PHP a function can be stored in a variable, passed as an argument and returned. An **arrow function** `fn($x) => $x * 2` is a one-expression closure that captures outer variables automatically; `function ($x) use ($rate) { … }` is the longer form. `strlen(...)` (first-class callable syntax) turns an existing function or method into a `Closure`. Parameters typed `callable` accept all of these.

```php run
<?php
$square = fn(int $x): int => $x * $x;
$rate = 0.11;
$withTax = fn(int $price): float => $price * (1 + $rate);
$upper = strtoupper(...);

function applyTwice(callable $f, mixed $x): mixed
{
    return $f($f($x));
}

function multiplier(int $factor): Closure
{
    return fn(int $x) => $x * $factor;
}

$triple = multiplier(3);
echo $square(5), " ", $withTax(10000), " ", $upper("halo"), "\n";
echo applyTwice($square, 3), " ", applyTwice($triple, 2), " ", applyTwice(fn($s) => "[$s]", "x"), "\n";
```
```output
25 11100 HALO
81 18 [[x]]
```

`multiplier(3)` returns a closure that remembers `$factor = 3`: each call to `multiplier` creates a new, independent function.

## map, filter, reduce

`array_map($fn, $array)` transforms each element, `array_filter($array, $fn)` keeps the elements for which `$fn` returns true (with their keys), and `array_reduce($array, $fn, $initial)` folds everything into one value. Together they describe *what* happens to the data. A plain `foreach` is still fine when it is clearer.

<!-- diagram: pipeline -->

```php run
<?php
$orders = [
    ["customer" => "ana", "amount" => 50000, "status" => "paid"],
    ["customer" => "budi", "amount" => 20000, "status" => "cancelled"],
    ["customer" => "ana", "amount" => 75000, "status" => "paid"],
    ["customer" => "cici", "amount" => 30000, "status" => "paid"],
];

$paid = array_filter($orders, fn($o) => $o["status"] === "paid");
$amounts = array_map(fn($o) => $o["amount"], $paid);
$total = array_reduce($amounts, fn($sum, $a) => $sum + $a, 0);
$customers = array_values(array_unique(array_column($paid, "customer")));
$biggest = array_reduce($paid, fn($best, $o) => $best === null || $o["amount"] > $best["amount"] ? $o : $best);

echo "paid total $total\n";
echo "customers ", implode(",", $customers), "\n";
echo "largest {$biggest['customer']} {$biggest['amount']}\n";
```
```output
paid total 155000
customers ana,cici
largest ana 75000
```

`array_column` picks one field from every row, a common shortcut for `array_map` over records.

## Generators: lazy pipelines

A function containing `yield` is a **generator**: calling it returns an object that produces values one at a time, only when asked. A pipeline of generators processes a huge file or an endless sequence without holding everything in memory, because each value flows through all the steps before the next one is read.

```php run
<?php
function naturals(): Generator
{
    $n = 1;
    while (true) {
        yield $n++;
    }
}

function mapG(callable $f, iterable $xs): Generator
{
    foreach ($xs as $x) {
        yield $f($x);
    }
}

function filterG(callable $keep, iterable $xs): Generator
{
    foreach ($xs as $x) {
        if ($keep($x)) {
            yield $x;
        }
    }
}

function take(int $n, iterable $xs): array
{
    $out = [];
    foreach ($xs as $x) {
        if (count($out) === $n) {
            break;
        }
        $out[] = $x;
    }
    return $out;
}

$evenSquares = filterG(fn($n) => $n % 2 === 0, mapG(fn($n) => $n * $n, naturals()));
echo implode(" ", take(5, $evenSquares)), "\n";
```
```output
4 16 36 64 100
```

`naturals()` never ends, yet the program finishes: `take` stops asking after five values, so only the first ten numbers are ever produced.

<!-- quiz -->
1. What does `fn($x) => $x + $y` capture?
   - [x] $y by value, automatically
   - [ ] Nothing
   - [ ] $y by reference
   > A long closure needs use ($y).
2. What does `array_reduce([1, 2, 3], fn($c, $x) => $c + $x, 0)` return?
   - [x] 6
   - [ ] [1, 3, 6]
   - [ ] 0
   > The callback receives the carry and the item.
3. What does `strlen(...)` create?
   - [x] A Closure for strlen
   - [ ] A call with no arguments
   - [ ] A syntax error
   > This is first-class callable syntax.
4. When does a generator compute its values?
   - [x] One at a time, when the consumer asks for the next one
   - [ ] All at once when called
   - [ ] Never
   > That is why infinite generators work.
<!-- /quiz -->
