---
title: Exam: Variables and types
---

<!-- quiz -->
1. What does `var_dump(7 / 2);` show?
   - [x] float(3.5)
   - [ ] int(3)
   - [ ] int(4)
   > intdiv(7, 2) gives int(3).
2. What happens when an int goes past PHP_INT_MAX?
   - [x] It becomes a float
   - [ ] It wraps around to negative
   - [ ] PHP throws
   > The float loses precision.
3. With `declare(strict_types=1)`, what does passing `"3"` to an `int` parameter do?
   - [x] Throws a TypeError
   - [ ] Converts it to 3
   - [ ] Passes 0
   > Without strict_types it would be converted.
<!-- /quiz -->

<!-- task -->
## Shopping total

The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion. Keep every value an `int`.

```php starter
<?php
$price = (int) readline();
$qty = (int) readline();
// your code here
```

```php solution
<?php
$price = (int) readline();
$qty = (int) readline();
$subtotal = $price * $qty;
$tax = intdiv($subtotal * 11, 100);
echo "subtotal $subtotal\n";
echo "tax $tax\n";
echo "total ", $subtotal + $tax, "\n";
```

```tests
in:
12500
3
out:
subtotal 37500
tax 4125
total 41625
---
in:
999
1
out:
subtotal 999
tax 109
total 1108
---
in:
3000000000
4
out:
subtotal 12000000000
tax 1320000000
total 13320000000
```

<!-- explain -->
**Theory.** PHP's `int` is 64-bit, so 12 billion fits. `$subtotal * 0.11` would be a `float` and could print as `1320000000.0001` or in exponent form; `intdiv($subtotal * 11, 100)` stays an `int` and drops the fraction, which rounds down for positive numbers.

**Practice.** `(int) readline()` converts the input once, at the edge of the program.
<!-- /task -->

<!-- task -->
## Swap and describe

Read two integers `a` and `b` (may be negative). Swap them with array destructuring and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.

```php starter
<?php
$a = (int) readline();
$b = (int) readline();
// your code here
echo "a=$a b=$b\n";
```

```php solution
<?php
$a = (int) readline();
$b = (int) readline();
[$a, $b] = [$b, $a];
echo "a=$a b=$b\n";
printf("sum=%d average=%.1f\n", $a + $b, ($a + $b) / 2);
```

```tests
in:
3
8
out:
a=8 b=3
sum=11 average=5.5
---
in:
-4
10
out:
a=10 b=-4
sum=6 average=3.0
---
in:
7
-7
out:
a=-7 b=7
sum=0 average=0.0
```

<!-- explain -->
**Theory.** `[$a, $b] = [$b, $a];` builds an array of the old values and unpacks it, so no temporary variable is needed. `/` returns a `float` when the division is not whole, so `(a + b) / 2` keeps the `.5`.

**Practice.** `%.1f` in `printf` prints exactly one digit after the point, so `3` becomes `3.0`.
<!-- /task -->
