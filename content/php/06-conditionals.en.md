---
title: Conditionals
level: beginner
minutes: 20
summary: if, elseif and else, truthiness, comparing with ===, match expressions, the classic switch, and guard clauses.
---

## if, elseif, else

`if (condition) { … }` runs a block when the condition is truthy; `elseif` and `else` add more branches, tried from top to bottom. Remember the falsy values from lesson 2 (`0`, `""`, `"0"`, `[]`, `null`): `if ($count)` is false for 0, which is usually what you want, but `if ($input)` is also false for the string `"0"`. When it matters, compare explicitly with `===`.

```php run
<?php
function shippingFee(float $kg, bool $abroad): int
{
    if ($kg <= 0) {
        return 0;
    } elseif ($abroad) {
        return 50000 + (int) ceil($kg) * 80000;
    } elseif ($kg <= 1) {
        return 9000;
    } else {
        return 9000 + (int) ceil($kg - 1) * 4000;
    }
}

echo shippingFee(0.5, false), " ", shippingFee(2.3, false), " ", shippingFee(9.5, true), "\n";

$input = "0";
echo $input ? "has text" : "looks empty", " / ", $input !== "" ? "has text" : "empty", "\n";
```
```output
9000 17000 850000
looks empty / has text
```

Returning from each branch keeps the function flat: once a case is handled, nothing below runs.

## match

`match` is an expression that picks a value. It compares with `===`, one arm can list several values, there is no fall-through, and when nothing matches and there is no `default`, it throws an `UnhandledMatchError` rather than quietly returning `null`. `match (true)` turns it into a chain of conditions.

```php run
<?php
function dayType(string $day): string
{
    return match ($day) {
        'sat', 'sun' => 'weekend',
        'mon', 'tue', 'wed', 'thu', 'fri' => 'weekday',
    };
}

function grade(int $score): string
{
    return match (true) {
        $score < 0 || $score > 100 => 'invalid',
        $score >= 85 => 'A',
        $score >= 70 => 'B',
        $score >= 55 => 'C',
        default => 'D',
    };
}

echo dayType('sat'), " ", dayType('tue'), "\n";
foreach ([90, 70, 54, 101] as $s) {
    echo "$s:", grade($s), " ";
}
echo "\n";
echo match ("1") { 1 => "int one", "1" => "string one" }, "\n";
echo dayType('holiday'), "\n";
```
```output
weekend weekday
90:A 70:B 54:D 101:invalid 
string one
Fatal error:  Uncaught UnhandledMatchError: Unhandled match case 'holiday' in index.php:4
Stack trace:
#0 index.php(27): dayType('holiday')
#1 {main}
  thrown in index.php on line 4
```

`match ("1")` picks the `"1"` arm because it compares strictly. The last call has no matching arm, so it throws, which is better than a silent wrong answer.

## switch

Older code uses `switch`. It compares with `==` (loose), and each `case` needs a `break`, otherwise execution **falls through** into the next case. That fall-through is sometimes used on purpose to share code between cases, but forgetting a `break` is a classic bug, so prefer `match` for picking values.

```php run
<?php
function describe(string $op): string
{
    $out = "";
    switch ($op) {
        case '+':
        case 'add':
            $out = "addition";
            break;
        case '-':
            $out = "subtraction"; // missing break: falls into the next case
        case '*':
            $out = trim("$out multiplication");
            break;
        default:
            $out = "unknown";
    }
    return $out;
}

foreach (['add', '-', '*', '/'] as $op) {
    echo "$op => ", describe($op), "\n";
}
```
```output
add => addition
- => subtraction multiplication
* => multiplication
/ => unknown
```

<!-- quiz -->
1. How does `match` compare values?
   - [x] With ===
   - [ ] With ==
   - [ ] By type only
   > switch uses ==.
2. What happens when no `match` arm fits and there is no default?
   - [x] UnhandledMatchError is thrown
   - [ ] It returns null
   - [ ] The first arm is used
   > Add default for a fallback.
3. What happens in a `switch` case without `break`?
   - [x] Execution continues into the next case
   - [ ] A compile error
   - [ ] The switch ends
   > Sometimes intended, often a bug.
4. Is the string `"0"` truthy?
   - [x] No, it is falsy
   - [ ] Yes
   - [ ] Only in match
   > Compare with !== "" when "0" is valid input.
<!-- /quiz -->
