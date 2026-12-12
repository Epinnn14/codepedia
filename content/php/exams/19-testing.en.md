---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. What does `assertSame(5, "5")` do in PHPUnit?
   - [x] Fails, because the types differ
   - [ ] Passes
   - [ ] Throws a TypeError
   > assertEquals would pass.
2. What is a data provider for?
   - [x] Running one test method with many sets of arguments
   - [ ] Connecting to a database
   - [ ] Generating fake users
   > Each row is reported separately.
3. Which tool finds type errors without running the code?
   - [x] PHPStan
   - [ ] PHPUnit
   - [ ] Composer
   > Psalm does the same.
<!-- /quiz -->

<!-- task -->
## Fix the bill splitter

`splitBill(int $total, int $people): ?array` should return each person's share, where the first `$total % $people` people pay one more so the shares add up to the total, or `null` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the function so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.

```php starter
<?php
function splitBill(int $total, int $people): ?array
{
    // your code here
    if ($people === 0) {
        return null;
    }
    return array_fill(0, $people, intdiv($total, $people));
}

function runTests(): int
{
    $passed = 0;
    $passed += splitBill(100, 4) === [25, 25, 25, 25] ? 1 : 0;
    $passed += splitBill(10, 3) === [4, 3, 3] ? 1 : 0;
    $passed += splitBill(5, 0) === null ? 1 : 0;
    return $passed;
}

echo "tests ", runTests(), "/3\n";
```

```php solution
<?php
function splitBill(int $total, int $people): ?array
{
    if ($people === 0) {
        return null;
    }
    $base = intdiv($total, $people);
    $extra = $total % $people;
    return array_map(fn(int $i) => $i < $extra ? $base + 1 : $base, range(0, $people - 1));
}

function runTests(): int
{
    $passed = 0;
    $passed += splitBill(100, 4) === [25, 25, 25, 25] ? 1 : 0;
    $passed += splitBill(10, 3) === [4, 3, 3] ? 1 : 0;
    $passed += splitBill(5, 0) === null ? 1 : 0;
    return $passed;
}

echo "tests ", runTests(), "/3\n";
while (($line = fgets(STDIN)) !== false) {
    [$total, $people] = array_map('intval', explode(" ", trim($line)));
    $shares = splitBill($total, $people);
    echo $shares === null ? "error: no people" : implode(" ", $shares), "\n";
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Theory.** The starter passed 2 of 3 tests: the failing case `splitBill(10, 3)` shows that the remainder was lost (3 + 3 + 3 = 9). Spreading `$total % $people` extra units over the first people makes the shares add up. Running the tests before reading input means a broken function is noticed first.

**Practice.** `===` on arrays checks the same keys, values, types and order, so `[4, 3, 3]` must match exactly.
<!-- /task -->

<!-- task -->
## Check helper

Write `final class Checker` with `check(string $name, mixed $got, mixed $want): void` that prints `ok <name>` when the values are identical (`===`), or `FAIL <name>: got <got>, want <want>`, and counts passes and failures, plus `summary(): string` returning `<passed> passed, <failed> failed`. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it as an `int`, call `check` with the expected value as an `int`, and finish with the summary.

```php starter
<?php
final class Checker
{
    // your code here
    public function summary(): string
    {
        return "";
    }
}

$checker = new Checker();
while (($line = fgets(STDIN)) !== false) {
    [$name, $expr, $want] = explode(" ", trim($line));
}
echo $checker->summary(), "\n";
```

```php solution
<?php
final class Checker
{
    private int $passed = 0;
    private int $failed = 0;

    public function check(string $name, mixed $got, mixed $want): void
    {
        if ($got === $want) {
            $this->passed++;
            echo "ok $name\n";
            return;
        }
        $this->failed++;
        echo "FAIL $name: got ", var_export($got, true), ", want ", var_export($want, true), "\n";
    }

    public function summary(): string
    {
        return "{$this->passed} passed, {$this->failed} failed";
    }
}

function evaluate(string $expr): int
{
    preg_match('/^(-?\d+)([-+*])(-?\d+)$/', $expr, $m);
    [, $a, $op, $b] = $m;
    return match ($op) {
        "+" => (int) $a + (int) $b,
        "-" => (int) $a - (int) $b,
        "*" => (int) $a * (int) $b,
    };
}

$checker = new Checker();
while (($line = fgets(STDIN)) !== false) {
    [$name, $expr, $want] = explode(" ", trim($line));
    $checker->check($name, evaluate($expr), (int) $want);
}
echo $checker->summary(), "\n";
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Theory.** Comparing with `===` means `20` and `"20"` are different, which is exactly what a test should notice; that is why the expected value is converted to `int` first. Printing both values with `var_export` on failure is what makes a test useful. Keeping the counters inside an object avoids global variables.

**Practice.** The pattern `^(-?\d+)([-+*])(-?\d+)$` captures the first number with its optional minus, the operator and the second number, so `-3+1` is read correctly.
<!-- /task -->
