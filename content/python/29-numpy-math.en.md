---
title: Calculating with NumPy
level: data
minutes: 30
summary: Arithmetic on whole arrays at once, sums and averages along an axis, broadcasting arrays of different shapes, matrix products, and random numbers you can repeat.
---

## Whole-array arithmetic

Arithmetic between two arrays of the same shape works element by element, and so do the maths functions in NumPy (`np.sqrt`, `np.exp`, `np.log`, `np.round`). This is called **vectorised** code: one line for the whole array, no loop.

```python run
import numpy as np

qty = np.array([2, 1, 5])
price = np.array([12_500, 30_000, 4_000])
total = qty * price
print(total)
print(total.sum())
print(np.round(np.sqrt([2, 9, 10]), 2))
```
```output
[25000 30000 20000]
75000
[1.41 3.   3.16]
```

## Aggregating along an axis

`sum`, `mean`, `min`, `max` and `std` reduce an array to fewer numbers. On a 2-D array, `axis=0` goes down the rows and gives one result per **column**; `axis=1` goes across and gives one result per **row**. With no axis you get one number for everything.

```python run
import numpy as np

# rows: students, columns: three tests
scores = np.array([[80, 92, 75],
                   [68, 85, 90],
                   [95, 70, 88]])
print(scores.mean())           # everything
print(scores.mean(axis=0))     # per test (column)
print(scores.mean(axis=1))     # per student (row)
print(scores.argmax(axis=1))   # which test each student did best in
```
```output
82.55555555555556
[81.         82.33333333 84.33333333]
[82.33333333 81.         84.33333333]
[1 2 0]
```

A way to remember it: the axis you name is the one that disappears. `axis=0` removes the rows, so one value per column is left.

## Broadcasting

When shapes differ, NumPy stretches the smaller array to fit, if the shapes are compatible. Lined up from the right, each pair of sizes must be equal or one of them must be 1. A single number is compatible with everything.

```python run
import numpy as np

scores = np.array([[80, 92, 75],
                   [68, 85, 90]])
print(scores + 5)                        # a number: added everywhere
bonus = np.array([0, 10, -5])            # shape (3,): one per column
print(scores + bonus)
col_mean = scores.mean(axis=0)
print(np.round(scores - col_mean, 1))    # centre every column
```
```output
[[85 97 80]
 [73 90 95]]
[[ 80 102  70]
 [ 68  95  85]]
[[ 6.   3.5 -7.5]
 [-6.  -3.5  7.5]]
```

<!-- diagram: broadcasting -->

Centring or scaling every column, as in the last line, is exactly what data preparation for machine learning does. When the shapes do not fit you get a clear error such as `operands could not be broadcast together with shapes (2,3) (2,)`.

## Matrix products

`*` multiplies element by element. The **matrix product**, which combines rows with columns, is written `@`. It is how a linear model computes all its predictions at once: every row of features times the weights.

```python run
import numpy as np

X = np.array([[1.0, 2.0],
              [3.0, 4.0],
              [5.0, 6.0]])      # 3 examples, 2 features
w = np.array([0.5, -1.0])       # one weight per feature
print(X @ w)                    # one prediction per example
print(X.T @ X)                  # (2, 3) @ (3, 2) gives (2, 2)
```
```output
[-1.5 -2.5 -3.5]
[[35. 44.]
 [44. 56.]]
```

For `A @ B` the number of columns of `A` must equal the number of rows of `B`.

## Random numbers you can repeat

`np.random.default_rng(seed)` makes a random generator. The same seed gives the same numbers every time, which makes experiments repeatable: a habit worth having from day one.

```python run
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=5))         # five dice
heights = rng.normal(165, 7, size=1000)   # mean 165, spread 7
print(round(heights.mean(), 1), round(heights.std(), 1))
print(rng.choice(["red", "green", "blue"], size=3))
```
```output
[1 5 4 3 3]
164.8 6.9
['blue' 'green' 'green']
```

<!-- quiz -->
1. For `scores` with shape `(3, 4)`, what shape does `scores.sum(axis=0)` have?
   - [ ] `(3,)`
   - [x] `(4,)`
   - [ ] `(3, 4)`
   > The named axis disappears: summing over the 3 rows leaves one value per column.
2. Can you add arrays of shapes `(2, 3)` and `(3,)`?
   - [x] Yes, the `(3,)` array is added to every row
   - [ ] No, the shapes must be identical
   - [ ] Only if you reshape both first
   > From the right, 3 matches 3, and the missing dimension counts as 1, so it broadcasts.
3. What does `X @ w` compute for `X` of shape `(100, 3)` and `w` of shape `(3,)`?
   - [ ] 300 element-wise products
   - [x] 100 numbers, one weighted sum per row
   - [ ] An error
   > The matrix product combines each row of `X` with `w`: one weighted sum per example.
4. Why pass a seed to `default_rng`?
   - [ ] It makes the numbers more random
   - [x] The same seed gives the same numbers, so results can be repeated
   - [ ] It is required
   > Repeatable randomness lets you and others get exactly the same result again.
<!-- /quiz -->
