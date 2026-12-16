---
title: Logic and truth tables
minutes: 25
summary: Statements that are true or false, and, or, not and implication, truth tables built by a program, De Morgan's laws for simplifying conditions, and "for all" and "there exists" as all() and any().
---

## Statements and connectives

Logic is about **statements** that are either true or false, and how they combine. Every `if` you write is logic, so knowing the rules lets you write conditions that are correct and simple.

| Connective | Python | True when |
| --- | --- | --- |
| not p | `not p` | p is false |
| p and q | `p and q` | both are true |
| p or q | `p or q` | at least one is true |
| p implies q | `(not p) or q` | p is false, or q is true |

## Truth tables by program

A **truth table** lists every combination of inputs. With two statements there are 2 × 2 = 4 rows; a program can write them all:

```python run
from itertools import product

print(" p     q     p and q  p or q  p implies q")
for p, q in product([True, False], repeat=2):
    implies = (not p) or q
    print(f" {p!s:5} {q!s:5} {p and q!s:8} {p or q!s:7} {implies}")
```
```output
 p     q     p and q  p or q  p implies q
 True  True  True     True    True
 True  False False    True    False
 False True  False    True    True
 False False False    False   True
```

**Implication** surprises people: "if it rains, the ground is wet" is only false when it rains and the ground is dry. When it does not rain, the statement makes no claim, so it counts as true.

## Equivalent conditions: De Morgan's laws

Two conditions are **equivalent** when they agree on every row. De Morgan's laws say how `not` moves inside a bracket, flipping `and` and `or`:

- `not (a and b)` is the same as `(not a) or (not b)`
- `not (a or b)` is the same as `(not a) and (not b)`

A program can check this for every case, which is exactly what a proof by truth table is:

```python run
from itertools import product

same_1 = all((not (a and b)) == ((not a) or (not b)) for a, b in product([True, False], repeat=2))
same_2 = all((not (a or b)) == ((not a) and (not b)) for a, b in product([True, False], repeat=2))
print(same_1, same_2)

age, member = 15, False
# "not (adult and member)" is easier to read as "not adult or not member"
print(not (age >= 18 and member), age < 18 or not member)
```
```output
True True
True True
```

This is how you simplify a tangled `if not (...)`: push the `not` inside and flip each `and`/`or`.

## For all, and there exists

"Every score is at least 50" is a statement about all elements: **for all** (∀). "Some score is 100" says **there exists** (∃) one. Python has both:

```python run
scores = [72, 88, 95, 64]
print(all(s >= 50 for s in scores))   # for all
print(any(s == 100 for s in scores))  # there exists
print(not all(s >= 70 for s in scores), any(s < 70 for s in scores))  # De Morgan again
```
```output
True
False
True True
```

`all([])` is `True` and `any([])` is `False`: a claim about every element of an empty list has no counterexample. Remember this when an empty list reaches your `if`.

<!-- quiz -->
1. When is `p and q` true?
   - [x] Only when both p and q are true
   - [ ] When at least one is true
   - [ ] When exactly one is true
   > and needs both; or needs at least one.
2. "If it rains, I take an umbrella." It does not rain and I take an umbrella. Is the statement false?
   - [ ] Yes
   - [x] No: an implication is only false when the condition holds and the result does not
   - [ ] It cannot be decided
   > p implies q is false only for p true and q false.
3. Which condition is equivalent to `not (x > 0 and y > 0)`?
   - [ ] `x <= 0 and y <= 0`
   - [x] `x <= 0 or y <= 0`
   - [ ] `x > 0 or y > 0`
   > De Morgan: not moves inside and flips and into or.
4. What is `all(x > 0 for x in [])`?
   - [x] True
   - [ ] False
   - [ ] An error
   > There is no element that breaks the claim, so it holds.
<!-- /quiz -->
