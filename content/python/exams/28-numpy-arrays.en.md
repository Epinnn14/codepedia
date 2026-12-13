---
title: Exam: NumPy arrays
---

<!-- quiz -->
1. What is `np.arange(2, 10, 3)`?
   - [x] `[2 5 8]`
   - [ ] `[2 5 8 11]`
   - [ ] `[2 3 4 5 6 7 8 9]`
   > Like `range`, `arange` starts at 2, steps by 3 and stops before 10.
2. An array has shape `(4, 5)`. How many elements does it hold?
   - [ ] 9
   - [x] 20
   - [ ] 45
   > 4 rows of 5 columns: 4 × 5 = 20, which is also `a.size`.
3. After `b = a[1:3]` and `b[0] = 0`, what happens to `a`?
   - [ ] Nothing, `b` is a copy
   - [x] `a[1]` becomes 0, because a slice is a view
   - [ ] An error
   > NumPy slices share memory with the original. Use `.copy()` for an independent array.
4. Which expression keeps the even numbers of an integer array `a`?
   - [x] `a[a % 2 == 0]`
   - [ ] `a[::2]`
   - [ ] `a.even()`
   > The comparison gives a boolean mask, one value per element; indexing with it keeps the Trues. `a[::2]` takes every second position, whatever the values.
<!-- /quiz -->

<!-- task -->
## Hot days

The first line holds daily temperatures separated by spaces, the second line a threshold. Using a NumPy boolean mask, print how many days were **above** the threshold as `hot days: N`, then the hot temperatures in their original order separated by spaces, or `none` if there were none.

```python starter
import numpy as np

temps = np.array(input().split(), dtype=int)
limit = int(input())
# your code here
```

```python solution
import numpy as np

temps = np.array(input().split(), dtype=int)
limit = int(input())
hot = temps[temps > limit]
print(f"hot days: {hot.size}")
print(" ".join(map(str, hot)) if hot.size else "none")
```

```tests
in:
31 24 33 28 35 22
30
out:
hot days: 3
31 33 35
---
in:
20 21 22
25
out:
hot days: 0
none
---
in:
30 30 31
30
out:
hot days: 1
31
---
in:
40
39
out:
hot days: 1
40
```

<!-- explain -->
**Theory.** `temps > limit` compares every element at once and gives an array of True and False. Indexing with that mask keeps exactly the elements where it is True, in their original order.

**Practice.** "Above" means `>`, so a day equal to the threshold is not hot. `hot.size` counts the kept elements, and an empty result needs its own branch for `none`.
<!-- /task -->

<!-- task -->
## Find the maximum in a grid

The first line holds two numbers, rows and columns. Then come that many rows of whole numbers. Print `shape R C`, then the second column (column index 1) separated by spaces, then `max V at row I col J` for the largest value (the first one in reading order if it appears more than once).

```python starter
import numpy as np

r, c = map(int, input().split())
grid = np.array([input().split() for _ in range(r)], dtype=int)
# your code here
```

```python solution
import numpy as np

r, c = map(int, input().split())
grid = np.array([input().split() for _ in range(r)], dtype=int)
print("shape", *grid.shape)
print(" ".join(map(str, grid[:, 1])))
i, j = np.unravel_index(grid.argmax(), grid.shape)
print(f"max {grid[i, j]} at row {i} col {j}")
```

```tests
in:
2 3
80 92 75
68 85 90
out:
shape 2 3
92 85
max 92 at row 0 col 1
---
in:
3 2
1 2
3 4
5 6
out:
shape 3 2
2 4 6
max 6 at row 2 col 1
---
in:
2 2
7 7
1 7
out:
shape 2 2
7 7
max 7 at row 0 col 0
```

<!-- explain -->
**Theory.** A list of rows becomes a 2-D array whose `shape` is (rows, columns). `grid[:, 1]` takes column 1 from every row. `argmax` returns the position in the flattened array, and `np.unravel_index` turns it back into (row, column).

**Practice.** `argmax` returns the first largest value in reading order, which is exactly the tie rule asked for. `print("shape", *grid.shape)` unpacks the tuple so the numbers are printed with spaces.
<!-- /task -->
