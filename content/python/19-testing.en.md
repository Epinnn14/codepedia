---
title: Testing
level: advanced
minutes: 35
summary: Checking code automatically with assert, unittest and pytest, choosing good test cases, testing errors, and replacing slow or unpredictable parts with mocks.
---

## Why write tests

A test is a small program that runs your code with known inputs and checks the result. Tests catch mistakes the moment you make them, let you change code without fear (if the tests still pass, you did not break anything they cover), and document how a function is supposed to behave.

## assert

`assert condition, message` does nothing when the condition is true and raises `AssertionError` when it is false. It is the building block of every test.

```python run
def parse_price(text):
    """'Rp 12.500' -> 12500"""
    digits = text.removeprefix("Rp").strip().replace(".", "")
    return int(digits)

assert parse_price("Rp 12.500") == 12500
assert parse_price("Rp 900") == 900
print("first checks pass")
assert parse_price("Rp 1.250.000") == 125000, "millions are parsed wrongly"
```
```output
first checks pass
Traceback (most recent call last):
  File "main.py", line 9, in <module>
    assert parse_price("Rp 1.250.000") == 125000, "millions are parsed wrongly"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: millions are parsed wrongly
```

Here the **test** is wrong, not the code: 1.250.000 is 1250000. A failing test means "these two disagree"; you still have to decide which one is right.

