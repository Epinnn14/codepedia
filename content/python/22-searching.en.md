---
title: Searching: linear and binary
level: dsa
minutes: 25
summary: Linear search through any list, binary search through a sorted one, writing it without off-by-one mistakes, and the bisect module that does it for you.
---

## Linear search

The simplest way to find something is to look at every item in turn until you find it. This is **linear search**: it works on any list, sorted or not, and takes O(n) steps in the worst case.

```python run
def linear_search(items, target):
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1          # not found

stock = ["pen", "ruler", "eraser", "glue"]
print(linear_search(stock, "eraser"))
print(linear_search(stock, "stapler"))
```
```output
2
-1
```

Returning `-1` for "not found" is a common convention; `list.index()` does the same search but raises `ValueError` instead.

## Binary search: halve the problem

If the list is **sorted**, you can do far better. Look at the middle item: if the target is smaller, it can only be in the left half; if larger, only in the right half. Each comparison throws away half of what is left, so a million items need about 20 comparisons: O(log n).

<!-- diagram: binary-search -->

```python run
def binary_search(items, target):
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1       # the target is right of mid
        else:
            hi = mid - 1       # the target is left of mid
    return -1

prices = [3, 8, 12, 19, 25, 31, 40, 52]
print(binary_search(prices, 31))
print(binary_search(prices, 20))
```
```output
5
-1
```

Press **Step through** and watch `lo`, `mid` and `hi` close in on the answer. The loop stops when `lo` passes `hi`: the range left to search is empty.

## Getting the boundaries right

Binary search is famous for off-by-one mistakes. Three rules keep it correct:

- `lo` and `hi` are both positions that might still hold the target, so the loop runs `while lo <= hi`.
- After comparing with `mid`, `mid` itself is ruled out: move to `mid + 1` or `mid - 1`, never to `mid`, or the loop can run forever.
- It only works on sorted data. On an unsorted list it returns wrong answers without any error.

Counting the comparisons shows the difference from linear search:

```python run
def comparisons(n, target):
    items = list(range(n))
    lo, hi, count = 0, n - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        count += 1
        if items[mid] == target:
            return count
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return count

for n in [100, 10_000, 1_000_000]:
    print(f"{n:>9,} items: at most {comparisons(n, -1)} comparisons")
```
```output
      100 items: at most 6 comparisons
   10,000 items: at most 13 comparisons
1,000,000 items: at most 19 comparisons
```

## The bisect module

Python's standard library has binary search built in. `bisect_left(items, x)` returns the position where `x` would be inserted to keep the list sorted, which is also where `x` is if it is there. `insort` inserts into a sorted list.

```python run
from bisect import bisect_left, bisect_right, insort

scores = [55, 61, 70, 70, 84, 92]
i = bisect_left(scores, 70)
print("first 70 at", i, "found:", i < len(scores) and scores[i] == 70)
print("how many below 70:", bisect_left(scores, 70))
print("how many 70 or below:", bisect_right(scores, 70))

insort(scores, 75)
print(scores)
```
```output
first 70 at 2 found: True
how many below 70: 2
how many 70 or below: 4
[55, 61, 70, 70, 75, 84, 92]
```

`bisect` answers questions like "how many values are below x" or "which grade band does this score fall into" in O(log n), which is often more useful than finding an exact match.

<!-- quiz -->
1. What does binary search need from the list?
   - [x] It must be sorted
   - [ ] It must have no duplicates
   - [ ] Its length must be a power of two
   > The halving step only makes sense when everything left of the middle is smaller and everything right of it is larger.
2. About how many comparisons does binary search need for 1 000 000 sorted items?
   - [ ] 1 000
   - [ ] 500 000
   - [x] 20
   > Each comparison halves what is left, and a million halves to 1 in about 20 steps.
3. Why does the loop set `lo = mid + 1` and not `lo = mid`?
   - [x] `mid` has just been checked, and keeping it can make the loop run forever
   - [ ] It is faster to add 1
   - [ ] Python lists start at 1
   > When `lo` and `hi` are next to each other, `mid` equals `lo`; `lo = mid` would never move.
4. `bisect_left([10, 20, 20, 30], 20)` returns what?
   - [ ] 2
   - [x] 1
   - [ ] 20
   > It is the position of the first 20, where a new 20 would be inserted on the left of the others.
<!-- /quiz -->
