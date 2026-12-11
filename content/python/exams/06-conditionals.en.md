---
title: Exam: Making decisions
---

<!-- quiz -->
1. Which values count as false in an `if`?
   - [ ] Only `False`
   - [x] `False`, `None`, `0`, `""` and empty collections
   - [ ] Every string
   > Python treats zero, empty and `None` values as false; everything else is true. That is why `if items:` checks for a non-empty list.
2. In an `if` / `elif` chain, how many branches run?
   - [ ] Every branch whose condition is true
   - [x] At most one: the first true one
   - [ ] Always exactly one
   > Python tests the conditions in order and runs only the first one that is true. With no `else`, possibly none runs.
3. What does `"pass" if score >= 60 else "fail"` give for `score = 60`?
   - [x] `"pass"`
   - [ ] `"fail"`
   - [ ] A syntax error
   > A conditional expression picks the first value when the condition is true; 60 >= 60 is true.
4. In `match command:`, what does `case _:` match?
   - [ ] Only an empty string
   - [x] Anything not matched by an earlier case
   - [ ] Only underscores
   > `_` is the wildcard pattern, like a final `else`.
<!-- /quiz -->

<!-- task -->
## Grade

Read a score from 0 to 100 and print its grade: `A` for 85 and above, `B` for 70 to 84, `C` for 55 to 69, `D` for 40 to 54 and `E` below 40. If the number is outside 0 to 100, print `invalid`.

```python starter
score = int(input())
# your code here
```

```python solution
score = int(input())
if not 0 <= score <= 100:
    print("invalid")
elif score >= 85:
    print("A")
elif score >= 70:
    print("B")
elif score >= 55:
    print("C")
elif score >= 40:
    print("D")
else:
    print("E")
```

```tests
in:
85
out:
A
---
in:
84
out:
B
---
in:
55
out:
C
---
in:
40
out:
D
---
in:
0
out:
E
---
in:
101
out:
invalid
---
in:
-5
out:
invalid
```

<!-- explain -->
**Theory.** An `if`/`elif` chain stops at the first true condition, so after `score >= 85` fails you already know the score is below 85; the next test only needs `score >= 70`. Chained comparisons like `0 <= score <= 100` read like maths.

**Practice.** Check the invalid case first (a guard), then go from the highest grade down. The boundaries are where mistakes hide: test 84, 85, 55 and 40, exactly what the hidden tests do.
<!-- /task -->

<!-- task -->
## Triangle type

Read three side lengths (whole numbers) on one line. Print `not a triangle` if they cannot form a triangle (the sum of any two sides must be greater than the third), otherwise `equilateral` (all equal), `isosceles` (exactly two equal) or `scalene` (all different).

```python starter
a, b, c = map(int, input().split())
# your code here
```

```python solution
a, b, c = map(int, input().split())
if a + b <= c or a + c <= b or b + c <= a:
    print("not a triangle")
elif a == b == c:
    print("equilateral")
elif a == b or b == c or a == c:
    print("isosceles")
else:
    print("scalene")
```

```tests
in:
3 3 3
out:
equilateral
---
in:
5 5 8
out:
isosceles
---
in:
3 4 5
out:
scalene
---
in:
1 2 3
out:
not a triangle
---
in:
8 5 5
out:
isosceles
---
in:
10 1 1
out:
not a triangle
```

<!-- explain -->
**Theory.** Order matters in an `elif` chain: "equilateral" must be checked before "isosceles", because three equal sides also have two equal sides. `a == b == c` is a chained comparison meaning `a == b and b == c`.

**Practice.** Reject impossible input first. `1 2 3` looks fine but is flat: 1 + 2 is not greater than 3. Sorting the sides (`a, b, c = sorted(...)`) lets you check just `a + b <= c`.
<!-- /task -->
