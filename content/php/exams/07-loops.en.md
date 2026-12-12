---
title: Exam: Loops
---

<!-- quiz -->
1. How many times does `for ($i = 0; $i < 5; $i += 2)` run?
   - [x] 3
   - [ ] 2
   - [ ] 5
   > $i is 0, 2 and 4.
2. What does `foreach ($a as $k => $v)` give you?
   - [x] Each key and a copy of its value
   - [ ] Only keys
   - [ ] References to values
   > &$v gives references.
3. What does `continue 2` do inside a nested loop?
   - [x] Skips to the next iteration of the outer loop
   - [ ] Skips two iterations
   - [ ] Leaves both loops
   > break 2 leaves both loops.
<!-- /quiz -->

<!-- task -->
## Multiplication table

Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.

```php starter
<?php
$n = (int) readline();
// your code here
```

```php solution
<?php
$n = (int) readline();
for ($row = 1; $row <= $n; $row++) {
    for ($col = 1; $col <= $n; $col++) {
        printf("%4d", $row * $col);
    }
    echo "\n";
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Theory.** The outer loop picks the row and the inner loop runs completely for each row, so the body runs n × n times. `printf` without `\n` stays on the same line; the `echo "\n"` after the inner loop ends the row.

**Practice.** `%4d` right-aligns each number so the columns line up for one-, two- and three-digit products.
<!-- /task -->

<!-- task -->
## Collatz steps

Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`.

```php starter
<?php
while (($line = fgets(STDIN)) !== false) {
    $start = (int) $line;
    // your code here
}
```

```php solution
<?php
while (($line = fgets(STDIN)) !== false) {
    $start = (int) $line;
    $n = $peak = $start;
    $steps = 0;
    while ($n !== 1) {
        $n = $n % 2 === 0 ? intdiv($n, 2) : 3 * $n + 1;
        $peak = max($peak, $n);
        $steps++;
    }
    echo "$start: $steps steps, peak $peak\n";
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Theory.** A `while` loop fits when the number of iterations is not known in advance; the condition is checked before each pass, so a start of 1 runs zero steps. `intdiv` keeps `$n` an `int`: with `/`, `$n` would become a `float` and `$n !== 1` would never be true, because `1.0` is not identical to `1`.

**Practice.** Updating `$peak` with `max` on every step tracks the largest value without storing the sequence.
<!-- /task -->
