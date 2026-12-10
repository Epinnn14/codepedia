---
title: Variables, values and types
level: beginner
minutes: 20
summary: Names that point at values, the built-in types (int, float, str, bool, None), converting between them, and how Python checks types while the program runs.
---

## A variable is a name for a value

`=` gives a name to a value. After `count = 3`, the name `count` refers to the value `3` until you assign something else to it. There is no separate declaration and no type to write: the first assignment creates the name.

```python run
count = 3
price = 4.50
city = "Bandung"
print(count, price, city)

count = count + 1   # read the old value, add one, store the result
print(count)
```
```output
3 4.5 Bandung
4
```

Read `count = count + 1` right to left: Python first works out `count + 1` using the current value, then makes `count` refer to the result. `=` means "assign", not "equals"; comparing uses `==` (next lesson).

## Names point at objects

<!-- diagram: names-objects -->

In Python every value is an *object* living somewhere in memory, and a variable is a label attached to it. Two names can point at the same object; assigning a new value moves the label, it does not change the object. This model matters later when you work with lists (see [Memory, references and mutability](#/python/memory)).

## The basic types

| Type | Example values | Used for |
|---|---|---|
| `int` | `0`, `-7`, `10_000_000` | whole numbers of any size |
| `float` | `3.14`, `-0.5`, `1e6` | numbers with a fractional part |
| `str` | `"hello"`, `''` | text |
| `bool` | `True`, `False` | yes or no |
| `NoneType` | `None` | "no value here" |

`type()` tells you the type of a value. Python ints never overflow: they grow as big as memory allows. Underscores in number literals are only there to make them readable.

```python run
print(type(42), type(3.0), type("42"), type(True), type(None))
print(2 ** 100)
print(10_000_000 + 1)
```
```output
<class 'int'> <class 'float'> <class 'str'> <class 'bool'> <class 'NoneType'>
1267650600228229401496703205376
10000001
```

## Dynamic typing

Python is **dynamically typed**: a name has no fixed type, the *value* does. The same name may hold an int now and a string later. Python checks types while the program runs, when an operation actually happens, and raises a `TypeError` if the types do not fit.

```python run
x = 10
print(x, type(x))
x = "ten"
print(x, type(x))
print("total: " + 5)
```
```output
10 <class 'int'>
ten <class 'str'>
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    print("total: " + 5)
          ~~~~~~~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

Python does not guess that you wanted `"total: 5"`. It is also **strongly typed**: it refuses to mix a string and a number silently, unlike JavaScript.

## Converting between types

Call the type like a function to convert: `int()`, `float()`, `str()`, `bool()`. This is how you turn text typed by a user into a number.

```python run
age_text = "17"
age = int(age_text)
print(age + 1)
print(float("2.5") * 2)
print(str(99) + " bottles")
print(int(7.9))          # int() cuts off the fraction, it does not round
print(round(7.9))
print(bool(0), bool(""), bool("no"), bool(3))
```
```output
18
5.0
99 bottles
7
8
False False True True
```

`bool()` shows Python's idea of *truthiness*: `0`, `0.0`, the empty string, empty collections and `None` are false; almost everything else is true. Converting text that is not a number fails with a `ValueError`, which you will learn to catch in [Errors and exceptions](#/python/errors).

## Naming rules and style

- Names use letters, digits and `_`, and cannot start with a digit: `total2` is fine, `2total` is not.
- Names are case-sensitive: `Score` and `score` are different variables.
- Python's style guide (PEP 8) uses `snake_case` for variables and functions, `UPPER_CASE` for constants and `CapWords` for classes.
- Pick names that say what the value means: `seconds_left` beats `s`.

Python has no `const` keyword. A name in capitals is a promise to other programmers that it will not change:

```python run
MAX_PLAYERS = 4
players, rounds = 3, 10          # several names at once
players, rounds = rounds, players  # swap without a temporary variable
print(players, rounds, MAX_PLAYERS)
```
```output
10 3 4
```

## Type hints

You may annotate a variable with its intended type. Python itself ignores the hint when running, but editors and checkers such as *mypy* use it to catch mistakes before the program runs.

```python run
name: str = "Ana"
score: int = 90
ratio: float = score / 100
print(name, score, ratio)
```
```output
Ana 90 0.9
```

<!-- quiz -->
1. After `a = 5` then `a = a * 2`, what is `a`?
   - [ ] `5`
   - [x] `10`
   - [ ] An error, because `a` appears on both sides
   > The right side is worked out first with the old value (5 × 2), then the name `a` is pointed at the result.
2. What does `int("3.7")` do?
   - [ ] Returns `3`
   - [ ] Returns `4`
   - [x] Raises a `ValueError`
   > `int()` only parses text that looks like a whole number. Use `int(float("3.7"))` to get `3`, or `round(float("3.7"))` to get `4`.
3. Which value is *falsy* in Python?
   - [ ] `"False"`
   - [x] `[]`
   - [ ] `-1`
   > Empty collections, zero, `""` and `None` are falsy. `"False"` is a non-empty string, so it is truthy.
4. What does "dynamically typed" mean?
   - [x] Types belong to values and are checked while the program runs
   - [ ] Python converts between types automatically whenever needed
   - [ ] Variables must be declared with a type before use
   > A name can refer to values of different types over time. Python still refuses invalid operations at run time, it just does not check them before running.
<!-- /quiz -->
