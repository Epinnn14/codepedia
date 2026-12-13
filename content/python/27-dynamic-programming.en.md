---
title: Recursion and dynamic programming
level: dsa
minutes: 30
summary: Why naive recursion can repeat the same work millions of times, remembering answers with a dictionary or lru_cache, building a table from the bottom up, and the coin change problem.
---

## The same work, again and again

A recursive function solves a problem by solving smaller versions of it. Sometimes those smaller versions overlap. The Fibonacci numbers (each is the sum of the two before it) show how bad that gets:

```python run
calls = 0

def fib(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

for n in [10, 20, 25]:
    calls = 0
    print(f"fib({n}) = {fib(n)} after {calls:,} calls")
```
```output
fib(10) = 55 after 177 calls
fib(20) = 6765 after 21,891 calls
fib(25) = 75025 after 242,785 calls
```

`fib(25)` computes `fib(2)` tens of thousands of times. The number of calls roughly doubles with every step of n: O(2ⁿ). Step through `fib(4)` (change the loop to `[4]`) to see the same calls appear on the call stack more than once.

## Memoization: remember each answer

The fix is to store each answer the first time it is computed and look it up afterwards. This is **memoization**, and it is the first half of **dynamic programming**: solve each small problem once.

```python run
memo = {}

def fib(n):
    if n in memo:
        return memo[n]
    result = n if n < 2 else fib(n - 1) + fib(n - 2)
    memo[n] = result
    return result

print(fib(25), "using", len(memo), "stored answers")
print(fib(90))
```
```output
75025 using 26 stored answers
2880067194370816120
```

Each `fib(k)` is now computed once: O(n). Python can do the remembering for you with a decorator:

```python run
from functools import lru_cache

@lru_cache(maxsize=None)
def ways_up(steps):
    """How many ways to climb the stairs, taking 1 or 2 steps at a time."""
    if steps <= 1:
        return 1
    return ways_up(steps - 1) + ways_up(steps - 2)

print([ways_up(n) for n in range(1, 11)])
print(ways_up(50))
```
```output
[1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
20365011074
```

## Bottom up: fill a table

The other way round is to start from the smallest problems and fill a table upwards, so no recursion is needed at all. This is called **tabulation**, and it avoids Python's recursion limit for large n.

```python run
def ways_up(steps):
    table = [0] * (steps + 1)
    table[0] = 1
    for i in range(1, steps + 1):
        table[i] = table[i - 1] + (table[i - 2] if i >= 2 else 0)
    return table

print(ways_up(10))
```
```output
[1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
```

The recipe for dynamic programming is always the same: say what one entry of the table means ("the number of ways to reach step i"), write how an entry is built from smaller ones, and fill the table in an order where the smaller ones are ready first.

## Coin change

How few coins make a given amount? Always taking the biggest coin that fits (the **greedy** approach) works for some coin sets and fails for others. Dynamic programming always finds the best answer: `best[a]` is the fewest coins for amount `a`, built from `best[a - coin]` for every coin.

```python run
def fewest_coins(coins, amount):
    INF = float("inf")
    best = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and best[a - c] + 1 < best[a]:
                best[a] = best[a - c] + 1
    return best[amount] if best[amount] != INF else -1

def greedy(coins, amount):
    count = 0
    for c in sorted(coins, reverse=True):
        count += amount // c
        amount %= c
    return count if amount == 0 else -1

coins = [1, 3, 4]
print("amount 6, greedy:", greedy(coins, 6), " dynamic programming:", fewest_coins(coins, 6))
print("Rupiah coins, 1800:", fewest_coins([100, 200, 500, 1000], 1800))
print("impossible:", fewest_coins([5, 10], 3))
```
```output
amount 6, greedy: 3  dynamic programming: 2
Rupiah coins, 1800: 4
impossible: -1
```

Greedy takes 4 + 1 + 1 for 6; the best is 3 + 3. The table version tries every coin for every amount: O(amount × coins), small and always right.

<!-- quiz -->
1. Why is the plain recursive `fib(n)` so slow?
   - [x] It recomputes the same smaller values over and over, about 2ⁿ calls
   - [ ] Recursion is always slow in Python
   - [ ] Adding big numbers is slow
   > The two recursive calls overlap: fib(n - 1) computes fib(n - 2) again.
2. What does memoization do?
   - [ ] Splits the problem in half
   - [x] Stores each answer the first time and looks it up afterwards
   - [ ] Sorts the inputs first
   > Each smaller problem is then solved only once.
3. What is an advantage of filling a table bottom up instead of memoized recursion?
   - [x] No deep recursion, so no recursion limit for large inputs
   - [ ] It gives a different answer
   - [ ] It needs no memory
   > Both solve each subproblem once; the table version simply uses a loop.
4. With coins 1, 3 and 4, what is the fewest coins for 6?
   - [ ] 3 (4 + 1 + 1)
   - [x] 2 (3 + 3)
   - [ ] 6
   > Greedy picks 4 first and needs three coins; dynamic programming finds 3 + 3.
<!-- /quiz -->
