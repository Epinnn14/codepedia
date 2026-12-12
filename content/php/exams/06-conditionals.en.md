---
title: Exam: Conditionals
---

<!-- quiz -->
1. How does `switch` compare its cases?
   - [x] Loosely, with ==
   - [ ] Strictly, with ===
   - [ ] By type only
   > match compares with ===.
2. What does `match (true) { $x > 10 => "big", default => "small" }` do?
   - [x] Picks the first arm whose condition is true
   - [ ] Compares $x with true
   - [ ] A syntax error
   > Arms are tried from top to bottom.
3. Which values are falsy in PHP?
   - [x] 0, "", "0", [] and null
   - [ ] Only false and null
   - [ ] 0 and "false"
   > "false" is a non-empty string, so it is truthy.
<!-- /quiz -->

<!-- task -->
## Grade letters

Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`. Use `match (true)`.

```php starter
<?php
while (($line = fgets(STDIN)) !== false) {
    $text = trim($line);
    $score = filter_var($text, FILTER_VALIDATE_INT);
    // your code here
}
```

```php solution
<?php
while (($line = fgets(STDIN)) !== false) {
    $text = trim($line);
    $score = filter_var($text, FILTER_VALIDATE_INT);
    $grade = match (true) {
        $score === false, $score < 0, $score > 100 => "invalid",
        $score >= 85 => "A",
        $score >= 70 => "B",
        $score >= 55 => "C",
        default => "D",
    };
    echo "$text $grade\n";
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Theory.** `match (true)` compares `true` with each condition and takes the first arm that matches; one arm can list several conditions separated by commas. Because invalid values are handled first, the later arms only need lower bounds. `filter_var` returns `false` for text that is not an integer, and `=== false` tells it apart from a real `0`.

**Practice.** `match` has no fall-through and must cover every case; here `default` catches the rest.
<!-- /task -->

<!-- task -->
## Calculator commands

Each line is `a op b` with integers and an operator `+ - * / %`, separated by spaces. Use `match` on the operator to print the result; `/` is integer division that truncates towards zero. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.

```php starter
<?php
while (($line = fgets(STDIN)) !== false) {
    [$a, $op, $b] = explode(" ", trim($line));
    $a = (int) $a;
    $b = (int) $b;
    // your code here
}
```

```php solution
<?php
while (($line = fgets(STDIN)) !== false) {
    [$a, $op, $b] = explode(" ", trim($line));
    $a = (int) $a;
    $b = (int) $b;
    echo match (true) {
        ($op === "/" || $op === "%") && $b === 0 => "error: division by zero",
        $op === "+" => $a + $b,
        $op === "-" => $a - $b,
        $op === "*" => $a * $b,
        $op === "/" => intdiv($a, $b),
        $op === "%" => $a % $b,
        default => "error: unknown operator $op",
    }, "\n";
}
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Theory.** Putting the zero check first means the `intdiv` and `%` arms never see a zero divisor; `match` only evaluates the arm it picks. `intdiv(-9, 2)` truncates towards zero (`-4`) and `%` keeps the sign of the left operand (`-9 % 2` is `-1`). Plain `/` would give `-4.5`.

**Practice.** Because `match` is an expression, its result goes straight into `echo`.
<!-- /task -->
