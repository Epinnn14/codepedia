---
title: Exam: Recursion and dynamic programming
---

<!-- quiz -->
1. Which two properties make a problem a good fit for dynamic programming?
   - [x] Overlapping subproblems and a best answer built from best answers of smaller problems
   - [ ] Sorted input and no duplicates
   - [ ] A graph and a queue
   > If the smaller problems repeat, remembering their answers saves the repeated work.
2. What does `@lru_cache(maxsize=None)` do to a function?
   - [x] Remembers the result for each argument and returns it on the next call
   - [ ] Runs it in parallel
   - [ ] Limits it to one call
   > It is memoization done for you; the arguments must be hashable.
3. In the table for "ways to climb n stairs taking 1 or 2 steps", `table[i]` is built from which entries?
   - [ ] `table[i + 1]` and `table[i + 2]`
   - [x] `table[i - 1]` and `table[i - 2]`
   - [ ] `table[0]` only
   > The last move onto step i came from step i - 1 or step i - 2.
4. Coins 1, 5, 6 and amount 10. What does greedy (biggest coin first) give, and what is best?
   - [x] Greedy 5 coins (6 + 1 + 1 + 1 + 1), best 2 (5 + 5)
   - [ ] Both 2
   - [ ] Greedy 2, best 5
   > Taking 6 first leaves 4, which only 1s can make. Dynamic programming tries every coin at every amount.
<!-- /quiz -->

<!-- task -->
## Paths through a grid

The first line holds the number of rows; each following row is a string of `.` (open) and `#` (blocked). Starting at the top-left cell and moving only right or down, count the paths to the bottom-right cell. Print the count (0 if the start or the end is blocked).

```python starter
rows = int(input())
grid = [input() for _ in range(rows)]
# your code here
```

```python solution
rows = int(input())
grid = [input() for _ in range(rows)]
cols = len(grid[0])
ways = [[0] * cols for _ in range(rows)]
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == "#":
            continue
        if r == 0 and c == 0:
            ways[r][c] = 1
        else:
            ways[r][c] = (ways[r - 1][c] if r else 0) + (ways[r][c - 1] if c else 0)
print(ways[-1][-1])
```

```tests
in:
3
...
...
...
out:
6
---
in:
3
...
.#.
...
out:
2
---
in:
2
.#
#.
out:
0
---
in:
1
.....
out:
1
---
in:
4
....
.#..
...#
#...
out:
3
```

<!-- explain -->
**Theory.** A cell can only be entered from above or from the left, so its number of paths is the sum of those two. Filling the table row by row means both are ready when needed: O(rows × cols) instead of trying every path, which grows exponentially.

**Practice.** Leave blocked cells at 0 so they add nothing. Treat the top row and left column carefully: `ways[r - 1]` with `r == 0` would wrap around to the last row in Python.
<!-- /task -->

<!-- task -->
## Fewest coins

The first line holds the coin values, the second the amount. Print the fewest coins that make the amount exactly (any coin may be used any number of times), then the coins used from largest to smallest separated by spaces; print `impossible` if it cannot be done, and `0` alone for an amount of 0. When several sets are equally small, pick the one found by trying the coins in the order given.

```python starter
coins = [int(x) for x in input().split()]
amount = int(input())
# your code here
```

```python solution
coins = [int(x) for x in input().split()]
amount = int(input())
INF = float("inf")
best = [0] + [INF] * amount
last = [0] * (amount + 1)
for a in range(1, amount + 1):
    for c in coins:
        if c <= a and best[a - c] + 1 < best[a]:
            best[a] = best[a - c] + 1
            last[a] = c
if best[amount] == INF:
    print("impossible")
else:
    print(best[amount])
    used = []
    while amount > 0:
        used.append(last[amount])
        amount -= last[amount]
    if used:
        print(" ".join(map(str, sorted(used, reverse=True))))
```

```tests
in:
1 3 4
6
out:
2
3 3
---
in:
100 200 500 1000
1800
out:
4
1000 500 200 100
---
in:
5 10
3
out:
impossible
---
in:
1 5 6
10
out:
2
5 5
---
in:
2
0
out:
0
```

<!-- explain -->
**Theory.** `best[a]` is the fewest coins for amount `a`, and the last coin used must be one of the coins, so `best[a] = 1 + min(best[a - c])`. Every amount is solved once from smaller ones: O(amount × coins).

**Practice.** Store the coin that gave each best answer in `last`; walking back from the amount with it rebuilds the actual coins, the same way BFS rebuilds a path.
<!-- /task -->
