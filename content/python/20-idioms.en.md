---
title: Pythonic idioms
level: advanced
minutes: 30
summary: The habits that make Python code read naturally, from naming and truthiness to unpacking, enumerate and zip, comprehensions, guard clauses, type hints and dataclasses.
---

## What "Pythonic" means

Code is read far more often than it is written. **Pythonic** code uses the language's own features the way experienced Python programmers expect, so it is short without being clever. This lesson collects the habits that make the biggest difference, each shown as a before and after. Run `import this` in the IDE for the language's own design principles, "The Zen of Python".

## Naming and layout (PEP 8)

PEP 8 is Python's style guide. Most teams enforce it with a formatter such as `black` or `ruff format`, so you rarely argue about it.

| Kind | Style | Example |
| --- | --- | --- |
| variables, functions, modules | `snake_case` | `total_price`, `load_tasks()` |
| classes | `CapWords` | `ShoppingCart` |
| constants | `UPPER_SNAKE_CASE` | `MAX_RETRIES = 3` |
| internal, "do not touch" | leading underscore | `_cache` |

Use four spaces per indent, keep lines reasonably short, and choose names that say what a value **means** (`unpaid_invoices`, not `lst2`).

## Truthiness, unpacking and swapping

```python run
items = []
name = "  "

# before
if len(items) == 0:
    print("empty (len check)")
# after: empty collections, 0, "" and None are false
if not items:
    print("empty")
if not name.strip():
    print("blank name")

# unpacking instead of indexing
point = (3, 4)
x, y = point
first, *middle, last = [1, 2, 3, 4, 5]
print(x, y, first, middle, last)

# swap without a temporary variable
a, b = 1, 2
a, b = b, a
print(a, b)

# chained comparison
age = 25
print(18 <= age < 65)
```
```output
empty (len check)
empty
blank name
3 4 1 [2, 3, 4] 5
2 1
True
```

## Loop over things, not indexes

```python run
fruits = ["mango", "salak", "durian"]
prices = [15000, 8000, 60000]

# before
for i in range(len(fruits)):
    print(i + 1, fruits[i], prices[i])

# after
for number, (fruit, price) in enumerate(zip(fruits, prices), start=1):
    print(number, fruit, price)

print(dict(zip(fruits, prices)))
for fruit in reversed(sorted(fruits)):
    print(fruit, end=" ")
print()
```
```output
1 mango 15000
2 salak 8000
3 durian 60000
1 mango 15000
2 salak 8000
3 durian 60000
{'mango': 15000, 'salak': 8000, 'durian': 60000}
salak mango durian 
```

`zip` stops at the shortest input. Pass `strict=True` when the inputs must be the same length, so a mismatch raises an error instead of silently dropping data.

## Build collections with comprehensions and built-ins

```python run
words = ["Apple", "banana", "Cherry", "date", "Elderberry"]

# before
long_upper = []
for w in words:
    if len(w) > 5:
        long_upper.append(w.upper())
print(long_upper)

# after
print([w.upper() for w in words if len(w) > 5])
print({w[0].lower(): len(w) for w in words})
print(any(w.islower() for w in words), all(w.isalpha() for w in words))
print(", ".join(sorted(words, key=str.lower)))
print(max(words, key=len), sum(len(w) for w in words))
```
```output
['BANANA', 'CHERRY', 'ELDERBERRY']
['BANANA', 'CHERRY', 'ELDERBERRY']
{'a': 5, 'b': 6, 'c': 6, 'd': 4, 'e': 10}
True True
Apple, banana, Cherry, date, Elderberry
Elderberry 31
```

Build strings with `"".join(parts)` rather than `+=` in a loop. When a comprehension needs more than one `for` and one `if`, write a normal loop: clarity wins.

## Dictionaries the easy way

```python run
from collections import Counter, defaultdict

votes = ["red", "blue", "red", "green", "red", "blue"]

# before
counts = {}
for v in votes:
    if v in counts:
        counts[v] += 1
    else:
        counts[v] = 1
print(counts)

# after
print(Counter(votes).most_common(2))

by_letter = defaultdict(list)
for v in votes:
    by_letter[v[0]].append(v)
print(dict(by_letter))

settings = {"theme": "dark"}
print(settings.get("font", "IBM Plex Mono"))
defaults = {"theme": "light", "size": 14}
print(defaults | settings)          # merged; the right side wins
```
```output
{'red': 3, 'blue': 2, 'green': 1}
[('red', 3), ('blue', 2)]
{'r': ['red', 'red', 'red'], 'b': ['blue', 'blue'], 'g': ['green']}
IBM Plex Mono
{'theme': 'dark', 'size': 14}
```