Do not use `assert` to validate user input in real programs: Python skips asserts when run with `-O`. Raise `ValueError` instead, as in [Errors and exceptions](#/python/errors).

## Choosing test cases

Test the typical case, then the **edges**: empty input, zero, one item, the largest and smallest values, values that need rounding, and invalid input that should raise an error. Bugs live at the edges.

```python run
def discount(price, percent):
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return int(price * (100 - percent) / 100)

def test_typical():
    assert discount(200_000, 25) == 150_000

def test_edges():
    assert discount(200_000, 0) == 200_000
    assert discount(200_000, 100) == 0
    assert discount(0, 50) == 0

def test_rounds_half_up():
    assert discount(999, 50) == 500

def test_invalid_percent():
    try:
        discount(100, 120)
    except ValueError:
        return
    raise AssertionError("expected ValueError")

tests = [test_typical, test_edges, test_rounds_half_up, test_invalid_percent]
failed = 0
for test in tests:
    try:
        test()
        print("PASS", test.__name__)
    except AssertionError:
        failed += 1
        print("FAIL", test.__name__)
print(f"{len(tests) - failed} passed, {failed} failed")
```
```output
PASS test_typical
PASS test_edges
FAIL test_rounds_half_up
PASS test_invalid_percent
3 passed, 1 failed
```

The typical case passed, but an edge found a real bug. What this home-made runner cannot tell you is **what** the function returned. Test frameworks run the tests for you and show both values when they differ.

## unittest

`unittest` ships with Python. Tests are methods whose names start with `test` in a class that extends `unittest.TestCase`. Its `assert…` methods report the values that differed.

```python run
import unittest

def discount(price, percent):
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return int(price * (100 - percent) / 100)

class DiscountTest(unittest.TestCase):
    def test_typical(self):
        self.assertEqual(discount(200_000, 25), 150_000)

    def test_full_discount(self):
        self.assertEqual(discount(200_000, 100), 0)

    def test_rounds_half_up(self):
        self.assertEqual(discount(999, 50), 500)

    def test_invalid_percent(self):
        with self.assertRaises(ValueError):
            discount(100, 120)

# On your computer you would run: python -m unittest
# Here we run the class ourselves and print the result.
result = unittest.TestResult()
unittest.TestLoader().loadTestsFromTestCase(DiscountTest).run(result)
print("ran", result.testsRun, "tests")
for test, trace in result.failures:
    print("FAIL", test.id().split(".")[-1])
    print("    " + trace.strip().splitlines()[-1])
```
```output
ran 4 tests
FAIL test_rounds_half_up
    AssertionError: 499 != 500
```

Now the cause is clear: `999 * 50 / 100` is `499.5`, and `int()` **cuts off** the fraction instead of rounding. The fix is integer arithmetic that rounds half up:

```python run
def discount(price, percent):
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return (price * (100 - percent) + 50) // 100

print(discount(999, 50), discount(200_000, 25), discount(1, 50), discount(1, 51))
```
```output
500 150000 1 0
```

Why not `round()`? Python's `round` sends exact halves to the nearest **even** number, so `round(498.5)` is 498. That is correct for statistics, but shops usually expect half up. Writing the expectation as a test forces you to decide.

On your computer, `python -m unittest` finds files named `test*.py`, runs every test and prints a summary:

```text
$ python -m unittest
..F.
======================================================================
FAIL: test_rounds_half_up (test_shop.DiscountTest.test_rounds_half_up)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/sari/shop/test_shop.py", line 12, in test_rounds_half_up
    self.assertEqual(discount(999, 50), 500)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 499 != 500

----------------------------------------------------------------------
Ran 4 tests in 0.002s

FAILED (failures=1)
```

## pytest

Most Python projects use **pytest** (install with `python -m pip install pytest`). Tests are plain functions using plain `assert`; pytest rewrites the assert so a failure still shows both values. `parametrize` runs one test with many inputs, and `pytest.raises` checks for an exception.

```python
# test_shop.py
import pytest
from shop import discount

@pytest.mark.parametrize("price, percent, expected", [
    (200_000, 25, 150_000),
    (200_000, 0, 200_000),
    (200_000, 100, 0),
    (999, 50, 500),
])
def test_discount(price, percent, expected):
    assert discount(price, percent) == expected

def test_invalid_percent():
    with pytest.raises(ValueError, match="between 0 and 100"):
        discount(100, 120)
```

```text
$ pytest -q
.....                                                       [100%]
5 passed in 0.01s
```

## Mocks: replacing what you cannot control

Code that calls a web service, reads the clock or picks random numbers is hard to test: the result changes from run to run. Design functions so these are passed in, or replace them during the test with `unittest.mock`.

```python run
from unittest import mock
import random

def roll_dice():
    return random.randint(1, 6) + random.randint(1, 6)

def play(get_rate):
    rate = get_rate("USD", "IDR")          # in real code: a slow web request
    return f"$10 is Rp {10 * rate:,.0f}"

# 1. pass a fake in: the simplest kind of test double
print(play(lambda base, target: 16_250))

# 2. patch a module function for the duration of a block
with mock.patch("random.randint", side_effect=[6, 5]):
    print("rolled", roll_dice())

# 3. a Mock records how it was called
fake = mock.Mock(return_value=15_900)
print(play(fake))
fake.assert_called_once_with("USD", "IDR")
print("called with", fake.call_args.args)
```
```output
$10 is Rp 162,500
rolled 11
$10 is Rp 159,000
called with ('USD', 'IDR')
```

Mock only the boundaries (network, clock, randomness, files); if a test mocks everything, it no longer tests your code.

## A testing habit

1. Before fixing a bug, write a test that fails because of it.
2. Fix the code until that test passes.
3. Run the whole suite to check nothing else broke.

The test then stays and stops the same bug from coming back. This is the heart of **test-driven development**, where you write the test before the code.

<!-- quiz -->
1. A test fails. What does that tell you for certain?
   - [ ] The function has a bug
   - [ ] The test has a bug
   - [x] The function and the test disagree, and you must find out which is right
   > A failing test only reports a disagreement; sometimes the expectation is wrong.
2. Why test edge cases such as 0, empty input or exact halves?
   - [x] Bugs are most likely at boundaries, where typical inputs never reach
   - [ ] Frameworks require at least one edge case
   - [ ] Edge cases run faster
   > In this lesson the typical case passed and the rounding edge found the bug.
3. What does `self.assertEqual(a, b)` add over `assert a == b` in unittest?
   - [ ] It is the only way to compare numbers
   - [x] On failure it reports both values, such as `499 != 500`
   - [ ] It retries the test
   > Seeing the actual value is usually enough to locate the bug.
4. When is mocking appropriate?
   - [ ] For every function the code calls
   - [x] For things outside your control, like network calls, the clock or random numbers
   - [ ] Only for code you did not write
   > Mocking everything means the test no longer checks your real code.
<!-- /quiz -->
