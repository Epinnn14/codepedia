---
title: Exam: Searching: linear and binary
---

<!-- quiz -->
1. Binary search on `[2, 5, 8, 12, 16, 23, 38]` for 23 first looks at which value?
   - [ ] 2
   - [x] 12
   - [ ] 23
   > `mid = (0 + 6) // 2 = 3`, and position 3 holds 12; then the search continues to the right.
2. What happens if you run binary search on an unsorted list?
   - [ ] Python raises an error
   - [x] It may give a wrong answer without any error
   - [ ] It sorts the list first
   > Nothing checks the order; the halving simply throws away the half that holds the target.
3. Which is the right loop condition when both `lo` and `hi` are positions that may hold the target?
   - [ ] `while lo < hi`
   - [x] `while lo <= hi`
   - [ ] `while hi - lo > 1`
   > When `lo == hi` one position is still left to check.
4. `bisect_right([1, 3, 3, 3, 7], 3)` returns what?
   - [ ] 1
   - [ ] 3
   - [x] 4
   > The position after the last 3: there are 4 values that are 3 or smaller.
<!-- /quiz -->

<!-- task -->
## Binary search, counted

The first line holds a sorted list of numbers, the second the number to find. Write the binary search yourself (no `bisect`, no `in`, no `index`) with `mid = (lo + hi) // 2`. Print `found at P after K comparisons` or `not found after K comparisons`, where a comparison is one look at `items[mid]`.

```python starter
items = [int(x) for x in input().split()]
target = int(input())
# your code here
```

```python solution
items = [int(x) for x in input().split()]
target = int(input())
lo, hi, k = 0, len(items) - 1, 0
while lo <= hi:
    mid = (lo + hi) // 2
    k += 1
    if items[mid] == target:
        print(f"found at {mid} after {k} comparisons")
        break
    if items[mid] < target:
        lo = mid + 1
    else:
        hi = mid - 1
else:
    print(f"not found after {k} comparisons")
```

```tests
in:
3 8 12 19 25 31 40 52
40
out:
found at 6 after 3 comparisons
---
in:
3 8 12 19 25 31 40 52
20
out:
not found after 3 comparisons
---
in:
7
7
out:
found at 0 after 1 comparisons
---
in:
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
1
out:
found at 0 after 4 comparisons
---
in:
10 20
30
out:
not found after 2 comparisons
```

<!-- explain -->
**Theory.** Each comparison halves the range from `lo` to `hi`, so 16 items need at most 5 comparisons. The search ends when the range is empty, `lo > hi`.

**Practice.** Count right after computing `mid`, before comparing. Move to `mid + 1` or `mid - 1`, never `mid`, and use the loop's `else` for "not found".
<!-- /task -->

<!-- task -->
## Grade bands

The first line holds scores separated by spaces. Using `bisect`, print the letter of each score, separated by spaces: below 50 is `E`, from 50 `D`, from 65 `C`, from 75 `B`, from 85 `A`. Then print `A: n` for the number of A grades.

```python starter
from bisect import bisect_right

scores = [int(x) for x in input().split()]
LIMITS = [50, 65, 75, 85]
LETTERS = "EDCBA"
# your code here
```

```python solution
from bisect import bisect_right

scores = [int(x) for x in input().split()]
LIMITS = [50, 65, 75, 85]
LETTERS = "EDCBA"
grades = [LETTERS[bisect_right(LIMITS, s)] for s in scores]
print(" ".join(grades))
print("A:", grades.count("A"))
```

```tests
in:
49 50 64 65 74 75 84 85 100
out:
E D D C C B B A A
A: 2
---
in:
90 91
out:
A A
A: 2
---
in:
0
out:
E
A: 0
```

<!-- explain -->
**Theory.** `bisect_right(LIMITS, s)` counts how many limits are at or below `s`: 0 for a score under 50, 4 for 85 and above. That count is exactly the position of the letter, found in O(log k) instead of a chain of `if`s.

**Practice.** Use `bisect_right`, not `bisect_left`, so a score equal to a limit (50, 65, ...) moves up into the higher band.
<!-- /task -->
