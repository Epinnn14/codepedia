---
title: Exam: Calculating with NumPy
---

<!-- quiz -->
1. For a `(3, 4)` array `a`, what shape is `a.mean(axis=1)`?
   - [x] `(3,)`
   - [ ] `(4,)`
   - [ ] `(3, 4)`
   > The named axis disappears: averaging across the 4 columns leaves one value per row.
2. Which pair of shapes can be broadcast together?
   - [ ] `(4, 3)` and `(4,)`
   - [x] `(4, 3)` and `(3,)`
   - [ ] `(4, 3)` and `(2, 3)`
   > Lined up from the right, 3 matches 3 and the missing dimension counts as 1. `(4,)` would meet 3, and 2 and 4 differ.
3. What is the difference between `A * B` and `A @ B`?
   - [ ] None
   - [x] `*` multiplies element by element, `@` is the matrix product
   - [ ] `@` is faster
   > The matrix product combines rows of A with columns of B; `*` pairs elements in the same position.
4. Why write vectorised code instead of a Python loop over an array?
   - [x] It runs in compiled code and reads like the formula
   - [ ] Loops do not work on arrays
   - [ ] It uses less precise numbers
   > A loop works element by element in Python; one array expression hands the whole job to fast compiled code.
<!-- /quiz -->

<!-- task -->
## Averages per test

The first line holds the number of students. Each following line holds one student's three test scores. Print the average of each test (column), rounded to one decimal, separated by spaces. Then print `best student: I`, the index (from 0) of the student with the highest average; the first one if two are equal.

```python starter
import numpy as np

n = int(input())
scores = np.array([input().split() for _ in range(n)], dtype=float)
# your code here
```

```python solution
import numpy as np

n = int(input())
scores = np.array([input().split() for _ in range(n)], dtype=float)
print(" ".join(f"{m:.1f}" for m in scores.mean(axis=0)))
print("best student:", scores.mean(axis=1).argmax())
```

```tests
in:
3
80 92 75
68 85 90
95 70 88
out:
81.0 82.3 84.3
best student: 2
---
in:
1
50 60 70
out:
50.0 60.0 70.0
best student: 0
---
in:
2
70 80 90
90 80 70
out:
80.0 80.0 80.0
best student: 0
```

<!-- explain -->
**Theory.** `axis=0` averages down the rows and gives one value per test; `axis=1` averages across and gives one value per student. `argmax` gives the position of the largest value, and the first one on a tie.

**Practice.** Read the scores as floats so the averages are exact, and format each with `f"{m:.1f}"`, so every average shows exactly one decimal, `80.0` included.
<!-- /task -->

<!-- task -->
## Scale to 0 to 1

Read numbers on one line. Scale them so the smallest becomes 0 and the largest becomes 1 (min-max scaling: `(x - min) / (max - min)`), with one expression on the whole array, and print them rounded to two decimals, separated by spaces. If all numbers are equal, print 0.00 for each.

```python starter
import numpy as np

x = np.array(input().split(), dtype=float)
# your code here
```

```python solution
import numpy as np

x = np.array(input().split(), dtype=float)
span = x.max() - x.min()
scaled = (x - x.min()) / span if span else np.zeros_like(x)
print(" ".join(f"{v:.2f}" for v in scaled))
```

```tests
in:
10 20 15 30
out:
0.00 0.50 0.25 1.00
---
in:
5 5 5
out:
0.00 0.00 0.00
---
in:
-2 0 2
out:
0.00 0.50 1.00
---
in:
3.5
out:
0.00
```

<!-- explain -->
**Theory.** Subtracting a single number from an array broadcasts it to every element, and so does dividing. One line scales the whole array, which is exactly how features are prepared for machine learning.

**Practice.** When every value is the same, `max - min` is 0 and dividing would give `nan`. Check the span first and return zeros instead.
<!-- /task -->
