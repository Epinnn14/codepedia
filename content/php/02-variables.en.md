---
title: Variables and types
level: beginner
minutes: 20
summary: Variables with $, the scalar types int, float, string and bool, null, var_dump and get_debug_type, constants, type juggling, and strict_types.
---

## Variables

A variable is created by assigning to it: `$count = 3;`. Names start with `$` and are case-sensitive (`$name` and `$Name` are different). PHP is **dynamically typed**: the value has a type, the variable does not, so the same variable can hold a number now and a string later. `var_dump` shows a value with its type, which is the quickest way to see what you really have.

```php run
<?php
$count = 3;
$price = 12500.50;
$name = "Sari";
$active = true;
$nothing = null;
var_dump($count, $price, $name, $active, $nothing);
echo get_debug_type($count), " ", get_debug_type($price), "\n";

$count = "three"; // allowed: the variable now holds a string
echo get_debug_type($count), "\n";
$big = PHP_INT_MAX;
var_dump($big, $big + 1); // past the largest int, PHP switches to float
```
```output
int(3)
float(12500.5)
string(4) "Sari"
bool(true)
NULL
int float
string
int(9223372036854775807)
float(9.223372036854776E+18)
```

PHP has four scalar types: `int` (64-bit on modern systems), `float` (a double-precision number), `string` and `bool`, plus `null` for "no value". Arrays and objects come in later lessons. When an `int` would overflow, PHP silently turns it into a `float`, which loses precision for very large numbers.

## Constants

`const NAME = value;` declares a constant at the top level or inside a class; `define('NAME', value)` does the same at run time. Constants have no `$` and cannot be reassigned. PHP also ships many, such as `PHP_INT_MAX`, `PHP_EOL` and `M_PI`.

```php run
<?php
const TAX_RATE = 0.11;
const SHOP = "Warung Sari";
define('MAX_ITEMS', 50);

$subtotal = 40000;
$tax = $subtotal * TAX_RATE;
echo SHOP, ": tax ", $tax, ", limit ", MAX_ITEMS, PHP_EOL;
echo "pi is about ", round(M_PI, 4), PHP_EOL;
```
```output
Warung Sari: tax 4400, limit 50
pi is about 3.1416
```

## Type juggling and strict types

PHP converts values automatically when an operation needs another type: `"5" + 3` is `8`, `"5" . 3` is `"53"`, and in a condition `0`, `""`, `"0"`, `[]` and `null` count as `false`. Explicit casts such as `(int)` and `(string)` make the conversion visible. Functions can declare parameter and return types; by default PHP converts arguments to fit them, but `declare(strict_types=1);` as the first statement of a file makes a wrong type an error instead.

```php run
<?php
var_dump("5" + 3, "5" . 3, (int) "42abc", (int) 7.9, (string) 3.0, (bool) "0", (bool) "false");
$qty = "3";
if ($qty) {
    echo "a non-empty string is truthy\n";
}
echo intdiv(7, 2), " ", 7 / 2, "\n";
```
```output
int(8)
string(2) "53"
int(42)
int(7)
string(1) "3"
bool(false)
bool(true)
a non-empty string is truthy
3 3.5
```

```php run
<?php
declare(strict_types=1);

function total(int $price, int $qty): int
{
    return $price * $qty;
}

echo total(12500, 3), "\n";
echo total(12500, "3"), "\n"; // a string is refused under strict_types
```
```output
37500
Fatal error:  Uncaught TypeError: total(): Argument #2 ($qty) must be of type int, string given, called in index.php on line 10 and defined in index.php:4
Stack trace:
#0 index.php(10): total(12500, '3')
#1 {main}
  thrown in index.php on line 4
```

Without `strict_types`, the second call would quietly convert `"3"` to `3`. With it, mistakes surface at the call that made them. Most modern PHP projects put `declare(strict_types=1);` at the top of every file.

<!-- quiz -->
1. What does `var_dump("5" + 3);` show?
   - [x] int(8)
   - [ ] string(2) "53"
   - [ ] An error
   > `+` converts the numeric string to a number; `.` would join.
2. Which value is truthy?
   - [x] `"false"`
   - [ ] `"0"`
   - [ ] `0.0`
   > Only "" and "0" are falsy strings.
3. How do you declare a constant?
   - [x] `const TAX = 0.11;`
   - [ ] `$TAX = 0.11;`
   - [ ] `final $TAX = 0.11;`
   > define() also works.
4. What does `declare(strict_types=1);` change?
   - [x] Wrong argument types throw a TypeError instead of being converted
   - [ ] All variables need types
   - [ ] Nothing at run time
   > It applies to calls made from that file.
<!-- /quiz -->
