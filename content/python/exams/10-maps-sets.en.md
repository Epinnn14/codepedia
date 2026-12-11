---
title: Exam: Maps, dictionaries and sets
---

<!-- quiz -->
1. What does `d.get("x", 0)` return when `"x"` is not a key?
   - [ ] Raises `KeyError`
   - [x] `0`
   - [ ] `None`
   > `get` returns the default you give instead of raising `KeyError`.
2. Why can a list not be a dictionary key?
   - [ ] Lists are too slow
   - [x] Lists are mutable, so their hash could change
   - [ ] Keys must be strings
   > A dict finds keys by their hash; a key whose content could change would get lost. Use a tuple instead.
3. What is `{1, 2, 3} & {2, 3, 4}`?
   - [ ] `{1, 2, 3, 4}`
   - [x] `{2, 3}`
   - [ ] `{1, 4}`
   > `&` is intersection (in both), `|` union, `-` difference, `^` symmetric difference.
4. How fast is `x in some_set` for a large set?
   - [x] About the same for any size
   - [ ] Slower the bigger the set, like a list
   - [ ] It always scans every item
   > Sets and dicts use hashing, so membership takes about constant time. A list has to scan.
<!-- /quiz -->

<!-- task -->
## Top words

Read text until the input ends. Count the words (split on whitespace, compare in lower case) and print the 3 most common as `word count`, one per line, from most to least common; when counts are equal, order alphabetically. Print fewer lines if there are fewer than 3 different words.

```python starter
import sys

words = sys.stdin.read().lower().split()
# your code here
```

```python solution
import sys
from collections import Counter

words = sys.stdin.read().lower().split()
counts = Counter(words)
for word, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:3]:
    print(word, n)
```

```tests
in:
the cat and the hat
the end
out:
the 3
and 1
cat 1
---
in:
B a b A c
out:
a 2
b 2
c 1
---
in:
one
out:
one 1
---
in:
x y x y x z z z
out:
x 3
z 3
y 2
```

<!-- explain -->
**Theory.** A dictionary maps each word to its count; `Counter` does the counting for you. Sorting by a tuple key `(-count, word)` orders by count descending, then by word ascending.

**Practice.** `Counter.most_common(3)` keeps ties in first-seen order, not alphabetical, so it fails the tie tests here. Sort explicitly when the order of ties matters, and slice `[:3]` so short inputs still work.
<!-- /task -->

<!-- task -->
## Common and only in one

Read two lines of words. Print three lines: the words that appear in both lines, the words only in the first line, and the words only in the second line. Each line lists its words sorted alphabetically and separated by spaces (an empty line if there are none).

```python starter
a = set(input().split())
b = set(input().split())
# your code here
```

```python solution
a = set(input().split())
b = set(input().split())
for group in (a & b, a - b, b - a):
    print(" ".join(sorted(group)))
```

```tests
in:
tea coffee milk
milk juice tea
out:
milk tea
coffee
juice
---
in:
a b
a b
out:
a b
---
in:
x
y
out:

x
y
---
in:
a a b
b b c c
out:
b
a
c
```

<!-- explain -->
**Theory.** Sets store each value once and support set algebra: `&` (in both), `-` (in the first but not the second). Sets have no order, so sort before printing.

**Practice.** Duplicates disappear automatically (`a a b` becomes `{a, b}`). Looping over a tuple of the three sets avoids writing three nearly identical `print` lines.
<!-- /task -->
