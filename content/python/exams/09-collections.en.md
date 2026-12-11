---
title: Exam: Lists, arrays and tuples
---

<!-- quiz -->
1. What is `nums[-1]` for `nums = [4, 8, 15]`?
   - [ ] 4
   - [x] 15
   - [ ] An `IndexError`
   > Negative indexes count from the end; -1 is the last item.
2. What is the difference between `sorted(nums)` and `nums.sort()`?
   - [ ] None
   - [x] `sorted` returns a new list; `.sort()` changes the list and returns `None`
   - [ ] `.sort()` is only for strings
   > Writing `nums = nums.sort()` is a classic bug: `nums` becomes `None`.
3. Why use a tuple instead of a list for a point `(x, y)`?
   - [ ] Tuples are faster to sort
   - [x] A fixed record that should not change, and it can be a dict key
   - [ ] Lists cannot hold numbers
   > Tuples are immutable and hashable, so they suit fixed records and dictionary keys.
4. What does `[x * 2 for x in range(4) if x % 2]` give?
   - [ ] `[0, 4]`
   - [x] `[2, 6]`
   - [ ] `[0, 2, 4, 6]`
   > The filter keeps odd `x` (1 and 3) and doubles them.
<!-- /quiz -->

<!-- task -->
## Second largest

Read whole numbers on one line and print the second largest **distinct** value. If there is no such value (all numbers equal, or only one number), print `none`.

```python starter
nums = list(map(int, input().split()))
# your code here
```

```python solution
nums = list(map(int, input().split()))
distinct = sorted(set(nums), reverse=True)
print(distinct[1] if len(distinct) >= 2 else "none")
```

```tests
in:
3 9 4 9 7
out:
7
---
in:
5 5 5
out:
none
---
in:
42
out:
none
---
in:
-1 -5 -3
out:
-3
---
in:
1 2
out:
1
```

<!-- explain -->
**Theory.** `set(...)` removes duplicates, and `sorted(..., reverse=True)` orders from largest to smallest, so index 1 is the second largest distinct value. `len` tells you whether that index exists.

**Practice.** `sorted(nums)[-2]` fails on `3 9 4 9 7`: it returns 9 again because of the duplicate. Always check the length before indexing, or you get `IndexError` on short input.
<!-- /task -->

<!-- task -->
## Rotate a list

The first line holds the items (words separated by spaces), the second line a whole number `k`. Rotate the list `k` steps to the right (the last item moves to the front) and print it, separated by spaces. `k` can be larger than the list or 0.

```python starter
items = input().split()
k = int(input())
# your code here
```

```python solution
items = input().split()
k = int(input())
k %= len(items)
rotated = items[-k:] + items[:-k]
print(" ".join(rotated))
```

```tests
in:
a b c d e
2
out:
d e a b c
---
in:
a b c
0
out:
a b c
---
in:
a b c
3
out:
a b c
---
in:
1 2 3 4
5
out:
4 1 2 3
---
in:
x
7
out:
x
```

<!-- explain -->
**Theory.** Slicing builds new lists: `items[-k:]` is the last `k` items and `items[:-k]` everything before them. `k % len(items)` reduces any `k` to a rotation between 0 and the length minus one.

**Practice.** Reduce `k` first. Without `k %= len(items)`, rotating 4 items by 5 gives `items[-5:]` (the whole list) plus `items[:-5]` (empty): no rotation at all instead of one step. With `k = 0` the formula still works, because `items[-0:]` is the whole list and `items[:-0]` is empty. `collections.deque.rotate(k)` does the same job in place.
<!-- /task -->
