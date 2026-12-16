---
title: Counting without listing
minutes: 30
summary: The product rule, permutations and combinations, choosing with math.comb and itertools, the pigeonhole principle, and why "try every possibility" stops working so quickly.
---

## The product rule

If one choice has m options and a second, independent choice has n, together there are m × n. A PIN of 4 digits has 10 × 10 × 10 × 10 = 10⁴ = 10 000 possibilities; a password of 8 lowercase letters has 26⁸, about 209 billion.

```python run
print(10 ** 4)
print(26 ** 8)
print(62 ** 12)   # 12 characters from a-z, A-Z and 0-9
```
```output
10000
208827064576
3226266762397899821056
```

This is why length beats cleverness in passwords: each extra character multiplies the work of guessing.

## Order matters: permutations

The number of ways to **arrange** n different things in a row is n! (n factorial: n × (n − 1) × … × 1). To arrange only k of them, it is n × (n − 1) × … × (n − k + 1).

```python run
import math
from itertools import permutations

print(math.factorial(5))          # orders of 5 runners
print(math.perm(5, 3))            # gold, silver, bronze among 5
print(list(permutations("ABC")))  # every order of three letters
```
```output
120
60
[('A', 'B', 'C'), ('A', 'C', 'B'), ('B', 'A', 'C'), ('B', 'C', 'A'), ('C', 'A', 'B'), ('C', 'B', 'A')]
```

## Order does not matter: combinations

Choosing a **group** of k from n, where order does not matter, is "n choose k": C(n, k) = n! / (k! (n − k)!). Every group of 3 can be ordered in 3! = 6 ways, so there are 6 times fewer groups than arrangements.

```python run
import math
from itertools import combinations

print(math.comb(5, 3))                 # teams of 3 from 5 people
print(math.perm(5, 3) // math.factorial(3))
print(list(combinations(["Ana", "Budi", "Citra", "Dewi"], 2)))
print(math.comb(45, 6))                # one lottery ticket's chances: 1 in this
```
```output
10
10
[('Ana', 'Budi'), ('Ana', 'Citra'), ('Ana', 'Dewi'), ('Budi', 'Citra'), ('Budi', 'Dewi'), ('Citra', 'Dewi')]
8145060
```

## The pigeonhole principle

If n + 1 pigeons sit in n holes, some hole has at least two. It sounds obvious and proves surprising things: among 367 people two share a birthday, and any hash function that maps long texts to 256 bits must give some different texts the same hash, because there are more texts than hashes.

## Why brute force explodes

A set of n items has 2ⁿ subsets (each item is in or out). A program that tries every subset doubles its work with each new item:

```python run
from itertools import combinations

items = ["a", "b", "c", "d"]
subsets = [c for k in range(len(items) + 1) for c in combinations(items, k)]
print(len(subsets), 2 ** len(items))

for n in [10, 20, 30, 40]:
    print(n, "items:", f"{2 ** n:,}", "subsets")
```
```output
16 16
10 items: 1,024 subsets
20 items: 1,048,576 subsets
30 items: 1,073,741,824 subsets
40 items: 1,099,511,627,776 subsets
```

Forty items already give a trillion subsets. Counting before coding tells you whether "try everything" will finish, or whether you need a better algorithm such as dynamic programming.

<!-- quiz -->
1. A code has 3 letters (A to Z) followed by 2 digits. How many codes are there?
   - [x] 26³ × 10²
   - [ ] 26 × 3 + 10 × 2
   - [ ] 26 + 10
   > The product rule: multiply the options of each position.
2. In how many orders can 4 different books stand on a shelf?
   - [ ] 4
   - [ ] 16
   - [x] 24
   > 4! = 4 × 3 × 2 × 1.
3. Which counts the ways to pick 2 of 10 people for a committee where both have the same role?
   - [x] `math.comb(10, 2)`, which is 45
   - [ ] `math.perm(10, 2)`, which is 90
   - [ ] `10 ** 2`
   > The order of the two does not matter, so it is a combination.
4. Why must two different files sometimes have the same 256-bit hash?
   - [ ] Hash functions are badly written
   - [x] There are more possible files than possible hashes: the pigeonhole principle
   - [ ] Files are compressed first
   > With more pigeons than holes, some hole holds two.
<!-- /quiz -->
