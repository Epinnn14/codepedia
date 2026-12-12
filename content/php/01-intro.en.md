---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What PHP is for, the <?php tag, echo and print, double-quoted strings with variables, parse errors, and errors that stop a running script.
---

## What PHP is

PHP is a dynamically typed language built for the web. A PHP program runs on the server, builds a page or a JSON response, and sends it to the browser. It powers WordPress, Laravel and Symfony apps, and a large share of all websites. Modern PHP (version 8) has optional type declarations, classes, enums, `match`, and fast execution through its JIT.

On this page your code runs on **PHP 8.4 compiled to WebAssembly**, the same interpreter that runs on servers, so everything you write here behaves the same with `php main.php` on your own computer.

<!-- diagram: how-code-runs -->

## Your first program

A PHP file starts with the tag `<?php`; everything after it is code. `echo` prints one or more values, and `print` prints one. Statements end with `;`. Variables start with `$`, and a **double-quoted** string inserts their values; a single-quoted string prints them as written. PHP does not add a newline for you, so `"\n"` ends each line.

```php run
<?php
echo "hello what can we build now?\n";
$year = 2026;
echo "20 lessons in $year\n";
echo 'single quotes keep $year as text', "\n";
echo "joined " . "with a dot" . "\n";
print "print works too\n";
```
```output
hello what can we build now?
20 lessons in 2026
single quotes keep $year as text
joined with a dot
print works too
```

`.` joins strings, and `echo` also accepts several values separated by commas. In a web page, the text outside `<?php … ?>` is sent to the browser as it is, which is how PHP mixes HTML and code; a file that is only code usually leaves out the closing `?>`.

## Comments and parse errors

`//` and `#` comments run to the end of the line, `/* … */` can span lines, and `/** … */` above a function is a doc comment that editors read. Before running, PHP **parses** the whole file. A syntax mistake stops it with a *Parse error* naming the file and line, and nothing runs, not even the lines before the mistake.

```php run
<?php
/** Adds 11% tax to a price in rupiah. */
function withTax(int $price): int
{
    return $price + intdiv($price * 11, 100); // whole rupiah
}

echo "start\n";
echo withTax(12500) . "\n"
echo "done\n";
```
```output
Parse error:  syntax error, unexpected token "echo", expecting "," or ";" in index.php on line 10
```

The missing `;` after the second `echo` is only noticed at the next line, so the message points at line 10. Read the line it names **and the one before it**.

## Errors while running

Other mistakes only show up while the script runs: dividing by zero, calling a function that does not exist, passing a string where a function declared `int`. PHP reports them by **throwing an error**. If nothing catches it (lesson 13), the script stops with *Fatal error: Uncaught …*, the error's type, message, file and line. Output printed before that point stays.

```php run
<?php
$prices = [12500, 5000, 0];
foreach ($prices as $p) {
    echo "per item: " . intdiv(100000, $p) . "\n";
}
echo "never printed\n";
```
```output
per item: 8
per item: 20
Fatal error:  Uncaught DivisionByZeroError: Division by zero in index.php:4
Stack trace:
#0 index.php(4): intdiv(100000, 0)
#1 {main}
  thrown in index.php on line 4
```

The first two lines are printed, then `intdiv(100000, 0)` throws a `DivisionByZeroError` and the script stops. The message names the error class, which is what you would catch to handle it.

## How to read this course

Each lesson has short programs you can run and edit, and a quiz. At the end of each chapter, an exam has questions and coding tasks with tests; you pass with 100%, and every answer, right or wrong, comes with an explanation.

<!-- quiz -->
1. What does `echo "Total: $n\n";` print when `$n` is 5?
   - [x] `Total: 5` and a newline
   - [ ] `Total: $n`
   - [ ] An error
   > Double quotes interpolate variables; single quotes do not.
2. Which operator joins two strings?
   - [x] `.`
   - [ ] `+`
   - [ ] `&`
   > `+` adds numbers.
3. A file has a syntax error on line 20. Do lines 1 to 19 run?
   - [x] No, the whole file is parsed first
   - [ ] Yes
   - [ ] Only the echo lines
   > Errors found while running are different: earlier output stays.
4. What happens when an error is thrown and nothing catches it?
   - [x] The script stops with "Fatal error: Uncaught …"
   - [ ] PHP skips that line
   - [ ] It prints null
   > Lesson 13 shows try and catch.
<!-- /quiz -->
