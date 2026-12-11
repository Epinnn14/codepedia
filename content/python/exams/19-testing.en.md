---
title: Exam: Testing
---

<!-- quiz -->
1. A test fails. What do you know for sure?
   - [ ] The code is wrong
   - [x] The code and the test disagree
   - [ ] The test is wrong
   > Either side can be wrong; read the expected and actual values and decide.
2. Why should `assert` not validate user input in real programs?
   - [ ] It is slow
   - [x] Python skips asserts when run with `-O`
   - [ ] It cannot compare strings
   > Raise `ValueError` for bad input; keep `assert` for checks during development and in tests.
3. What does `pytest.mark.parametrize` do?
   - [x] Runs one test function with many input sets
   - [ ] Makes tests run in parallel
   - [ ] Skips a test
   > Each parameter set becomes its own test case with its own pass or fail.
4. What should you mock in a unit test?
   - [ ] Everything the function calls
   - [x] Things outside your control: network, clock, randomness
   - [ ] Nothing ever
   > Mock the boundaries so results are repeatable, but keep your own logic real.
<!-- /quiz -->

<!-- task -->
## Make the tests pass

The starter has a function `slugify(title)` with a bug, plus tests written with `assert`. A slug is the title in lower case, with every run of characters that are not letters or digits replaced by one `-`, and no `-` at the start or end. Fix the function so all tests pass; the program then prints `all tests pass` and the slug of the input line.

```python starter
import re


def slugify(title):
    # your code here
    return title.lower().replace(" ", "-")


assert slugify("Hello World") == "hello-world"
assert slugify("  Python 3.14: what's new?  ") == "python-3-14-what-s-new"
assert slugify("a--b") == "a-b"
assert slugify("!!!") == ""
print("all tests pass")
print(slugify(input()))
```

```python solution
import re


def slugify(title):
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower())
    return slug.strip("-")


assert slugify("Hello World") == "hello-world"
assert slugify("  Python 3.14: what's new?  ") == "python-3-14-what-s-new"
assert slugify("a--b") == "a-b"
assert slugify("!!!") == ""
print("all tests pass")
print(slugify(input()))
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
?! ?!
out:
all tests pass
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Theory.** Tests written as `assert` lines describe the expected behaviour precisely; each failing assert points at a case the code does not handle yet. The edge cases (leading spaces, punctuation, repeated separators, nothing left) are where the original one-line version breaks.

**Practice.** The regular expression `[^a-z0-9]+` matches one or more characters that are not lower-case letters or digits, and `re.sub` replaces each run with a single `-`; `strip("-")` removes dashes at both ends. Note that `é` is not in `a-z`, so it becomes a separator; supporting accents would be a new requirement with new tests.
<!-- /task -->

<!-- task -->
## Test with a fake clock

`greeting(now)` must return `Good morning` from 05:00 to 11:59, `Good afternoon` from 12:00 to 17:59 and `Good evening` otherwise. It takes the current time as a parameter (a `datetime.time`), so it can be tested without the real clock. Implement it. The program reads times as `HH:MM`, one per line, and prints the greeting for each.

```python starter
import sys
from datetime import time


def greeting(now: time) -> str:
    # your code here
    return ""


for line in sys.stdin:
    print(greeting(time.fromisoformat(line.strip())))
```

```python solution
import sys
from datetime import time


def greeting(now: time) -> str:
    if time(5, 0) <= now < time(12, 0):
        return "Good morning"
    if time(12, 0) <= now < time(18, 0):
        return "Good afternoon"
    return "Good evening"


for line in sys.stdin:
    print(greeting(time.fromisoformat(line.strip())))
```

```tests
in:
07:30
out:
Good morning
---
in:
11:59
12:00
17:59
18:00
out:
Good morning
Good afternoon
Good afternoon
Good evening
---
in:
04:59
05:00
00:00
out:
Good evening
Good morning
Good evening
```

<!-- explain -->
**Theory.** A function that reads the clock itself gives a different answer every time it runs, so it cannot be tested reliably. Passing the time in as a parameter (dependency injection) makes the result depend only on the input, which tests can control.

**Practice.** Write the ranges as half-open intervals (`start <= now < end`), so 11:59 and 12:00 fall on the correct sides with no gaps or overlaps. `datetime.time` objects compare in time order, which keeps the code readable.
<!-- /task -->
