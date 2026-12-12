---
title: Loops
level: beginner
minutes: 20
summary: for, while and do-while, foreach over arrays with keys and values, break and continue with levels, foreach by reference, and range.
---

## for, while, do-while

`for (init; condition; step)` is the counting loop. `while (condition)` repeats while the condition holds and may run zero times; `do { … } while (condition);` always runs at least once. `range(1, 5)` builds the array `[1, 2, 3, 4, 5]` and also takes a step.

```php run
<?php
for ($i = 1; $i <= 3; $i++) {
    for ($j = 1; $j <= 3; $j++) {
        printf("%4d", $i * $j);
    }
    echo "\n";
}

$n = 27;
$steps = 0;
while ($n !== 1) {
    $n = $n % 2 === 0 ? intdiv($n, 2) : 3 * $n + 1;
    $steps++;
}
echo "collatz steps: $steps\n";

$tries = 0;
do {
    $tries++;
} while ($tries < 0);
echo "do-while ran $tries time\n";
echo implode(" ", range(10, 0, 3)), "\n";
```
```output
   1   2   3
   2   4   6
   3   6   9
collatz steps: 111
do-while ran 1 time
10 7 4 1
```

## foreach

`foreach ($array as $value)` visits every element; `foreach ($array as $key => $value)` also gives the key, which matters because PHP arrays are ordered maps (lesson 9). `foreach` works on a **copy** of each value: assigning to `$value` changes nothing. To change the array, loop by reference with `&$value`, and `unset` the reference afterwards, or update `$array[$key]` directly.

```php run
<?php
$prices = ['tea' => 5000, 'cake' => 18000, 'rice' => 12500];
foreach ($prices as $item => $price) {
    echo "$item costs $price\n";
}

foreach ($prices as $price) {
    $price *= 2; // only the copy changes
}
echo implode(",", $prices), "\n";

foreach ($prices as &$price) {
    $price = intdiv($price * 110, 100);
}
unset($price); // break the reference before $price is reused
echo implode(",", $prices), "\n";

foreach (['a', 'b', 'c'] as $i => $letter) {
    echo "$i:$letter ";
}
echo "\n";
```
```output
tea costs 5000
cake costs 18000
rice costs 12500
5000,18000,12500
5500,19800,13750
0:a 1:b 2:c 
```

Without `unset($price)`, the variable stays a reference to the last element, and a later `foreach ($prices as $price)` would overwrite that element on every pass, a well-known PHP surprise.

## break and continue

`continue` skips to the next iteration and `break` leaves the loop. Both accept a number to act on outer loops: `break 2` leaves two levels at once, which replaces a "found" flag in nested searches.

```php run
<?php
$grid = [
    [3, 8, 1],
    [9, 4, 7],
    [2, 6, 5],
];
$target = 4;
foreach ($grid as $r => $row) {
    foreach ($row as $c => $value) {
        if ($value === $target) {
            echo "found $target at row $r, column $c\n";
            break 2;
        }
    }
}

$odd = [];
foreach (range(1, 10) as $n) {
    if ($n % 2 === 0) {
        continue;
    }
    if ($n > 7) {
        break;
    }
    $odd[] = $n;
}
echo implode(" ", $odd), "\n";
```
```output
found 4 at row 1, column 1
1 3 5 7
```

<!-- quiz -->
1. Does `$value = 0;` inside `foreach ($a as $value)` change the array?
   - [x] No, $value is a copy
   - [ ] Yes
   - [ ] Only for strings
   > Use &$value or $a[$key].
2. Why `unset($value)` after `foreach ($a as &$value)`?
   - [x] It still refers to the last element
   - [ ] To free memory
   - [ ] It is required syntax
   > A later loop would overwrite that element.
3. What does `break 2` do?
   - [x] Leaves two nested loops
   - [ ] Skips two iterations
   - [ ] Breaks after 2 seconds
   > continue 2 also exists.
4. How many times does `do { } while (false);` run its body?
   - [x] Once
   - [ ] Zero times
   - [ ] Forever
   > The condition is checked after the body.
<!-- /quiz -->
