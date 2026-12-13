---
title: NumPy arrays
level: data
minutes: 30
summary: Why data work uses arrays instead of lists, creating arrays, shape and dtype, indexing and slicing in two dimensions, boolean masks, and reshaping.
---

## Why arrays

A Python list can hold anything, which makes it flexible and slow for numbers: every item is a separate object somewhere in memory. A **NumPy array** stores numbers of one type side by side in one block of memory, and its operations run in compiled code. The result: the same calculation is often a hundred times faster, and it reads like maths instead of a loop.

```python run
import numpy as np

prices = [12_500, 8_000, 15_000]
print([p * 2 for p in prices])     # a list needs a loop

a = np.array(prices)
print(a * 2)                       # an array does it in one go
print(type(a), a.dtype)
```
```output
[25000, 16000, 30000]
[25000 16000 30000]
<class 'numpy.ndarray'> int32
```

Every data and machine learning library in Python (pandas, scikit-learn, PyTorch) is built on this idea, so arrays are the first thing to learn.

## Creating arrays

Besides converting a list, NumPy has functions for common starting points.

```python run
import numpy as np

print(np.zeros(4))
print(np.ones((2, 3)))
print(np.arange(0, 10, 2))      # like range, but an array
print(np.linspace(0, 1, 5))     # 5 evenly spaced values from 0 to 1
print(np.full(3, 7))
```
```output
[0. 0. 0. 0.]
[[1. 1. 1.]
 [1. 1. 1.]]
[0 2 4 6 8]
[0.   0.25 0.5  0.75 1.  ]
[7 7 7]
```

`arange` takes a step and leaves out the end, like `range`. `linspace` takes a count and includes both ends, which is what you usually want for points on a chart.

## Shape, size and dtype

Arrays can have any number of dimensions. A table of numbers is a 2-D array: rows and columns. Three attributes describe an array:

- `shape`: the size along each dimension, as a tuple,
- `ndim`: the number of dimensions,
- `dtype`: the type of every element (all elements share one type).

```python run
import numpy as np

scores = np.array([[80, 92, 75],
                   [68, 85, 90]])
print(scores.shape, scores.ndim, scores.size)
print(scores.dtype)

mixed = np.array([1, 2.5, 3])
print(mixed, mixed.dtype)        # one float makes them all floats
```
```output
(2, 3) 2 6
int32
[1.  2.5 3. ] float64
```

<!-- diagram: numpy-shape -->

Because all elements share one type, mixing integers and floats turns everything into floats. Text and numbers together would turn everything into text, which is rarely what you want.

## Indexing and slicing

One dimension works like a list. In two dimensions you give a row and a column, separated by a comma: `a[row, col]`. A slice `:` means "all of them".

```python run
import numpy as np

scores = np.array([[80, 92, 75],
                   [68, 85, 90],
                   [95, 70, 88]])
print(scores[0, 1])      # row 0, column 1
print(scores[2])         # the whole third row
print(scores[:, 0])      # the first column
print(scores[:2, 1:])    # first two rows, last two columns
```
```output
92
[95 70 88]
[80 68 95]
[[92 75]
 [85 90]]
```

One important difference from lists: **a slice of an array is a view**, not a copy. Changing the slice changes the original array. Call `.copy()` when you need an independent array.

```python run
import numpy as np

a = np.arange(5)
part = a[1:3]
part[0] = 99
print(a)               # the original changed too

safe = a[1:3].copy()
safe[0] = -1
print(a)               # unchanged this time
```
```output
[ 0 99  2  3  4]
[ 0 99  2  3  4]
```

## Boolean masks

Comparing an array with a value gives an array of `True` and `False`, one per element. Using that array as an index keeps only the elements where it is `True`. This replaces most `if` statements inside loops.

```python run
import numpy as np

temps = np.array([31, 24, 33, 28, 35, 22])
hot = temps > 30
print(hot)
print(temps[hot])
print(temps[(temps > 25) & (temps < 34)])
print(hot.sum(), "hot days")      # True counts as 1
```
```output
[ True False  True False  True False]
[31 33 35]
[31 33 28]
3 hot days
```

Combine conditions with `&` (and), `|` (or) and `~` (not), and put each condition in parentheses. Python's `and` and `or` do not work element by element.

## Reshaping

`reshape` gives the same elements a different shape, as long as the total number of elements stays the same. `-1` means "work this one out for me". `flatten` goes back to one dimension.

```python run
import numpy as np

a = np.arange(12)
grid = a.reshape(3, 4)
print(grid)
print(a.reshape(2, -1).shape)
print(grid.T.shape)          # T swaps rows and columns
print(grid.flatten()[:5])
```
```output
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
(2, 6)
(4, 3)
[0 1 2 3 4]
```

<!-- quiz -->
1. Why is a NumPy array faster than a list for numbers?
   - [ ] It uses less precise numbers
   - [x] It stores one type of number side by side and runs its operations in compiled code
   - [ ] It skips some of the elements
   > A list holds separate Python objects; an array is one block of same-typed numbers that compiled loops can process directly.
2. What does `scores[:, 0]` select in a 2-D array?
   - [ ] The first row
   - [x] The first column
   - [ ] The first element
   > `:` means every row, and `0` picks column 0 in each of them.
3. What is `np.array([1, 2.5, 3]).dtype`?
   - [ ] int64
   - [x] float64
   - [ ] object
   > All elements share one type, so the integers are converted to floats.
4. How do you keep the values of `a` that are between 10 and 20?
   - [ ] `a[a > 10 and a < 20]`
   - [x] `a[(a > 10) & (a < 20)]`
   - [ ] `a[10:20]`
   > Element-wise conditions use `&`, each in parentheses. `a[10:20]` is a slice by position, not by value.
<!-- /quiz -->
