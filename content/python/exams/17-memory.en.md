---
title: Exam: Memory, references and mutability
---

<!-- quiz -->
1. After `b = a` with `a` a list, what does `b.append(1)` change?
   - [ ] Only `b`
   - [x] The one list both names refer to
   - [ ] Nothing
   > Assignment never copies; both names are aliases for one list.
2. What does `copy.copy` (a shallow copy) of a list of lists share with the original?
   - [ ] Nothing
   - [x] The inner lists
   - [ ] Only the first item
   > Only the outer list is new. Use `copy.deepcopy` for full independence.
3. Why is `def add(item, items=[])` a bug?
   - [x] The default list is created once and shared by every call
   - [ ] Defaults cannot be lists
   - [ ] It is not a bug
   > Defaults are evaluated when `def` runs. Use `None` and create the list inside the function.
4. When is an object freed in CPython?
   - [ ] When `del` is called on any name
   - [x] When no references to it remain (or a cycle is collected)
   - [ ] Only when the program ends
   > Reference counting frees objects at once when the count reaches zero; the cycle collector handles groups that refer to each other.
<!-- /quiz -->

<!-- task -->
## Fix the shared default

The starter's `add_tag` uses a mutable default argument, so tags leak from one call into the next. Fix the function (keep its name and parameters) so each call without `tags` starts with a fresh list. Each input line holds tags separated by spaces; the program prints the list built for each line.

```python starter
import sys


def add_tags(new, tags=[]):
    # your code here
    for t in new:
        tags.append(t)
    return tags


for line in sys.stdin:
    print(add_tags(line.split()))
```

```python solution
import sys


def add_tags(new, tags=None):
    if tags is None:
        tags = []
    for t in new:
        tags.append(t)
    return tags


for line in sys.stdin:
    print(add_tags(line.split()))
```

```tests
in:
a b
c
out:
['a', 'b']
['c']
---
in:
x
y
z
out:
['x']
['y']
['z']
---
in:
one two three
out:
['one', 'two', 'three']
```

<!-- explain -->
**Theory.** A default value is evaluated once, when `def` runs, and stored with the function. A mutable default (a list) is therefore one shared object that every call keeps appending to.

**Practice.** The standard fix is `tags=None` plus `if tags is None: tags = []` inside the function, which creates a new list on each call. Compare with `is None`, not `== None` or `not tags`: an empty list passed on purpose should still be used.
<!-- /task -->

<!-- task -->
## Independent copies

The first line holds `rows cols`. Build a grid of zeros with that size, make a **deep** copy and a **shallow** copy of it, then set `deep[0][0] = 1`, `shallow[0][0] = 2` and append a new row of 9s to `shallow`. Print the original grid, the deep copy and the shallow copy, one per line, using `print`.

```python starter
import copy

rows, cols = map(int, input().split())
# your code here
```

```python solution
import copy

rows, cols = map(int, input().split())
grid = [[0] * cols for _ in range(rows)]
deep = copy.deepcopy(grid)
shallow = copy.copy(grid)
deep[0][0] = 1
shallow[0][0] = 2
shallow.append([9] * cols)
print(grid)
print(deep)
print(shallow)
```

```tests
in:
2 2
out:
[[2, 0], [0, 0]]
[[1, 0], [0, 0]]
[[2, 0], [0, 0], [9, 9]]
---
in:
1 3
out:
[[2, 0, 0]]
[[1, 0, 0]]
[[2, 0, 0], [9, 9, 9]]
---
in:
3 1
out:
[[2], [0], [0]]
[[1], [0], [0]]
[[2], [0], [0], [9]]
```

<!-- explain -->
**Theory.** A shallow copy creates a new outer list whose items are the **same** inner lists, so `shallow[0][0] = 2` also changes `grid`. Appending to `shallow` changes only the new outer list. A deep copy duplicates every level, so `deep` is fully independent.

**Practice.** Build the grid with a comprehension (`[[0] * cols for _ in range(rows)]`). `[[0] * cols] * rows` would put the **same** row object in every position, and a change to one row would appear in all of them.
<!-- /task -->
