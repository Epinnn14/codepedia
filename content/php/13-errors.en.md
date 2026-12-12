---
title: Errors and exceptions
level: intermediate
minutes: 25
summary: try, catch and finally, the Throwable hierarchy of Error and Exception, throwing your own exception classes, catching several types, warnings versus exceptions, and rethrowing with a previous exception.
---

## try, catch, finally

Code that may fail goes in `try`. When something is **thrown**, PHP jumps to the first `catch` whose type matches, and `finally` runs in every case, which is the place to release resources. Everything that can be thrown implements `Throwable`, which has two branches: **`Error`** for problems in the code itself (`TypeError`, `DivisionByZeroError`, calling an undefined function) and **`Exception`** for conditions a program is expected to handle (`InvalidArgumentException`, `RuntimeException`, `JsonException`).

<!-- diagram: exception-flow -->

```php run
<?php
function perItem(int $total, int $count): int
{
    return intdiv($total, $count);
}

foreach ([[100000, 4], [5000, 0]] as [$total, $count]) {
    try {
        $share = perItem($total, $count);
        echo "share: $share\n";
    } catch (DivisionByZeroError $e) {
        echo "cannot split: ", $e->getMessage(), "\n";
    } finally {
        echo "checked $total/$count\n";
    }
}

try {
    $data = json_decode("{bad json", flags: JSON_THROW_ON_ERROR);
} catch (JsonException $e) {
    echo get_class($e), ": ", $e->getMessage(), "\n";
}
```
```output
share: 25000
checked 100000/4
cannot split: Division by zero
checked 5000/0
JsonException: Syntax error
```

`JSON_THROW_ON_ERROR` makes `json_decode` throw instead of quietly returning `null`, a good habit with any function that offers it.

## Throwing your own exceptions

`throw new SomeException("message")` stops the current function and unwinds the call stack until a matching `catch`. Define your own classes by extending `Exception` (or `DomainException`, `InvalidArgumentException`…) so that callers can catch exactly your errors. One `catch (A | B $e)` handles several types, and the exception's `getMessage`, `getCode`, `getLine` and `getPrevious` give details.

```php run
<?php
declare(strict_types=1);

final class InsufficientFunds extends DomainException
{
    public function __construct(public readonly int $balance, public readonly int $wanted)
    {
        parent::__construct("insufficient funds: balance $balance, wanted $wanted");
    }
}

function withdraw(int $balance, int $amount): int
{
    if ($amount <= 0) {
        throw new InvalidArgumentException("amount must be positive, got $amount");
    }
    if ($amount > $balance) {
        throw new InsufficientFunds($balance, $amount);
    }
    return $balance - $amount;
}

foreach ([30, 80, -5] as $amount) {
    try {
        $left = withdraw(50, $amount);
        echo "left $left\n";
    } catch (InsufficientFunds $e) {
        echo $e->getMessage(), " (short by ", $e->wanted - $e->balance, ")\n";
    } catch (InvalidArgumentException | TypeError $e) {
        echo "bad input: ", $e->getMessage(), "\n";
    }
}
```
```output
left 20
insufficient funds: balance 50, wanted 80 (short by 30)
bad input: amount must be positive, got -5
```

## Warnings, rethrowing and the last resort

Some old functions report problems as **warnings** instead of exceptions: `file_get_contents` on a missing file prints a warning and returns `false`. Check the return value (or wrap it and throw). When you catch an exception only to add context, throw a new one with the original as `previous`, so the real cause is not lost. Avoid `catch (Throwable $e)` around everything: it hides bugs. Catch the specific types you can handle, and let the rest reach a single handler at the top.

```php run
<?php
final class ConfigError extends RuntimeException {}

function loadConfig(string $path): array
{
    $text = @file_get_contents($path); // @ hides the warning; the false is checked instead
    if ($text === false) {
        throw new ConfigError("cannot read $path");
    }
    try {
        return json_decode($text, true, flags: JSON_THROW_ON_ERROR);
    } catch (JsonException $e) {
        throw new ConfigError("invalid JSON in $path", previous: $e);
    }
}

file_put_contents("app.json", '{"port": 8080');
foreach (["missing.json", "app.json"] as $path) {
    try {
        loadConfig($path);
    } catch (ConfigError $e) {
        $cause = $e->getPrevious();
        echo $e->getMessage(), $cause ? " (cause: {$cause->getMessage()})" : "", "\n";
    }
}
```
```output
cannot read missing.json
invalid JSON in app.json (cause: Syntax error)
```

<!-- quiz -->
1. Which branch of Throwable is meant for conditions a program should handle?
   - [x] Exception
   - [ ] Error
   - [ ] Warning
   > Error is for bugs such as TypeError.
2. When does `finally` run?
   - [x] Always, whether or not something was thrown
   - [ ] Only after an exception
   - [ ] Only when nothing failed
   > Use it to release resources.
3. How do you keep the original cause when throwing a new exception?
   - [x] Pass it as the previous argument
   - [ ] Echo it first
   - [ ] You cannot
   > getPrevious() reads it back.
4. What does `file_get_contents("missing.txt")` do?
   - [x] Emits a warning and returns false
   - [ ] Throws an Exception
   - [ ] Returns ""
   > Check for === false.
<!-- /quiz -->
