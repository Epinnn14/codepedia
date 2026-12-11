---
title: Exam: Variables, values and types
---

<!-- quiz -->
1. After `x = 5` and then `x = x + 2`, what is `x`?
   - [ ] 5
   - [x] 7
   - [ ] An error: `x` cannot appear on both sides
   > The right side is evaluated first with the old value (5 + 2), then the name `x` is bound to the result.
2. What is `type(input())` when the user types `42`?
   - [ ] `int`
   - [x] `str`
   - [ ] `float`
   > `input()` always returns a string. Convert it with `int(...)` or `float(...)` before doing arithmetic.
3. What does `int("3.7")` do?
   - [ ] Returns 3
   - [ ] Returns 4
   - [x] Raises `ValueError`
   > `int()` on a string accepts only whole-number text. Use `int(float("3.7"))` to get 3, or `round(float(...))` to get 4.
4. Which name follows Python style for a variable?
   - [ ] `TotalPrice`
   - [x] `total_price`
   - [ ] `total-price`
   > Variables use `snake_case`. `CapWords` is for classes, and `-` is not allowed in names because it means minus.
<!-- /quiz -->

<!-- task -->
## Rectangle

Read the width and the height of a rectangle (two whole numbers, one per line). Print its area on the first line and its perimeter on the second.

```text
input:  4      output: 12
        3              14
```

```python starter
width = input()
height = input()
# your code here
```

```python solution
width = int(input())
height = int(input())
print(width * height)
print(2 * (width + height))
```

```tests
in:
4
3
out:
12
14
---
in:
10
10
out:
100
40
---
in:
1
250
out:
250
502
---
in:
0
7
out:
0
14
```

<!-- explain -->
**Theory.** `input()` gives text, so `"4" * "3"` is an error and `"4" + "3"` is `"43"`. Converting with `int()` turns the text into a number you can calculate with.

**Practice.** Convert as early as possible (`width = int(input())`), so every later line works with numbers. Brackets matter in the perimeter: `2 * width + height` is not the same as `2 * (width + height)`.
<!-- /task -->

<!-- task -->
## Celsius to Fahrenheit

Read a temperature in degrees Celsius (it may have decimals) and print it in Fahrenheit with exactly one decimal place. The formula is `F = C × 9 / 5 + 32`.

```text
input: 36.6     output: 97.9
```

```python starter
celsius = input()
# your code here
```

```python solution
celsius = float(input())
fahrenheit = celsius * 9 / 5 + 32
print(f"{fahrenheit:.1f}")
```

```tests
in:
36.6
out:
97.9
---
in:
100
out:
212.0
---
in:
-40
out:
-40.0
---
in:
0
out:
32.0
```

<!-- explain -->
**Theory.** `float()` accepts both `100` and `36.6`. Floats are stored in binary, so results can be like `97.88000000000001`; formatting with `:.1f` rounds to one decimal for display without changing the value.

**Practice.** Use `float`, not `int`: `int("36.6")` raises `ValueError`. The test expects `212.0`, not `212`, which is exactly what `:.1f` produces.
<!-- /task -->
