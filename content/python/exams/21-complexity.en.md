---
title: Exam: How fast is it? Big O
---

<!-- quiz -->
1. A function has a loop over n items with another loop over the same n items inside it. What is its Big O?
   - [ ] O(n)
   - [x] O(n²)
   - [ ] O(2n)
   > The inner loop runs n times for each of the n outer steps: n × n.
2. Which operation is O(1) on average?
   - [ ] `x in a_list`
   - [x] `key in a_dict`
   - [ ] `max(a_list)`
   > A dict finds a key through its hash; the other two look at every item.
3. An O(n) program takes 2 seconds for 1 million items. About how long for 3 million?
   - [ ] 2 seconds
   - [x] 6 seconds
   - [ ] 18 seconds
   > Linear time grows in proportion to n: three times the items, three times the time.
4. Why turn a list into a set before checking many values against it?
   - [ ] A set keeps the items in order
   - [x] Building the set costs one pass, and then every check is O(1) instead of O(n)
   - [ ] Sets use less memory
   > Paying O(n) once to save O(n) on every lookup is the classic trade of space for time.
<!-- /quiz -->

<!-- task -->
## Duplicates, fast

The first line holds numbers separated by spaces. Print the numbers that appear more than once, each once, in the order their **second** appearance happens, separated by spaces, or `none`. Use a set so the program stays O(n), even for a million numbers.

```python starter
numbers = input().split()
# your code here
```

```python solution
numbers = input().split()
seen, reported, out = set(), set(), []
for x in numbers:
    if x in seen and x not in reported:
        out.append(x)
        reported.add(x)
    seen.add(x)
print(" ".join(out) if out else "none")
```

```tests
in:
4 7 4 2 7 4 9
out:
4 7
---
in:
1 2 3
out:
none
---
in:
5 5 5 5
out:
5
---
in:
3 1 2 1 3
out:
1 3
```

<!-- explain -->
**Theory.** Checking `x in numbers[:i]` inside the loop would make this O(n²). A set answers "seen before?" in O(1), so the whole program is one pass: O(n).

**Practice.** Two sets do the work: `seen` for every value met so far, `reported` so a value printed once is not printed again on its third appearance.
<!-- /task -->

<!-- task -->
## Two numbers that add up

The first line holds numbers separated by spaces, the second a target. Print the positions (from 0) of the first pair of **different** positions whose numbers add up to the target, as `i j` with `i < j`; "first" means the smallest `j`, and for that `j` the smallest `i`. Print `none` if there is no such pair. Do it in one pass with a dictionary from value to its first position.

```python starter
numbers = [int(x) for x in input().split()]
target = int(input())
# your code here
```

```python solution
numbers = [int(x) for x in input().split()]
target = int(input())
first = {}
for j, x in enumerate(numbers):
    if target - x in first:
        print(first[target - x], j)
        break
    first.setdefault(x, j)
else:
    print("none")
```

```tests
in:
2 7 11 15
9
out:
0 1
---
in:
3 2 4
6
out:
1 2
---
in:
1 2 3
7
out:
none
---
in:
5 5 1
10
out:
0 1
---
in:
1 4 4 2 3
5
out:
0 1
```

<!-- explain -->
**Theory.** Trying every pair is O(n²). For each number you only need to know whether `target - x` appeared earlier, and a dictionary answers that in O(1): one pass, O(n).

**Practice.** Check before you store, so a number is never paired with itself. `setdefault` keeps the first position of each value, which gives the smallest `i`. A `for` loop's `else` runs only when the loop did not `break`.
<!-- /task -->
