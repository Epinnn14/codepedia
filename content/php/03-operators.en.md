---
title: Operators and expressions
level: beginner
minutes: 20
summary: Arithmetic with /, intdiv, % and **, == versus ===, the spaceship operator, logical operators, the null coalescing ??, ternaries, and assignment shortcuts.
---

## Arithmetic

`+ - *` work as usual. `/` always gives an exact result, which is a `float` when the division is not whole; `intdiv` gives the whole quotient and `%` the remainder, which takes the sign of the left side. `**` is power. `fdiv` divides floats and returns `INF` instead of failing on zero.

```php run
<?php
echo 7 + 2, " ", 7 - 2, " ", 7 * 2, "\n";
echo 6 / 3, " ", 7 / 2, " ", intdiv(7, 2), " ", 7 % 2, " ", -7 % 2, "\n";
echo 2 ** 10, " ", 2 ** -1, " ", fdiv(1, 0), "\n";
var_dump(6 / 3, 0.1 + 0.2 == 0.3, abs(0.1 + 0.2 - 0.3) < 1e-9);
$seconds = 3725;
printf("%d:%02d:%02d\n", intdiv($seconds, 3600), intdiv($seconds % 3600, 60), $seconds % 60);
```
```output
9 5 14
2 3.5 3 1 -1
1024 0.5 INF
int(2)
bool(false)
bool(true)
1:02:05
```

`6 / 3` is the `int` `2`, but `7 / 2` is the `float` `3.5`. Floats cannot store most decimal fractions exactly, so compare them with a tolerance, and keep money in whole rupiah (`int`) when you can.

## Comparison: == and ===

`==` compares **after converting** types; `===` is true only when type **and** value match. PHP 8 made `==` safer (a number and a non-numeric string are compared as strings), but `===` is still the default choice. `<=>`, the spaceship operator, returns -1, 0 or 1 and is what sorting callbacks need.

```php run
<?php
var_dump(5 == "5", 5 === "5", 0 == "", null == false, "abc" == 0, "1e3" == "1000");
echo 1 <=> 2, " ", 2 <=> 2, " ", "b" <=> "a", "\n";
$age = 20;
$member = false;
var_dump($age >= 18 && !$member, $age < 13 || $member);
```
```output
bool(true)
bool(false)
bool(false)
bool(true)
bool(false)
bool(true)
-1 0 1
bool(true)
bool(false)
```

`"1e3" == "1000"` is `true` because both strings look numeric and are compared as numbers; `===` would say `false`. Use `&&`, `||` and `!` for logic. PHP also has `and` and `or`, but they bind more loosely than `=`, so `$ok = true and false;` sets `$ok` to `true`. Stick to the symbols.

## Null coalescing, ternary and shortcuts

`$a ?? $b` gives `$a` unless it is `null` or not set, without a warning. `$cond ? $x : $y` picks a value, and `$a ?: $b` gives `$a` if it is truthy. `+=`, `-=`, `*=`, `.=` (append text) and `??=` (assign only if null) update a variable in place.

```php run
<?php
$settings = ['theme' => 'dark'];
$theme = $settings['theme'] ?? 'light';
$lang = $settings['lang'] ?? 'id';
echo "$theme $lang\n";

$stock = 0;
echo $stock > 0 ? "in stock" : "sold out", "\n";
$nickname = "";
echo $nickname ?: "guest", "\n";

$total = 10000;
$total += 2500;
$total *= 2;
$log = "start";
$log .= ", paid";
$settings['lang'] ??= 'en';
echo "$total $log {$settings['lang']}\n";
$i = 5;
echo $i++, " ", $i, " ", ++$i, "\n";
```
```output
dark id
sold out
guest
25000 start, paid en
5 6 7
```

<!-- quiz -->
1. What is `7 / 2` in PHP?
   - [x] 3.5
   - [ ] 3
   - [ ] 4
   > intdiv(7, 2) gives 3.
2. What is `5 === "5"`?
   - [x] false
   - [ ] true
   - [ ] An error
   > === also compares types; == would say true.
3. What does `$x ?? "none"` give when `$x` was never set?
   - [x] "none", without a warning
   - [ ] null
   - [ ] A warning and ""
   > ?? checks for null or unset.
4. What does `1 <=> 2` return?
   - [x] -1
   - [ ] 1
   - [ ] false
   > It returns -1, 0 or 1.
<!-- /quiz -->
