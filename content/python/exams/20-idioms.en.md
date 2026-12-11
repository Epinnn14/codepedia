---
title: Exam: Pythonic idioms
---

<!-- quiz -->
1. Which is the Pythonic way to loop with an index?
   - [ ] `for i in range(len(items)):`
   - [x] `for i, item in enumerate(items):`
   - [ ] `i = 0` and `while`
   > `enumerate` gives the index and the item together.
2. What does `zip(a, b)` do when `a` is longer than `b`?
   - [ ] Raises an error
   - [x] Stops at the shorter one
   - [ ] Fills with `None`
   > Pass `strict=True` when the lengths must match, or use `itertools.zip_longest` to fill.
3. What is a guard clause?
   - [x] An early `return` or `raise` for a special case, so the main path is not nested
   - [ ] A `try` around the whole function
   - [ ] A private variable
   > Handling special cases first keeps the main logic flat and readable.
4. What does `defaults | settings` do with two dicts?
   - [ ] Keeps only common keys
   - [x] Merges them; values from the right side win
   - [ ] Raises `TypeError`
   > Dict union (Python 3.9+) builds a new dict.
<!-- /quiz -->

<!-- task -->
## Rewrite in Pythonic style

The first line holds names, the second the matching scores (whole numbers), both separated by spaces. Print each name with its rank and score as `1. Ana 95`, from the highest score to the lowest (A to Z on ties). Then print `best: <name>` and `passed: <n>` (scores of 60 or more). Use `zip`, `enumerate`, `sorted` with a `key` and a generator expression; no index arithmetic.

```python starter
names = input().split()
scores = [int(x) for x in input().split()]
# your code here
```

```python solution
names = input().split()
scores = [int(x) for x in input().split()]
ranked = sorted(zip(names, scores, strict=True), key=lambda p: (-p[1], p[0]))
for rank, (name, score) in enumerate(ranked, start=1):
    print(f"{rank}. {name} {score}")
print(f"best: {ranked[0][0]}")
print(f"passed: {sum(1 for s in scores if s >= 60)}")
```

```tests
in:
Ana Budi Cici
95 58 95
out:
1. Ana 95
2. Cici 95
3. Budi 58
best: Ana
passed: 2
---
in:
Solo
60
out:
1. Solo 60
best: Solo
passed: 1
---
in:
d c b a
10 20 30 40
out:
1. a 40
2. b 30
3. c 20
4. d 10
best: a
passed: 0
```

<!-- explain -->
**Theory.** `zip` pairs items from two sequences, `enumerate(..., start=1)` numbers them, and tuple unpacking in the `for` header names each part. `sum(1 for ...)` counts items that pass a test without building a list.

**Practice.** `strict=True` turns a mismatched input into an error instead of silently dropping names. Sorting the pairs together keeps each score with its name; sorting the two lists separately would break the pairing.
<!-- /task -->

<!-- task -->
## Group with a dict comprehension

Read words until the input ends (any number per line). Group them by their first letter (lower case) and print one line per letter in alphabetical order, as `letter: words`, with the words sorted and without duplicates, separated by commas and spaces. Use `defaultdict(set)` or a dict comprehension, and the walrus operator is welcome.

```python starter
import sys
from collections import defaultdict

words = sys.stdin.read().lower().split()
# your code here
```

```python solution
import sys
from collections import defaultdict

words = sys.stdin.read().lower().split()
groups: defaultdict[str, set[str]] = defaultdict(set)
for w in words:
    groups[w[0]].add(w)
for letter in sorted(groups):
    print(f"{letter}: {', '.join(sorted(groups[letter]))}")
```

```tests
in:
apple Avocado banana
cherry apple
out:
a: apple, avocado
b: banana
c: cherry
---
in:
zeta
out:
z: zeta
---
in:
b a b a
out:
a: a
b: b
```

<!-- explain -->
**Theory.** `defaultdict(set)` creates an empty set the first time a key is used, so grouping needs no `if key in d` check. Sets drop duplicates; sorting turns them into an ordered list for printing.

**Practice.** Lower-case the text once, before splitting, so `Avocado` and `apple` land in the same group. Iterate over `sorted(groups)` to print letters in order; dictionaries keep insertion order, which is not alphabetical here.
<!-- /task -->
