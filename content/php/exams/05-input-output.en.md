---
title: Exam: Input and output
---

<!-- quiz -->
1. What does `fgets(STDIN)` include at the end of a line?
   - [x] The newline character
   - [ ] Nothing
   - [ ] A space
   > rtrim($line, "\n") or trim removes it.
2. What is `(int) "12abc"`?
   - [x] 12, without any warning
   - [ ] 0
   - [ ] An error
   > Validate before converting.
3. Which format prints a number right-aligned in 8 columns?
   - [x] `%8d`
   - [ ] `%-8d`
   - [ ] `%08s`
   > A minus left-aligns.
<!-- /quiz -->

<!-- task -->
## Receipt table

Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.

```php starter
<?php
$grand = 0;
while (($line = fgets(STDIN)) !== false) {
    [$name, $qty, $price] = explode(" ", trim($line));
    // your code here
}
echo str_repeat("-", 20), "\n";
```

```php solution
<?php
$grand = 0;
while (($line = fgets(STDIN)) !== false) {
    [$name, $qty, $price] = explode(" ", trim($line));
    $total = (int) $qty * (int) $price;
    $grand += $total;
    printf("%-8s%3d %8d\n", $name, $qty, $total);
}
echo str_repeat("-", 20), "\n";
printf("%-12s%8d\n", "TOTAL", $grand);
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Theory.** In a `printf` format, the number after `%` is a minimum width: `%8d` pads on the left (right-aligned) and `%-8s` pads on the right (left-aligned). A longer value is printed in full, so widths never cut data.

**Practice.** Keeping a running `$grand` total while printing each row avoids a second pass over the input.
<!-- /task -->

<!-- task -->
## Line checker

Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (only digits, with an optional leading `-`; no spaces, no `+`). Then print `sum <s>` of the valid numbers.

```php starter
<?php
$n = 0;
$sum = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
    $text = rtrim($line, "\n");
    // your code here
}
echo "sum $sum\n";
```

```php solution
<?php
$n = 0;
$sum = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
    $text = rtrim($line, "\n");
    if ($text === "") {
        echo "$n: empty\n";
    } elseif (preg_match('/^-?\d+$/', $text)) {
        $value = (int) $text;
        $sum += $value;
        echo "$n: ok $value\n";
    } else {
        echo "$n: bad \"$text\"\n";
    }
}
echo "sum $sum\n";
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: bad "+7"
sum 0
```

<!-- explain -->
**Theory.** `rtrim($line, "\n")` removes only the newline, so a line with a leading or trailing space keeps it and can be rejected. The pattern `/^-?\d+$/` reads: start, an optional minus, one or more digits, end; `is_numeric` would accept `" 5"` and `filter_var` would accept `"+7"`, which this task forbids. After the check, `(int)` is safe.

**Practice.** Inside double quotes, `\"` writes a literal quote.
<!-- /task -->
