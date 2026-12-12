---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `-7 % 3` in PHP?
   - [x] -1
   - [ ] 2
   - [ ] 1
   > % takes the sign of the left operand.
2. What is `"10" == "1e1"`?
   - [x] true
   - [ ] false
   - [ ] An error
   > Both are numeric strings, so they compare as numbers. === says false.
3. What does `$x ??= 5;` do?
   - [x] Sets $x to 5 only if it is null or unset
   - [ ] Always sets $x to 5
   - [ ] Compares $x with 5
   > It is short for $x = $x ?? 5.
<!-- /quiz -->

<!-- task -->
## Time split

Read a number of seconds (0 or more). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.

```php starter
<?php
$total = (int) readline();
// your code here
```

```php solution
<?php
$total = (int) readline();
$hours = intdiv($total, 3600);
$minutes = intdiv($total % 3600, 60);
$seconds = $total % 60;
printf("%d:%02d:%02d\n", $hours, $minutes, $seconds);
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Theory.** `/` would give a `float` (`1.0347…` hours), so whole units come from `intdiv`, and `%` gives what is left. `$total % 3600` is the part after whole hours, and dividing it by 60 gives the minutes.

**Practice.** `%02d` pads an integer to two digits with a leading zero.
<!-- /task -->

<!-- task -->
## Safe add

Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in one byte (at most 255), otherwise `a+b=overflow`.

```php starter
<?php
const BYTE_MAX = 255;

while (($line = fgets(STDIN)) !== false) {
    [$a, $b] = array_map('intval', explode(" ", trim($line)));
    // your code here
}
```

```php solution
<?php
const BYTE_MAX = 255;

while (($line = fgets(STDIN)) !== false) {
    [$a, $b] = array_map('intval', explode(" ", trim($line)));
    $sum = $a + $b;
    if ($sum > BYTE_MAX) {
        echo "$a+$b=overflow\n";
    } else {
        $parity = $sum % 2 === 0 ? "even" : "odd";
        echo "$a+$b=$sum $parity\n";
    }
}
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Theory.** PHP has no 8-bit integer type, so the limit is checked explicitly against a named constant. `$sum % 2 === 0` uses `===`, which compares the `int` result with the `int` 0 without any conversion.

**Practice.** `array_map('intval', …)` converts every word, and `[$a, $b] = …` unpacks the two numbers in one line.
<!-- /task -->
