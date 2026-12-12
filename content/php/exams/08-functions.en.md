---
title: Exam: Functions
---

<!-- quiz -->
1. What does `function f(int ...$xs)` accept?
   - [x] Any number of ints, collected into an array
   - [ ] Exactly one array
   - [ ] Nothing
   > f(...$array) spreads an array into it.
2. What does `&` in `function add(array &$cart)` mean?
   - [x] The caller's array is changed directly
   - [ ] The array is copied
   - [ ] The parameter is optional
   > Without &, arrays are passed by value.
3. What does a return type of `?array` allow?
   - [x] An array or null
   - [ ] Any type
   - [ ] Only empty arrays
   > Callers must check for null.
<!-- /quiz -->

<!-- task -->
## Prime checker

Write `function isPrime(int $n): bool` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.

```php starter
<?php
declare(strict_types=1);

function isPrime(int $n): bool
{
    // your code here
    return false;
}

$count = 0;
while (($line = fgets(STDIN)) !== false) {
    $n = (int) $line;
}
echo "primes: $count\n";
```

```php solution
<?php
declare(strict_types=1);

function isPrime(int $n): bool
{
    if ($n < 2) {
        return false;
    }
    for ($d = 2; $d * $d <= $n; $d++) {
        if ($n % $d === 0) {
            return false;
        }
    }
    return true;
}

$count = 0;
while (($line = fgets(STDIN)) !== false) {
    $n = (int) $line;
    if (isPrime($n)) {
        $count++;
        echo "$n prime\n";
    } else {
        echo "$n not prime\n";
    }
}
echo "primes: $count\n";
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Theory.** A divisor larger than √n would pair with one smaller than √n, so testing up to `$d * $d <= $n` is enough: about 31,623 steps for 1,000,000,007. `return` inside the loop stops as soon as a divisor is found. Typing the parameter and return value documents the function and, with `strict_types`, rejects a string argument.

**Practice.** Comparing `$d * $d <= $n` avoids `sqrt` and its floating-point rounding.
<!-- /task -->

<!-- task -->
## Min, max and mean

Write `function stats(array $values): ?array` returning `['min' => …, 'max' => …, 'mean' => …]`, or `null` for an empty array. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.

```php starter
<?php
function stats(array $values): ?array
{
    // your code here
    return null;
}

while (($line = fgets(STDIN)) !== false) {
    $values = array_map('intval', preg_split('/\s+/', trim($line), flags: PREG_SPLIT_NO_EMPTY));
}
```

```php solution
<?php
function stats(array $values): ?array
{
    if ($values === []) {
        return null;
    }
    return ['min' => min($values), 'max' => max($values), 'mean' => array_sum($values) / count($values)];
}

while (($line = fgets(STDIN)) !== false) {
    $values = array_map('intval', preg_split('/\s+/', trim($line), flags: PREG_SPLIT_NO_EMPTY));
    $s = stats($values);
    if ($s === null) {
        echo "empty\n";
    } else {
        printf("min=%d max=%d mean=%.1f\n", $s['min'], $s['max'], $s['mean']);
    }
}
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Theory.** `?array` says the function returns an array or `null`, and `null` is the honest answer for "no statistics". `min` and `max` on an empty array throw a `ValueError`, so the empty check must come first. `PREG_SPLIT_NO_EMPTY` makes an empty line produce `[]` instead of `[""]`.

**Practice.** Checking `=== null` before using the result keeps the two cases visible in the calling code.
<!-- /task -->
