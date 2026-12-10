---
title: Memory, references and mutability
level: advanced
minutes: 30
summary: How names refer to objects, aliasing, mutable and immutable types, is versus ==, shallow and deep copies, the mutable default argument trap, and how Python frees memory.
---

## Names refer to objects

A Python variable does not hold a value in a box. It is a **name that refers to an object** somewhere in memory. Assignment `b = a` does not copy anything: it attaches a second name to the same object. Two names for one object are called **aliases**.

```python run
a = [1, 2, 3]
b = a                 # same list, second name
b.append(4)
print(a)              # changed through b
print(a is b, id(a) == id(b))

b = [9]               # rebinding b moves the name; a is untouched
print(a, b, a is b)
```
```output
[1, 2, 3, 4]
True True
[1, 2, 3, 4] [9] False
```

`id(x)` is a number unique to an object while it exists. `a is b` asks "same object?"; `a == b` asks "equal value?".

## Mutable and immutable

**Immutable** objects cannot change after creation: `int`, `float`, `str`, `tuple`, `frozenset`, `bool`, `None`. Operations on them build new objects. **Mutable** objects change in place: `list`, `dict`, `set`, and most objects of your own classes. Aliasing only surprises you with mutable objects.

```python run
s = "cat"
t = s
t += "s"              # builds a new string and rebinds t
print(s, t)

nums = [1, 2]
same = nums
same += [3]           # list += extends the SAME list in place
print(nums, same)

point = (1, [2, 3])   # a tuple cannot change, but the list inside it can
point[1].append(4)
print(point)
```
```output
cat cats
[1, 2, 3] [1, 2, 3]
(1, [2, 3, 4])
```

Only immutable values (and tuples of them) can be dictionary keys or set members, because their hash must never change.

## Functions receive references

Passing an argument binds the parameter name to the caller's object. A function that **mutates** a list changes the caller's list; a function that **reassigns** its parameter only moves its own name.

```python run
def add_item(basket, item):
    basket.append(item)       # mutates the caller's list

def replace(basket):
    basket = ["new"]          # rebinds the local name only

shopping = ["milk"]
add_item(shopping, "bread")
replace(shopping)
print(shopping)
```
```output
['milk', 'bread']
```

## Shallow and deep copies

To get an independent list, copy it. A **shallow copy** (`list(x)`, `x.copy()`, `x[:]`, `copy.copy(x)`) is a new outer container that still refers to the same inner objects. A **deep copy** (`copy.deepcopy`) copies everything, all the way down.

<!-- diagram: shallow-copy -->

```python run
import copy

grid = [[0, 0], [0, 0]]
shallow = grid.copy()
deep = copy.deepcopy(grid)

shallow[0][0] = 1        # inner list is shared with grid
shallow.append([7, 7])   # outer list is not
deep[1][1] = 9

print("grid   ", grid)
print("shallow", shallow)
print("deep   ", deep)

row = [0] * 3
bad = [row] * 2          # two references to ONE row
good = [[0] * 3 for _ in range(2)]
bad[0][0] = 5
good[0][0] = 5
print(bad, good)
```
```output
grid    [[1, 0], [0, 0]]
shallow [[1, 0], [0, 0], [7, 7]]
deep    [[0, 0], [0, 9]]
[[5, 0, 0], [5, 0, 0]] [[5, 0, 0], [0, 0, 0]]
```

`[[0] * 3] * 2` is a classic bug: the outer `*` repeats the reference, not the row. Build nested lists with a comprehension.

## The mutable default argument

Default values are evaluated **once**, when `def` runs, not on every call. A mutable default is therefore shared by every call that does not pass the argument.

```python run
def add_tag(tag, tags=[]):          # one list, created once
    tags.append(tag)
    return tags

print(add_tag("a"))
print(add_tag("b"))                 # surprise: still the same list

def add_tag_fixed(tag, tags=None):
    if tags is None:
        tags = []                    # a fresh list for each call
    tags.append(tag)
    return tags

print(add_tag_fixed("a"), add_tag_fixed("b"))
```
```output
['a']
['a', 'b']
['a'] ['b']
```

Use `None` as the default and create the object inside the function.

## is versus ==

Use `==` to compare values. Use `is` only for identity, which in practice means `x is None` (there is exactly one `None`). Small integers and short strings are sometimes cached, so `is` may appear to work on them and then fail on other values.

```python run
a = [1, 2]
b = [1, 2]
print(a == b, a is b)

x = 10 ** 3
y = int("1000")
print(x == y, x is y)

value = None
print(value is None)
```
```output
True False
True False
True
```

## How memory is freed

Python counts the references to each object. When the count drops to zero (the last name is deleted or rebound, or a container holding it is freed), the object's memory is released immediately. A separate **cycle collector** finds groups of objects that only refer to each other. You almost never free memory yourself; `del name` removes a name, not necessarily the object.

```python run
import sys

class Node:
    def __init__(self, name):
        self.name = name
    def __del__(self):
        print(f"freeing {self.name}")

a = Node("A")
b = a
print("references to A:", sys.getrefcount(a) - 1)   # minus the argument itself
del a
print("deleted name a; b still holds it")
b = None
print("after b = None")
print(sys.getsizeof([]), sys.getsizeof([1, 2, 3]), "bytes for the list objects")
```
```output
references to A: 2
deleted name a; b still holds it
freeing A
after b = None
28 44 bytes for the list objects
```

`sys.getsizeof` measures only the container itself, not the objects it refers to, and the exact numbers vary between Python versions and platforms. Python in this page is a 32-bit build, so it reports smaller sizes than a typical 64-bit computer (56 and 88 bytes there).

<!-- quiz -->
1. After `b = a` where `a` is a list, what does `b.append(1)` do?
   - [ ] Changes only `b`, because `b` is a copy
   - [x] Changes the one list that both names refer to
   - [ ] Raises an error because lists cannot be shared
   > Assignment never copies; it binds another name to the same object.
2. What does `grid.copy()` copy for a list of lists?
   - [x] Only the outer list; the inner lists are shared
   - [ ] Every list, all the way down
   - [ ] Nothing; it returns the same object
   > That is a shallow copy. Use `copy.deepcopy` for full independence.
3. Why is `def f(items=[])` a trap?
   - [ ] Lists are not allowed as defaults
   - [ ] The list is recreated and cleared on each call
   - [x] The default list is created once and shared by every call
   > Defaults are evaluated when `def` runs. Use `None` and create the list inside.
4. When should you use `is` instead of `==`?
   - [ ] To compare numbers faster
   - [x] To check identity, typically `x is None`
   - [ ] To compare strings
   > `==` compares values; `is` asks whether two names refer to the same object.
<!-- /quiz -->
