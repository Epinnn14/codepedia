---
title: How fast is it? Big O
level: dsa
minutes: 25
summary: Counting the steps a program takes, how that count grows with the input, Big O notation, and why the right data structure beats a faster computer.
---

## Counting steps instead of seconds

Two programs can give the same answer and still differ enormously in speed. Seconds are a poor measure, because they depend on the computer and on what else it is doing. Programmers count **steps** instead: how many basic operations the program does, as a function of the size of the input, called **n**.

```python run
def count_steps_sum(numbers):
    steps = 0
    total = 0
    for x in numbers:
        total += x
        steps += 1
    return total, steps

for n in [10, 100, 1000]:
    print(n, count_steps_sum(range(n)))
```
```output
10 (45, 10)
100 (4950, 100)
1000 (499500, 1000)
```

The loop body runs once per number, so ten times more numbers means ten times more steps. Press **Step through** on any example in this track to watch the loop run line by line.

## How the count grows

What matters is not the exact count but how it **grows** when the input gets bigger. Compare checking every pair of numbers with a single pass:

```python run
def pairs(n):
    steps = 0
    for i in range(n):
        for j in range(n):
            steps += 1
    return steps

for n in [10, 100, 1000]:
    print(n, "single pass:", n, " every pair:", pairs(n))
```
```output
10 single pass: 10  every pair: 100
100 single pass: 100  every pair: 10000
1000 single pass: 1000  every pair: 1000000
```

Double n and the single pass takes twice as long, but the pair loop takes four times as long. At a million items that is the difference between a fraction of a second and days.

## Big O notation

**Big O** names the growth and ignores constants and small terms: a loop that does 3n + 5 steps is simply **O(n)**. The common classes, from fast to slow:

| Big O | Name | Example | n = 1 000 000 |
| --- | --- | --- | --- |
| O(1) | constant | `d[key]`, `x in a_set`, `lst[i]` | 1 step |
| O(log n) | logarithmic | binary search | about 20 steps |
| O(n) | linear | one loop, `x in a_list`, `max()` | a million steps |
| O(n log n) | n log n | `sorted()`, merge sort | about 20 million |
| O(n²) | quadratic | a loop inside a loop over the same data | a trillion |
| O(2ⁿ) | exponential | trying every subset | never finishes |

`log n` grows very slowly because it counts how many times you can halve n before reaching 1, and a million gets there in about twenty halvings.

```python run
n = 1_000_000
halvings = 0
while n > 1:
    n //= 2
    halvings += 1
print("halvings:", halvings)
```
```output
halvings: 19
```

## The data structure decides

Most slow Python code is slow because it uses the wrong structure, not because Python is slow. `x in a_list` checks the items one by one (O(n)); `x in a_set` jumps straight to the right place through a hash (O(1)). Here the steps are counted the way each structure works:

```python run
names = [f"user{i}" for i in range(100_000)]
wanted = ["user5", "user99999", "nobody"]

# a list: compare with every item until a match
for w in wanted:
    steps = 0
    for name in names:
        steps += 1
        if name == w:
            break
    print(w, "list steps:", steps)

lookup = set(names)          # built once: O(n)
print("set lookups:", [w in lookup for w in wanted], "about 1 step each")
```
```output
user5 list steps: 6
user99999 list steps: 100000
nobody list steps: 100000
set lookups: [True, True, False] about 1 step each
```

Building the set costs one pass, so it pays off as soon as you look things up more than a few times. The same goes for a dictionary keyed by id instead of searching a list of records.

## Space, and the cost of sorting first

Big O also describes **memory**. The set above uses O(n) extra memory to save time on every lookup: trading space for time is the most common optimisation there is. Another one is to do expensive work once: sorting costs O(n log n), and afterwards every search can be O(log n), as the next lesson shows.

<!-- quiz -->
1. A function loops once over a list of n items and does 4 operations per item, plus 10 at the start. What is its Big O?
   - [ ] O(4n + 10)
   - [x] O(n)
   - [ ] O(1)
   > Big O keeps only how the count grows: constants and small terms are dropped, so 4n + 10 is O(n).
2. An O(n²) function takes 1 second for 1 000 items. About how long for 2 000?
   - [ ] 2 seconds
   - [x] 4 seconds
   - [ ] 1 second
   > Doubling n multiplies n² by four.
3. Why is `x in my_set` faster than `x in my_list` for large collections?
   - [x] A set finds the item through its hash in about one step; a list compares items one by one
   - [ ] Sets are stored in sorted order
   - [ ] Lists cannot hold strings efficiently
   > Membership in a set or dict is O(1) on average; in a list it is O(n).
4. Which grows the slowest?
   - [x] O(log n)
   - [ ] O(n)
   - [ ] O(n log n)
   > log n counts halvings: for a million items it is only about 20.
<!-- /quiz -->
