---
title: Exam: Modules and packages
---

<!-- quiz -->
1. What is the difference between `import math` and `from math import sqrt`?
   - [ ] None at all
   - [x] The first gives the module name (`math.sqrt`), the second the function name directly (`sqrt`)
   - [ ] The second loads faster code
   > Both load the whole module once; they differ only in which names appear in your file.
2. What is `__name__` in a module that is imported?
   - [ ] `"__main__"`
   - [x] The module's name, such as `"shapes"`
   - [ ] `None`
   > Only the file you run directly gets `"__main__"`.
3. Which module gives you `Counter`, `defaultdict` and `deque`?
   - [ ] `itertools`
   - [x] `collections`
   - [ ] `functools`
   > `collections` holds the specialised containers.
4. Where do third-party packages usually come from?
   - [x] PyPI, installed with `pip`
   - [ ] They are always part of Python
   - [ ] `import` downloads them automatically
   > Install into a virtual environment with `python -m pip install name`.
<!-- /quiz -->

<!-- task -->
## Statistics

Read whole numbers on one line. Using the `statistics` module, print the mean with two decimals, the median, and the mode (the smallest one if several are equally common), each on its own line.

```python starter
import statistics

nums = [int(x) for x in input().split()]
# your code here
```

```python solution
import statistics

nums = [int(x) for x in input().split()]
print(f"{statistics.mean(nums):.2f}")
print(statistics.median(nums))
print(min(statistics.multimode(nums)))
```

```tests
in:
1 2 2 3 9
out:
3.40
2
2
---
in:
4 1 3 2
out:
2.50
2.5
1
---
in:
5
out:
5.00
5
5
---
in:
7 7 3 3 5
out:
5.00
5
3
```

<!-- explain -->
**Theory.** The standard library already solves common problems: `statistics.mean`, `median` and `multimode` are tested and handle edge cases. `import statistics` keeps the module name visible, so readers know where each function comes from.

**Practice.** `median` of an even count is the average of the middle two, which can be a float (`2.5`). `statistics.mode` returns the first mode it meets, so with ties use `multimode` and choose with `min`.
<!-- /task -->

<!-- task -->
## Day of the week

Read dates in the form `YYYY-MM-DD`, one per line, until the input ends. For each, print the English day of the week and the day of the year, like `Monday 229`. Use the `datetime` module.

```python starter
import sys
from datetime import date

for line in sys.stdin:
    # your code here
    pass
```

```python solution
import sys
from datetime import date

for line in sys.stdin:
    d = date.fromisoformat(line.strip())
    print(d.strftime("%A"), d.timetuple().tm_yday)
```

```tests
in:
2026-08-17
out:
Monday 229
---
in:
2024-12-31
out:
Tuesday 366
---
in:
2000-01-01
2023-03-01
out:
Saturday 1
Wednesday 60
```

<!-- explain -->
**Theory.** `datetime.date` understands calendars, leap years included: `date.fromisoformat` parses `YYYY-MM-DD`, `strftime("%A")` gives the weekday name, and `timetuple().tm_yday` the day of the year.

**Practice.** Computing weekdays by hand (Zeller's formula) is easy to get wrong; the module is tested. Strip the newline before parsing, because `fromisoformat` does not accept trailing whitespace.
<!-- /task -->
