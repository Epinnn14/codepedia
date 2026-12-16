---
title: Induction, invariants and recurrences
minutes: 30
summary: Proof by induction, the same idea behind recursion, loop invariants that show a loop is correct, and recurrences that give the running time of recursive algorithms.
---

## Proof by induction

To prove a statement for every whole number n, **induction** proves two things:

1. **Base case**: it is true for the first n (usually 0 or 1).
2. **Step**: if it is true for some n, it is also true for n + 1.

Then it holds for all n, like dominoes: the first falls, and each one knocks over the next. Example: 1 + 2 + … + n = n(n + 1)/2. For n = 1 both sides are 1. If it holds for n, adding n + 1 gives n(n + 1)/2 + (n + 1) = (n + 1)(n + 2)/2, which is the formula for n + 1.

A program cannot prove it for every n, but it can check many cases, which catches a wrong formula quickly:

```python run
def sum_to(n):
    return sum(range(1, n + 1))

print(all(sum_to(n) == n * (n + 1) // 2 for n in range(1, 1000)))
print(sum_to(100), 100 * 101 // 2)
```
```output
True
5050 5050
```

## Recursion is induction in code

A recursive function is correct by the same argument: the **base case** returns the right answer for the smallest input, and the **recursive step** is right whenever the smaller call is right. Writing the base case first and trusting the smaller call is how to design one.

```python run
def power(x, n):
    """x ** n using n == 0 as the base case."""
    if n == 0:
        return 1
    half = power(x, n // 2)
    return half * half if n % 2 == 0 else half * half * x

print([power(2, n) for n in range(11)])
print(power(3, 13) == 3 ** 13)
```
```output
[1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
True
```

## Loop invariants

A **loop invariant** is a statement that is true before the loop, stays true after every round, and, together with the stopping condition, gives the result. It is induction over the rounds of a loop. Writing it as an `assert` documents the loop and catches mistakes:

```python run
def maximum(values):
    best = values[0]
    for i in range(1, len(values)):
        # invariant: best is the largest of values[0:i]
        assert best == max(values[:i])
        if values[i] > best:
            best = values[i]
    return best

print(maximum([3, 9, 2, 9, 4]))
```
```output
9
```

When the loop ends, i has reached len(values), so the invariant says best is the largest of the whole list: that is the proof that the function is correct.

## Recurrences: the cost of recursion

The running time of a recursive algorithm is a **recurrence**: the cost for n in terms of the cost for smaller inputs. Merge sort splits in two and merges in n steps, so T(n) = 2T(n/2) + n, which works out to about n log₂ n. Counting the steps of the recurrence shows it:

```python run
import math
from functools import lru_cache

@lru_cache(None)
def T(n):
    return 0 if n <= 1 else 2 * T(n // 2) + n

for n in [16, 256, 4096]:
    print(n, T(n), round(n * math.log2(n)))
```
```output
16 64 64
256 2048 2048
4096 49152 49152
```

Binary search gives T(n) = T(n/2) + 1, about log₂ n steps; naive Fibonacci gives T(n) = T(n − 1) + T(n − 2) + 1, which grows exponentially. Writing the recurrence is the quickest way from code to Big O.

<!-- quiz -->
1. What are the two parts of a proof by induction?
   - [x] A base case, and a step from n to n + 1
   - [ ] A guess and a test
   - [ ] A loop and an assert
   > The base case starts the chain; the step carries it to every n.
2. Why does checking a formula for n = 1 to 999 not prove it?
   - [ ] Python makes rounding errors
   - [x] It says nothing about n = 1000 and beyond; only a proof covers every n
   - [ ] The check is too slow
   > Testing finds mistakes; proof shows there are none.
3. What makes a loop invariant useful?
   - [x] It holds before and after every round, and with the stop condition it gives the result
   - [ ] It makes the loop faster
   - [ ] It is checked only once
   > It is induction over the rounds of the loop.
4. Which recurrence describes binary search?
   - [ ] T(n) = 2T(n/2) + n
   - [x] T(n) = T(n/2) + 1
   - [ ] T(n) = T(n − 1) + n
   > One comparison, then half the list: about log₂ n steps.
<!-- /quiz -->
