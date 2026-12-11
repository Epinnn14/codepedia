---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. Which block runs only if the `try` block raised nothing?
   - [ ] `except`
   - [x] `else`
   - [ ] `finally`
   > `else` runs on success, `finally` always runs, `except` runs on a matching error.
2. Why should custom exceptions inherit from `Exception`?
   - [x] So `except Exception` and your own base class can catch them
   - [ ] Because Python forbids other classes
   - [ ] To make them faster
   > Exceptions form a hierarchy; inheriting from `Exception` (not `BaseException`) puts yours where normal error handling expects them.
3. What does `raise ValueError("bad") from e` add?
   - [ ] It hides `e`
   - [x] It records `e` as the cause, shown in the traceback
   - [ ] It retries
   > Chaining keeps the original error visible while giving the caller a clearer message.
4. What is wrong with a bare `except:` around a whole program?
   - [ ] Nothing
   - [x] It also swallows bugs and even Ctrl+C, hiding real problems
   - [ ] It is a syntax error
   > Catch the specific exceptions you can handle and let the rest surface.
<!-- /quiz -->

<!-- task -->
## Robust number parsing

Read lines until the input ends. Each line should hold a whole number. Print the sum of the valid numbers on the first line and the count of invalid lines on the second. Use `try`/`except ValueError`, not string checks. Blank lines count as invalid.

```python starter
import sys

total = 0
bad = 0
for line in sys.stdin:
    # your code here
    pass
print(total)
print(bad)
```

```python solution
import sys

total = 0
bad = 0
for line in sys.stdin:
    try:
        total += int(line)
    except ValueError:
        bad += 1
print(total)
print(bad)
```

```tests
in:
10
20
abc
-5
out:
25
1
---
in:
x
y
out:
0
2
---
in:
7

3.5
 8 
out:
15
2
---
in:
100
out:
100
0
```

<!-- explain -->
**Theory.** `int()` raises `ValueError` for text that is not a whole number, including `3.5` and an empty line, and it ignores surrounding spaces and the newline. EAFP ("easier to ask forgiveness than permission") means trying the conversion and handling the failure.

**Practice.** Keep the `try` block tiny: only the line that can fail. Catch `ValueError` specifically, so a real bug such as a typo in a variable name still shows up.
<!-- /task -->

<!-- task -->
## Safe calculator

Each line holds `a op b` with whole numbers and `op` one of `+ - * /`. Print the result of each line (for `/` print the float result with two decimals). Instead of crashing, print `error: division by zero` for a zero divisor, `error: bad number` when a or b is not a whole number, and `error: unknown operator` for any other operator.

```python starter
import sys


def calc(a: int, op: str, b: int):
    # your code here
    return 0


for line in sys.stdin:
    x, op, y = line.split()
    print(calc(int(x), op, int(y)))
```

```python solution
import sys


class UnknownOperator(Exception):
    pass


def calc(a: int, op: str, b: int) -> str:
    if op == "+":
        return str(a + b)
    if op == "-":
        return str(a - b)
    if op == "*":
        return str(a * b)
    if op == "/":
        return f"{a / b:.2f}"
    raise UnknownOperator(op)


for line in sys.stdin:
    x, op, y = line.split()
    try:
        print(calc(int(x), op, int(y)))
    except ZeroDivisionError:
        print("error: division by zero")
    except ValueError:
        print("error: bad number")
    except UnknownOperator:
        print("error: unknown operator")
```

```tests
in:
6 * 7
7 / 2
out:
42
3.50
---
in:
1 / 0
out:
error: division by zero
---
in:
two + 2
5 % 2
9 - 12
out:
error: bad number
error: unknown operator
-3
---
in:
10 / 4
0 - 0
out:
2.50
0
```

<!-- explain -->
**Theory.** Different failures raise different exception types: `ZeroDivisionError` from `/`, `ValueError` from `int()`. A custom exception (`UnknownOperator`) gives your own error case a name the caller can catch. Several `except` clauses handle each case differently.

**Practice.** Let `calc` report problems by raising, and decide how to print them in one place (the loop). Note that `int(x)` runs before `calc` is called, so the `ValueError` comes from the conversion; keep it inside the `try`.
<!-- /task -->
