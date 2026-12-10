---
title: Operators and expressions
level: beginner
minutes: 20
summary: Arithmetic, the two kinds of division, comparisons that chain, and/or/not with short-circuiting, membership with in, and why 0.1 + 0.2 is not exactly 0.3.
---

## Arithmetic

An *expression* is anything Python can work out to a value: `2 + 3`, `price * 1.11`, `len(name) > 3`. The arithmetic operators are:

| Operator | Meaning | `7 ? 2` gives |
|---|---|---|
| `+` `-` `*` | add, subtract, multiply | `9`, `5`, `14` |
| `/` | true division, always a float | `3.5` |
| `//` | floor division, rounds down | `3` |
| `%` | remainder (modulo) | `1` |
| `**` | power | `49` |

```python run
print(7 / 2, 7 // 2, 7 % 2, 7 ** 2)
print(6 / 3)            # / always gives a float, even when it divides evenly
print(-7 // 2, -7 % 2)  # // rounds towards minus infinity
minutes = 135
print(minutes // 60, "h", minutes % 60, "min")
```
```output
3.5 3 1 49
2.0
-4 1
2 h 15 min
```

`//` and `%` belong together: for any numbers, `a == (a // b) * b + a % b`. That is why `-7 // 2` is `-4` (not `-3`) and the remainder is `1`. The last line shows the everyday use: splitting minutes into hours and minutes.

## Precedence

Python follows the usual mathematical order: `**` first, then `*`, `/`, `//`, `%`, then `+` and `-`. Operators of the same level go left to right, except `**`, which goes right to left. When in doubt, add parentheses: they cost nothing and make the intent obvious.

```python run
print(2 + 3 * 4)
print((2 + 3) * 4)
print(2 ** 3 ** 2)    # 2 ** (3 ** 2) = 2 ** 9
print(-2 ** 2)        # -(2 ** 2): the power binds tighter than the minus
```
```output
14
20
512
-4
```

## Updating a variable

`x += 5` is short for `x = x + 5`. Every arithmetic operator has this form: `-=`, `*=`, `/=`, `//=`, `%=`, `**=`. Python has no `++` or `--`.

```python run
score = 10
score += 5
score *= 2
score -= 1
print(score)
```
```output
29
```

## Comparisons

Comparisons give a `bool`: `==` (equal), `!=` (not equal), `<`, `<=`, `>`, `>=`. Python lets you chain them the way you would write them in maths.

```python run
age = 16
print(age >= 13, age == 18, age != 18)
print(13 <= age < 20)     # same as 13 <= age and age < 20
print("apple" < "banana")  # strings compare letter by letter
print(1 == 1.0)
```
```output
True False True
True
True
True
```

## and, or, not

`and` is true only if both sides are true; `or` if at least one is; `not` flips a value. Both `and` and `or` **short-circuit**: they stop as soon as the answer is known, and they return one of the operands rather than a plain `True` or `False`.

```python run
logged_in = True
is_admin = False
print(logged_in and is_admin, logged_in or is_admin, not is_admin)

name = ""
print(name or "guest")     # or returns the first truthy value
items = []
print(len(items) > 0 and items[0])  # items[0] never runs, so no error
```
```output
False True True
guest
False
```

`name or "guest"` is a common idiom for a default value. The last line shows why short-circuiting matters: the right side would fail on an empty list, but it is never evaluated.

## Membership and identity

`in` asks whether a value is inside a string or collection. `is` asks whether two names refer to the *same object*; use it only for `None`, and use `==` to compare values.

```python run
print("py" in "python", "z" not in "python")
print(3 in [1, 2, 3])
result = None
print(result is None)
```
```output
True True
True
True
```

## Floats are approximate

Floats are stored in binary with about 15 to 17 significant digits, so many decimal fractions cannot be stored exactly. This is true in every language that uses IEEE 754 floating point, not a Python bug.

```python run
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
import math
print(math.isclose(0.1 + 0.2, 0.3))
print(round(0.1 + 0.2, 2))
```
```output
0.30000000000000004
False
True
0.3
```

Compare floats with `math.isclose`, and for money use whole numbers of the smallest unit (cents, rupiah) or the `decimal` module.

<!-- quiz -->
1. What is `17 // 5` and `17 % 5`?
   - [ ] `3.4` and `2`
   - [x] `3` and `2`
   - [ ] `3` and `0.4`
   > `//` is floor division (how many whole fives fit) and `%` is what is left over: 17 = 3 × 5 + 2.
2. What does `print("" or "N/A")` print?
   - [ ] `True`
   - [ ] an empty line
   - [x] `N/A`
   > `or` returns the first truthy operand. The empty string is falsy, so the result is `"N/A"`.
3. Why should you write `x is None` but `x == 5`?
   - [ ] They are the same; it is only style
   - [x] `is` checks for the same object, which is right for the single `None` object but not for comparing numbers or strings
   - [ ] `==` cannot compare with `None`
   > `==` compares values. There is exactly one `None` object, so identity is the precise test for it.
4. `0.1 + 0.2 == 0.3` is `False`. What is the right way to compare them?
   - [ ] Convert both sides to `int`
   - [x] `math.isclose(0.1 + 0.2, 0.3)`
   - [ ] Use `is` instead of `==`
   > Binary floating point cannot store 0.1 exactly, so tiny errors appear. Compare floats with a tolerance.
<!-- /quiz -->
