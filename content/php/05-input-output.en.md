---
title: Input and output
level: beginner
minutes: 20
summary: Reading lines with fgets(STDIN) and readline, splitting and converting input safely, filter_var and is_numeric, printf alignment, STDERR, and building output with implode.
---

## Reading input

A command-line PHP script reads standard input through the `STDIN` stream. `fgets(STDIN)` returns the next line **including** its newline, or `false` at the end of input, so `while (($line = fgets(STDIN)) !== false)` reads every line; `rtrim($line, "\n")` or `trim` removes the newline. `readline()` returns one line without the newline. In a web request, input comes from `$_GET`, `$_POST` and the request body instead, but the parsing ideas are the same.

```php run stdin="Sari 24\n1.5 2.25\n3 x\n"
<?php
$first = readline();
[$name, $age] = explode(" ", $first);
echo "$name will be ", (int) $age + 1, " next year\n";

while (($line = fgets(STDIN)) !== false) {
    $numbers = array_map('floatval', explode(" ", trim($line)));
    echo "sum ", array_sum($numbers), "\n";
}
```
```output
Sari will be 25 next year
sum 3.75
sum 3
```

`[$name, $age] = …` unpacks an array into variables. The last line shows the danger of converting blindly: `floatval("x")` is `0`, so `3 x` sums to `3` without any warning.

## Validating numbers

`is_numeric` tells whether a string looks like a number (it accepts `" 5"`, `"1e3"` and `"-2.5"`). `filter_var($s, FILTER_VALIDATE_INT)` is stricter: it returns the integer or `false`. For full control, `ctype_digit` checks that every character is a digit. Check first, then convert, and report bad lines instead of guessing.

```php run stdin="21\n12abc\n\n-4\n"
<?php
$n = 0;
$sum = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
    $text = rtrim($line, "\n");
    if ($text === "") {
        echo "$n: empty\n";
        continue;
    }
    $value = filter_var($text, FILTER_VALIDATE_INT);
    if ($value === false) {
        echo "$n: bad \"$text\"\n";
        continue;
    }
    $sum += $value;
    echo "$n: ok $value\n";
}
echo "sum $sum\n";
var_dump(is_numeric(" 5"), is_numeric("1e3"), ctype_digit("12"), ctype_digit("-1"));
```
```output
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
bool(true)
bool(true)
bool(true)
bool(false)
```

## Writing output

`echo` and `print` write to standard output. `printf` formats while it prints: a number after `%` is the width, `-` left-aligns, and `.2f` fixes two decimals. Diagnostics belong on standard error, which `fwrite(STDERR, …)` writes to; when output is redirected to a file, error messages still reach the screen. For long output, collect the lines in an array and `implode` them once.

```php run
<?php
$items = [["tea", 2, 5000], ["cake", 1, 18000], ["rice", 10, 12500]];
$grand = 0;
$rows = [];
foreach ($items as [$name, $qty, $price]) {
    $total = $qty * $price;
    $grand += $total;
    $rows[] = sprintf("%-8s%3d %8d", $name, $qty, $total);
}
echo implode("\n", $rows), "\n";
echo str_repeat("-", 20), "\n";
printf("%-12s%8d\n", "TOTAL", $grand);
fwrite(STDERR, "report printed\n");
```
```output
tea       2    10000
cake      1    18000
rice     10   125000
--------------------
TOTAL         153000
report printed
```

<!-- quiz -->
1. What does `fgets(STDIN)` return at the end of input?
   - [x] false
   - [ ] An empty string
   - [ ] null
   > An empty line returns "\n".
2. What is `filter_var("12abc", FILTER_VALIDATE_INT)`?
   - [x] false
   - [ ] 12
   - [ ] 0
   > (int) "12abc" would quietly give 12.
3. In `printf("%-8s", $x)`, what does `-` do?
   - [x] Left-aligns in 8 columns
   - [ ] Prints a minus sign
   - [ ] Trims 8 characters
   > Without it, values are right-aligned.
4. Where should error messages for the user go?
   - [x] STDERR
   - [ ] STDOUT
   - [ ] A comment
   > They stay visible when output is redirected.
<!-- /quiz -->
