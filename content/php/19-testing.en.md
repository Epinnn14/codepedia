---
title: Testing and debugging
level: advanced
minutes: 25
summary: Unit tests with PHPUnit, assertions and data providers, testing exceptions, a small check helper, assert(), var_dump and debugging tools, and static analysis.
---

## Unit tests with PHPUnit

**PHPUnit** is the standard test framework (Pest is a popular layer on top). A test class extends `TestCase`; each public method whose name starts with `test` (or has the `#[Test]` attribute) is a test. `assertSame($expected, $actual)` compares with `===`, `expectException` checks that code throws, and a `#[DataProvider]` runs one test with many inputs. Tests run with `vendor/bin/phpunit`.

```php
<?php
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class PriceTest extends TestCase
{
    public function testTenPercent(): void
    {
        $this->assertSame(45000, discount(50000, 10));
    }

    public static function cases(): array
    {
        return [[1000, 0, 1000], [999, 50, 500]];
    }

    #[DataProvider('cases')]
    public function testDiscounts(int $price, int $percent, int $expected): void
    {
        $this->assertSame($expected, discount($price, $percent));
    }

    public function testNegativePercent(): void
    {
        $this->expectException(InvalidArgumentException::class);
        discount(100, -5);
    }
}
```

```text
$ vendor/bin/phpunit tests
OK (4 tests, 4 assertions)
```

## A check helper

The core of a test framework is small: run code, compare with the expected value, and report both values when they differ. A helper that prints the name, the actual and the expected value makes a failing check easy to diagnose.

```php run
<?php
function discount(int $price, int $percent): int
{
    return $price - intdiv($price * $percent, 100);
}

function initials(string $name): string
{
    $words = preg_split('/\s+/', trim($name));
    return implode("", array_map(fn($w) => $w[0] . ".", $words));
}

$run = 0;
$failed = 0;
function check(string $name, mixed $got, mixed $want): void
{
    global $run, $failed;
    $run++;
    if ($got !== $want) {
        $failed++;
        echo "FAIL $name: got ", var_export($got, true), ", want ", var_export($want, true), "\n";
    }
}

check("10% off", discount(50000, 10), 45000);
check("half of 999", discount(999, 50), 499);
check("initials", initials("budi santoso"), "B.S.");
check("one word", initials("Ana"), "A.");
echo "$run run, $failed failed\n";
```
```output
FAIL half of 999: got 500, want 499
FAIL initials: got 'b.s.', want 'B.S.'
4 run, 2 failed
```

Two checks fail for different reasons. `discount(999, 50)` is `500` because `intdiv` rounds the discount down, so the **expectation** was wrong. `initials("budi santoso")` copies the letters as they are, so the **code** needs `strtoupper`. Printing both values tells you which one to fix.

## Debugging and static analysis

- `var_dump`, `print_r` and `var_export` show values with their structure; `debug_print_backtrace()` shows how the code got there.
- `assert($cond)` checks an assumption in development (turned off in production with `zend.assertions=-1`).
- **Xdebug** adds breakpoints and step-by-step debugging in VS Code or PhpStorm.
- **PHPStan** and **Psalm** read your code without running it and find type errors, wrong calls and dead code; together with `strict_types` they catch many bugs before any test runs.

```php run
<?php
function average(array $xs): float
{
    assert(count($xs) > 0, "average() needs at least one value");
    return array_sum($xs) / count($xs);
}

echo average([2, 4, 9]), "\n";
var_dump(["id" => 7, "tags" => ["home"]]);
echo average([]), "\n";
```
```output
5
array(2) {
  ["id"]=>
  int(7)
  ["tags"]=>
  array(1) {
    [0]=>
    string(4) "home"
  }
}
Fatal error:  Uncaught AssertionError: average() needs at least one value in index.php:4
Stack trace:
#0 index.php(4): assert(false, 'average() needs...')
#1 index.php(10): average(Array)
#2 {main}
  thrown in index.php on line 4
```

<!-- quiz -->
1. Which PHPUnit assertion compares with `===`?
   - [x] assertSame
   - [ ] assertEquals
   - [ ] assertTrue
   > assertEquals compares loosely.
2. How do you test that a function throws?
   - [x] `$this->expectException(X::class)` before calling it
   - [ ] Wrap it in echo
   - [ ] You cannot
   > The test fails if nothing is thrown.
3. What does PHPStan do?
   - [x] Finds bugs by analysing code without running it
   - [ ] Runs tests
   - [ ] Formats code
   > php-cs-fixer formats code.
4. A check fails. What can be wrong?
   - [x] The code or the expectation
   - [ ] Only the code
   - [ ] Only PHP
   > Read both values to decide.
<!-- /quiz -->
