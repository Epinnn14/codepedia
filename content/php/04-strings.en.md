---
title: Strings and text
level: beginner
minutes: 25
summary: Single and double quotes, interpolation with braces, heredoc, string functions, explode and implode, sprintf, multibyte text with mb_ functions, and str_contains.
---

## Writing strings

Single quotes take text literally (only `\'` and `\\` are special). Double quotes understand escapes such as `\n` and `\t` and insert variables; braces mark the end of the expression, which is needed for array keys and object properties: `"{$user['name']}"`. A **heredoc** (`<<<TXT … TXT;`) is a multi-line double-quoted string, and a **nowdoc** (`<<<'TXT'`) is its literal version.

```php run
<?php
$user = ['name' => 'Sari', 'city' => 'Bandung'];
$items = 3;
echo 'literal: $items\n', "\n";
echo "{$user['name']} from {$user['city']} has $items items\n";
echo "tab:\tend\n";

$total = 37500;
echo <<<TXT
    Receipt for {$user['name']}
    Items: $items
    Total: Rp$total

    TXT;
echo <<<'RAW'
    nowdoc keeps $items as text
    RAW;
echo "\n";
```
```output
literal: $items\n
Sari from Bandung has 3 items
tab:	end
Receipt for Sari
Items: 3
Total: Rp37500
nowdoc keeps $items as text
```

The indentation before the closing `TXT;` is removed from every line, so heredocs can be indented with the code.

## Working with text

Strings are values: functions return new strings and leave the original unchanged. `strlen` counts bytes; `strtoupper`, `ucfirst` and `ucwords` change case; `trim` removes spaces at both ends; `str_contains`, `str_starts_with` and `str_ends_with` answer yes/no questions; `strpos` finds a position (or `false`); `substr` cuts; `str_replace` replaces; and `explode`/`implode` split and join.

```php run
<?php
$s = "  budi santoso  ";
$name = trim($s);
echo strlen($s), " ", strlen($name), "\n";
echo strtoupper($name), " | ", ucwords($name), " | ", ucfirst($name), "\n";
var_dump(str_contains($name, "san"), str_starts_with($name, "budi"), strpos($name, "x"));
echo substr($name, 0, 4), " ", substr($name, -7), " ", $name[0], $name[-1], "\n";
echo str_replace("budi", "Budi", $name), " ", str_repeat("-", 5), " ", strrev("abc"), "\n";

$csv = "rice,eggs,,tea";
$parts = explode(",", $csv);
echo count($parts), ": ", implode(" | ", $parts), "\n";
$clean = array_filter($parts, fn($p) => $p !== "");
echo implode(", ", $clean), "\n";
```
```output
16 12
BUDI SANTOSO | Budi Santoso | Budi santoso
bool(true)
bool(true)
bool(false)
budi santoso bo
Budi santoso ----- cba
4: rice | eggs |  | tea
rice, eggs, tea
```

`strpos` returns `false` when nothing is found, and `0` when the match is at the start, so always compare it with `=== false`; `str_contains` avoids the trap. Negative positions count from the end.

## Formatting and multibyte text

`sprintf` builds a formatted string (`printf` prints it): `%d` integers, `%.2f` floats with two decimals, `%5s` right-aligned in 5 columns, `%-5s` left-aligned, `%05d` zero-padded. `number_format` adds thousands separators. PHP strings are **bytes**, so a letter like `é` takes two; the `mb_` functions (`mb_strlen`, `mb_strtoupper`, `mb_substr`) count and change characters instead.

```php run
<?php
$item = "Kopi";
$price = 18500;
printf("[%-8s][%8s][%05d][%.2f]\n", $item, $item, 42, 3.14159);
$line = sprintf("%s x%d = Rp%s", $item, 3, number_format($price * 3, 0, ",", "."));
echo $line, "\n";

$city = "Café Medan";
echo strlen($city), " ", mb_strlen($city), "\n";
echo strtoupper($city), " | ", mb_strtoupper($city), "\n";
echo mb_substr($city, 0, 4), "\n";
```
```output
[Kopi    ][    Kopi][00042][3.14]
Kopi x3 = Rp55.500
11 10
CAFé MEDAN | CAFÉ MEDAN
Café
```

`strtoupper` only changes ASCII letters, so `é` stays lower case; `mb_strtoupper` handles it. Use the `mb_` versions whenever text can contain letters beyond A to Z, such as names and addresses.

<!-- quiz -->
1. What does `echo '$x';` print?
   - [x] `$x` literally
   - [ ] The value of $x
   - [ ] Nothing
   > Single quotes do not interpolate.
2. Why compare `strpos($s, "a") === false` instead of `!strpos(...)`?
   - [x] A match at position 0 is falsy
   - [ ] It is faster
   - [ ] strpos returns a string
   > str_contains avoids it.
3. What does `explode(",", "a,b")` return?
   - [x] The array ["a", "b"]
   - [ ] The string "a b"
   - [ ] 2
   > implode joins an array back.
4. What is `strlen("é")`?
   - [x] 2
   - [ ] 1
   - [ ] 0
   > mb_strlen counts characters: 1.
<!-- /quiz -->
