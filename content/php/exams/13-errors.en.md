---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. Which type catches both `Error` and `Exception`?
   - [x] Throwable
   - [ ] Exception
   - [ ] Error
   > Catch narrower types when you can.
2. What does `intdiv(1, 0)` do?
   - [x] Throws DivisionByZeroError
   - [ ] Returns INF
   - [ ] Returns 0
   > fdiv(1, 0) returns INF.
3. How do you catch two exception types in one block?
   - [x] `catch (A | B $e)`
   - [ ] `catch (A, B $e)`
   - [ ] `catch (A && B $e)`
   > The variable name is shared.
<!-- /quiz -->

<!-- task -->
## Config validator

Each line is `key=value`. Write `function parseLine(string $line): array` returning `[$key, $value]` or throwing a custom `ConfigError` (extending `Exception`) with the message `missing '='`, `empty key` or `bad number` (the value must be a whole number from 0 to 65535). Trim spaces around key and value. Catch the error per line and print `<key> = <value>` or `line <n>: <message>`.

```php starter
<?php
final class ConfigError extends Exception {}

function parseLine(string $line): array
{
    // your code here
    return ["", 0];
}

$n = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
}
```

```php solution
<?php
final class ConfigError extends Exception {}

function parseLine(string $line): array
{
    if (!str_contains($line, "=")) {
        throw new ConfigError("missing '='");
    }
    [$key, $value] = array_map('trim', explode("=", $line, 2));
    if ($key === "") {
        throw new ConfigError("empty key");
    }
    $number = filter_var($value, FILTER_VALIDATE_INT, ['options' => ['min_range' => 0, 'max_range' => 65535]]);
    if ($number === false) {
        throw new ConfigError("bad number");
    }
    return [$key, $number];
}

$n = 0;
while (($line = fgets(STDIN)) !== false) {
    $n++;
    try {
        [$key, $value] = parseLine(rtrim($line, "\n"));
        echo "$key = $value\n";
    } catch (ConfigError $e) {
        echo "line $n: ", $e->getMessage(), "\n";
    }
}
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Theory.** A custom exception class lets the caller catch exactly the errors this parser reports, while other problems, which would be bugs, still surface. `explode("=", $line, 2)` splits at the first `=` only. `filter_var` with `min_range` and `max_range` validates the number and its range in one call and returns `false` otherwise. The `try` sits inside the loop, so one bad line does not stop the rest.

**Practice.** `array_map('trim', …)` trims key and value together.
<!-- /task -->

<!-- task -->
## Safe division chain

Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn with `intdiv`. Write `function chain(array $words): int` that throws `InvalidArgumentException` when a word is not an integer (checked for every word before dividing) and lets `intdiv` throw `DivisionByZeroError`. Print the result, `invalid` or `undefined`.

```php starter
<?php
function chain(array $words): int
{
    // your code here
    return 0;
}

while (($line = fgets(STDIN)) !== false) {
    $words = preg_split('/\s+/', trim($line));
}
```

```php solution
<?php
function chain(array $words): int
{
    $nums = [];
    foreach ($words as $w) {
        $n = filter_var($w, FILTER_VALIDATE_INT);
        if ($n === false) {
            throw new InvalidArgumentException("not a number: $w");
        }
        $nums[] = $n;
    }
    $value = array_shift($nums);
    foreach ($nums as $d) {
        $value = intdiv($value, $d);
    }
    return $value;
}

while (($line = fgets(STDIN)) !== false) {
    $words = preg_split('/\s+/', trim($line));
    try {
        echo chain($words), "\n";
    } catch (InvalidArgumentException) {
        echo "invalid\n";
    } catch (DivisionByZeroError) {
        echo "undefined\n";
    }
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Theory.** Two kinds of failure travel through the same call: `InvalidArgumentException` (an `Exception`, bad input) and `DivisionByZeroError` (an `Error`, thrown by `intdiv`). Separate `catch` blocks after one `try` handle each differently. Validating every word first means a bad word is reported even when a zero comes earlier.

**Practice.** Since PHP 8 a `catch` may leave out the variable when the exception object is not used.
<!-- /task -->
