---
title: Exam: Sorting algorithms
---

<!-- quiz -->
1. On which input does insertion sort do the least work?
   - [ ] A list in reverse order
   - [x] A list that is already sorted
   - [ ] A random list
   > Each new item is compared once with its left neighbour and stays put: O(n).
2. What does `merge([1, 4, 9], [2, 3, 10])` produce?
   - [ ] `[1, 4, 9, 2, 3, 10]`
   - [x] `[1, 2, 3, 4, 9, 10]`
   - [ ] `[1, 2, 4, 3, 9, 10]`
   > Merging repeatedly takes the smaller of the two front items, so two sorted lists become one sorted list.
3. Which call sorts people by age, oldest first?
   - [x] `sorted(people, key=lambda p: p.age, reverse=True)`
   - [ ] `sorted(people, reverse=p.age)`
   - [ ] `people.sort(p.age)`
   > `key` says what to compare and `reverse=True` puts the largest first.
4. Why does Python not use merge sort or insertion sort alone?
   - [x] Timsort combines them: merge sort for O(n log n), insertion sort for short or nearly sorted runs
   - [ ] Both are too slow for lists
   - [ ] It uses bubble sort
   > Real data often has sorted stretches, which Timsort finds and uses.
<!-- /quiz -->

<!-- task -->
## Insertion sort, shift by shift

The first line holds numbers separated by spaces. Sort them with insertion sort written yourself (no `sorted` or `sort`). After placing each item from the second one on, print the list, items separated by spaces. Finally print `shifts: S`, the total number of times an item moved one place to the right.

```python starter
a = [int(x) for x in input().split()]
shifts = 0
# your code here
```

```python solution
a = [int(x) for x in input().split()]
shifts = 0
for i in range(1, len(a)):
    current = a[i]
    j = i - 1
    while j >= 0 and a[j] > current:
        a[j + 1] = a[j]
        shifts += 1
        j -= 1
    a[j + 1] = current
    print(" ".join(map(str, a)))
print("shifts:", shifts)
```

```tests
in:
5 2 9 1 6
out:
2 5 9 1 6
2 5 9 1 6
1 2 5 9 6
1 2 5 6 9
shifts: 5
---
in:
1 2 3 4
out:
1 2 3 4
1 2 3 4
1 2 3 4
shifts: 0
---
in:
4 3 2 1
out:
3 4 2 1
2 3 4 1
1 2 3 4
shifts: 6
---
in:
7
out:
shifts: 0
```

<!-- explain -->
**Theory.** The number of shifts equals the number of pairs that are in the wrong order. A sorted list has none (O(n) work); a reversed list of n items has n(n - 1)/2, which is why the worst case is O(n²).

**Practice.** Hold the item in `current` while bigger items shift right, then drop it into the gap at `j + 1`. Use `>`, not `>=`, so equal items keep their order and the sort stays stable.
<!-- /task -->

<!-- task -->
## Leaderboard

The first line holds the number of players n, then n lines `name points minutes`. Print the leaderboard: most points first; on equal points, fewer minutes first; on equal points and minutes, by name A to Z. Print each as `rank. name points`.

```python starter
n = int(input())
players = []
for _ in range(n):
    name, points, minutes = input().split()
    players.append((name, int(points), int(minutes)))
# your code here
```

```python solution
n = int(input())
players = []
for _ in range(n):
    name, points, minutes = input().split()
    players.append((name, int(points), int(minutes)))
ranked = sorted(players, key=lambda p: (-p[1], p[2], p[0]))
for i, (name, points, _) in enumerate(ranked, start=1):
    print(f"{i}. {name} {points}")
```

```tests
in:
4
Sari 30 12
Budi 45 20
Ana 30 10
Dewi 45 20
out:
1. Budi 45
2. Dewi 45
3. Ana 30
4. Sari 30
---
in:
1
Eko 0 5
out:
1. Eko 0
---
in:
3
Citra 10 5
Bayu 10 5
Adi 10 5
out:
1. Adi 10
2. Bayu 10
3. Citra 10
```

<!-- explain -->
**Theory.** A tuple key compares its first element, then the next on ties, so one sort handles all three rules. Negating the points sorts them from high to low while minutes and names still go from low to high.

**Practice.** `key=lambda p: (-p[1], p[2], p[0])` replaces three nested comparisons, and `enumerate(..., start=1)` numbers the ranks from 1.
<!-- /task -->