## Guard clauses instead of deep nesting

Handle the special cases first and return early. The main path then reads straight down, without a staircase of `if`/`else`.

```python run
# before
def shipping_cost_nested(order):
    if order is not None:
        if order["items"]:
            if order["total"] >= 100_000:
                return 0
            else:
                return 15_000
        else:
            raise ValueError("empty order")
    else:
        raise ValueError("no order")

# after
def shipping_cost(order):
    if order is None:
        raise ValueError("no order")
    if not order["items"]:
        raise ValueError("empty order")
    if order["total"] >= 100_000:
        return 0
    return 15_000

for total in (50_000, 250_000):
    order = {"items": ["book"], "total": total}
    print(shipping_cost(order), shipping_cost_nested(order))
```
```output
15000 15000
0 0
```

## Type hints and dataclasses

**Type hints** document what a function takes and returns. Python ignores them at run time, but editors use them for autocompletion and tools such as `mypy` or `pyright` check them before you run anything. A `@dataclass` writes `__init__`, `__repr__` and `__eq__` for a class that mainly holds data.

```python run
from dataclasses import dataclass, field

@dataclass
class Task:
    title: str
    done: bool = False
    tags: list[str] = field(default_factory=list)   # never a shared [] default

def pending(tasks: list[Task]) -> list[str]:
    return [t.title for t in tasks if not t.done]

def find(tasks: list[Task], title: str) -> Task | None:
    return next((t for t in tasks if t.title == title), None)

tasks = [Task("write report", tags=["work"]), Task("buy rice", done=True)]
print(tasks[0])
print(pending(tasks))
print(find(tasks, "buy rice") == Task("buy rice", done=True))
print(find(tasks, "fly") is None)
```
```output
Task(title='write report', done=False, tags=['work'])
['write report']
True
True
```

## The walrus operator

`:=` assigns inside an expression. Use it when it removes a repeated call or an awkward loop, not everywhere.

```python run
commands = iter(["add milk", "add eggs", "", "add tea"])

while (line := next(commands)):          # stop at the first empty line
    print("got", line)

data = [3, 18, 7, 42, 5]
if (n := len(data)) > 3:
    print(f"{n} items, more than expected")
```
```output
got add milk
got add eggs
5 items, more than expected
```

## A checklist

- Names say what values mean; style follows PEP 8 (let a formatter do it).
- Loop over items with `enumerate` and `zip`, not over `range(len(...))`.
- Prefer comprehensions and built-ins (`sum`, `any`, `all`, `max(key=)`, `sorted(key=)`) for simple transforms.
- Use `with` for files and other resources; `pathlib` for paths; f-strings for formatting.
- Catch specific exceptions; return early for special cases.
- Use `None` as a default for mutable arguments; `dataclass` for data classes; type hints for public functions.
- Write a test before fixing a bug.

<!-- quiz -->
1. What is the Pythonic way to check that a list `items` is empty?
   - [ ] `if len(items) == 0:`
   - [x] `if not items:`
   - [ ] `if items == None:`
   > Empty collections are false, so `not items` reads naturally and works for any collection.
2. Which loop is Pythonic for printing numbered names?
   - [ ] `for i in range(len(names)): print(i + 1, names[i])`
   - [x] `for n, name in enumerate(names, start=1): print(n, name)`
   - [ ] `i = 0` and `while i < len(names):` with `i += 1`
   > enumerate gives the number and the item together, with no index arithmetic.
3. What does a guard clause do?
   - [x] Handles a special case first and returns or raises early, so the main path is not nested
   - [ ] Protects a variable from being changed
   - [ ] Catches every exception in a function
   > Early returns flatten a staircase of nested if/else blocks.
4. What do type hints change when the program runs?
   - [ ] They convert arguments to the hinted types
   - [ ] They raise TypeError on a wrong type
   - [x] Nothing; they are read by people, editors and checkers such as mypy
   > Python stores the hints but does not enforce them at run time.
<!-- /quiz -->
