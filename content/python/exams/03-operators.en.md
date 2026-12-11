---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `17 // 5` and `17 % 5`?
   - [x] 3 and 2
   - [ ] 3.4 and 2
   - [ ] 2 and 3
   > `//` is floor division (how many whole times), `%` is the remainder: 17 = 3 × 5 + 2.
2. What does `0.1 + 0.2 == 0.3` give?
   - [ ] `True`
   - [x] `False`
   - [ ] An error
   > Binary floats cannot store 0.1 exactly, so the sum is 0.30000000000000004. Compare floats with `math.isclose`.
3. What is `2 + 3 * 4 ** 2`?
   - [ ] 400
   - [x] 50
   - [ ] 98
   > `**` binds tightest (16), then `*` (48), then `+` (50).
4. Why is `x != 0 and 10 / x > 1` safe when `x` is 0?
   - [x] `and` stops at the first false part, so the division never runs
   - [ ] Python ignores division by zero inside `and`
   - [ ] It is not safe
   > This is short-circuit evaluation: when the left side of `and` is false, the result is already known.
<!-- /quiz -->

<!-- task -->
## Minutes to hours

Read a number of minutes (a whole number, 0 or more) and print the hours and the remaining minutes, separated by a space.

```text
input: 135     output: 2 15
```

```python starter
minutes = int(input())
# your code here
```

```python solution
minutes = int(input())
print(minutes // 60, minutes % 60)
```

```tests
in:
135
out:
2 15
---
in:
59
out:
0 59
---
in:
60
out:
1 0
---
in:
0
out:
0 0
---
in:
1441
out:
24 1
```

<!-- explain -->
**Theory.** `//` and `%` always go together: `a == (a // b) * b + a % b`. Here `//` counts whole hours and `%` gives the minutes that are left.

**Practice.** `minutes / 60` gives a float such as `2.25`, which is not what is asked. `divmod(minutes, 60)` returns both numbers at once: `h, m = divmod(minutes, 60)`.
<!-- /task -->

<!-- task -->
## Leap year

Read a year and print `True` if it is a leap year, otherwise `False`. A year is a leap year if it is divisible by 4, except years divisible by 100, which are leap years only when they are also divisible by 400.

```python starter
year = int(input())
# your code here
```

```python solution
year = int(input())
print(year % 4 == 0 and (year % 100 != 0 or year % 400 == 0))
```

```tests
in:
2024
out:
True
---
in:
1900
out:
False
---
in:
2000
out:
True
---
in:
2023
out:
False
---
in:
2100
out:
False
```

<!-- explain -->
**Theory.** `n % k == 0` means "n is divisible by k". Comparisons give `True` or `False`, and `and`/`or` combine them; printing a boolean shows `True` or `False`.

**Practice.** Write the rule exactly as stated and test the tricky years: 1900 (divisible by 100, not 400) is not a leap year, 2000 is. Without the brackets, `and` binds tighter than `or` and the meaning changes.
<!-- /task -->
