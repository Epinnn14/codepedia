---
title: Making decisions
level: beginner
minutes: 20
summary: if, elif and else, how indentation marks a block, truthy conditions, the one-line conditional expression, and choosing among many cases with match.
---

## if, elif, else

`if` runs a block only when its condition is true. `elif` ("else if") tries another condition, and `else` catches everything left. Python checks them top to bottom and runs **only the first** block whose condition holds.

```python run stdin="74\n"
score = int(input("Score: "))

if score >= 85:
    grade = "A"
elif score >= 70:
    grade = "B"
elif score >= 55:
    grade = "C"
else:
    grade = "D"

print("Grade:", grade)
```
```output
Score: 74
Grade: B
```

Try 90, 55 and 10 in the Input box. A score of 90 is also `>= 70`, but the `elif` is never checked because the first branch already matched.

## Indentation is the syntax

The colon at the end of `if score >= 85:` opens a block, and the block is every following line indented further. Most languages use braces for this; in Python the indentation *is* the structure, so it must be consistent. The convention is four spaces.

```python run
temperature = 31
if temperature > 30:
    print("Hot day")
    print("Drink water")   # still inside the if
print("Done")               # back at the outer level: always runs
```
```output
Hot day
Drink water
Done
```

Mixing indentation levels by accident is an error Python reports before running anything:

```python run
if True:
    print("one")
      print("two")
```
```output
  File "main.py", line 3
    print("two")
IndentationError: unexpected indent
```

## Conditions are truthy or falsy

A condition does not have to be a `bool`. Python asks whether the value is *truthy*: empty strings, empty lists, `0` and `None` count as false. This makes checks for "is there anything?" short.

```python run
cart = []
name = "Dimas"
if not cart:
    print("Your cart is empty")
if name:
    print("Hello,", name)
```
```output
Your cart is empty
Hello, Dimas
```

## Combining and nesting

Join conditions with `and`, `or` and `not` (see [Operators and expressions](#/python/operators)). Deeply nested `if`s are hard to read; often one combined condition, or returning early from a function, is clearer.

```python run
age, has_ticket = 19, True
if age >= 18 and has_ticket:
    print("Welcome in")
elif age >= 18:
    print("Please buy a ticket")
else:
    print("Adults only")
```
```output
Welcome in
```

## The conditional expression

For choosing between two *values*, Python has a one-line form: `value_if_true if condition else value_if_false`.

```python run
items = 1
print(f"{items} {'item' if items == 1 else 'items'}")
n = -4
sign = "negative" if n < 0 else "zero or positive"
print(sign)
```
```output
1 item
negative
```

Use it for short choices; for anything with side effects or several steps, a normal `if` is clearer.

## match: many cases

`match` (Python 3.10 and later) compares one value against several *patterns*. `case _` is the catch-all. Patterns can match several literals with `|`, unpack sequences and add a guard with `if`.

```python run
def describe(command):
    match command.split():
        case ["quit" | "exit"]:
            return "Goodbye"
        case ["add", item]:
            return f"Adding {item}"
        case ["add", *items]:
            return f"Adding {len(items)} things"
        case ["move", direction] if direction in ("left", "right"):
            return f"Moving {direction}"
        case _:
            return "Unknown command"

for c in ["add milk", "add eggs bread", "move left", "move up", "exit"]:
    print(f"{c!r:18} -> {describe(c)}")
```
```output
'add milk'         -> Adding milk
'add eggs bread'   -> Adding 2 things
'move left'        -> Moving left
'move up'          -> Unknown command
'exit'             -> Goodbye
```

`match` is *structural pattern matching*, more powerful than the `switch` of C or Java: it looks at the shape of the data, not only at equality. For a simple lookup from a value to a result, a dictionary is often enough (see [Maps, dictionaries and sets](#/python/maps-sets)).

<!-- quiz -->
1. With `x = 15`, what does this print? `if x > 10: print("A")` then `elif x > 5: print("B")`
   - [x] `A`
   - [ ] `A` and `B`
   - [ ] `B`
   > Only the first true branch runs; `elif` is skipped once a branch has matched.
2. What decides which lines belong to an `if` block in Python?
   - [ ] Curly braces
   - [x] Indentation after the colon
   - [ ] A closing `end` keyword
   > The block is the run of lines indented deeper than the `if` line. That is why consistent indentation matters.
3. Which value makes `if value:` skip its block?
   - [ ] `"0"`
   - [ ] `[0]`
   - [x] `0.0`
   > Zero of any number type is falsy. `"0"` and `[0]` are non-empty, so they are truthy.
4. In `match`, what does `case _:` do?
   - [ ] Matches only `None`
   - [x] Matches anything that the cases above did not
   - [ ] Matches an underscore character
   > `_` is the wildcard pattern. Put it last, like `else`.
<!-- /quiz -->
