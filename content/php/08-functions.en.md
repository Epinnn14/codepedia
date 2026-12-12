---
title: Functions
level: beginner
minutes: 25
summary: Declaring functions with types, default and named arguments, nullable and union types, variadics, passing by value and by reference, static variables, and recursion.
---

## Declaring functions

`function name(Type $param): ReturnType { … }` declares a function; types are optional but make mistakes visible early. Parameters can have defaults, and since PHP 8 callers can pass **named arguments** (`greet(name: "Sari")`), skipping optional ones. `?string` means "string or null", `int|float` is a union type, `void` means no return value, and `...$values` collects any number of arguments into an array.

```php run
<?php
declare(strict_types=1);

function greet(string $name, string $greeting = "Hello", ?string $title = null): string
{
    $who = $title === null ? $name : "$title $name";
    return "$greeting, $who!";
}

function average(int|float ...$values): float
{
    return count($values) === 0 ? 0.0 : array_sum($values) / count($values);
}

echo greet("Sari"), "\n";
echo greet("Budi", title: "Pak"), "\n";
echo greet(greeting: "Hi", name: "Cici"), "\n";
echo average(3, 9, 4), " ", average(), " ", average(...[1, 2.5]), "\n";
```
```output
Hello, Sari!
Hello, Pak Budi!
Hi, Cici!
5.3333333333333 0 1.75
```

`...` also works the other way round: `average(...$array)` spreads an array into separate arguments.

## By value and by reference

Arguments are passed **by value**: the function gets a copy, and arrays are copied too (lazily, only when changed). An `&` before the parameter passes **by reference**, so the function changes the caller's variable. Objects behave differently because a variable holds a handle to the object (lesson 17). Prefer returning a new value; reach for `&` when a built-in function does (`sort`, `preg_match`).

<!-- diagram: call-stack -->

```php run
<?php
function addItemCopy(array $cart, string $item): array
{
    $cart[] = $item;
    return $cart;
}

function addItemInPlace(array &$cart, string $item): void
{
    $cart[] = $item;
}

$cart = ["rice"];
$newCart = addItemCopy($cart, "tea");
echo count($cart), " ", count($newCart), "\n";
addItemInPlace($cart, "eggs");
echo implode(",", $cart), "\n";

function nextTicket(): int
{
    static $counter = 0; // keeps its value between calls
    return ++$counter;
}
echo nextTicket(), nextTicket(), nextTicket(), "\n";
```
```output
1 2
rice,eggs
123
```

## Recursion

A function can call itself; each call gets its own local variables on the call stack. Every recursive function needs a base case that stops it. PHP has no tail-call optimisation and a limited stack, so for long chains a loop is safer.

```php run
<?php
function factorial(int $n): int
{
    return $n <= 1 ? 1 : $n * factorial($n - 1);
}

function countDown(int $n): string
{
    if ($n === 0) {
        return "liftoff";
    }
    return "$n " . countDown($n - 1);
}

function sumDigits(int $n): int
{
    return $n < 10 ? $n : $n % 10 + sumDigits(intdiv($n, 10));
}

echo factorial(5), " ", factorial(20), "\n";
echo countDown(3), "\n";
echo sumDigits(98765), "\n";
```
```output
120 2432902008176640000
3 2 1 liftoff
35
```

<!-- quiz -->
1. How do you call `greet(string $name, string $greeting = "Hi")` with only the greeting named?
   - [x] `greet("Sari", greeting: "Halo")`
   - [ ] `greet(greeting = "Halo", "Sari")`
   - [ ] `greet($greeting: "Halo")`
   > Named arguments use the parameter name without $.
2. A function receives an array and appends to it. Does the caller see the change?
   - [x] No, unless the parameter is declared with &
   - [ ] Yes, always
   - [ ] Only for associative arrays
   > Arrays are passed by value.
3. What does `?int` mean as a parameter type?
   - [x] int or null
   - [ ] Any type
   - [ ] An optional parameter
   > A default value is what makes a parameter optional.
4. What does a `static` variable inside a function do?
   - [x] Keeps its value between calls
   - [ ] Makes it a constant
   - [ ] Shares it with all functions
   > It is initialised once.
<!-- /quiz -->
