---
title: Exam: Input and output
---

<!-- quiz -->
1. How do you read three numbers given on one line, like `3 8 1`?
   - [ ] `a, b, c = int(input())`
   - [x] `a, b, c = map(int, input().split())`
   - [ ] `a = input(); b = input(); c = input()`
   > `split()` cuts the line into pieces and `map(int, ...)` converts each one; unpacking assigns them.
2. What does `f"{3.14159:.2f}"` produce?
   - [x] `3.14`
   - [ ] `3.15`
   - [ ] `3.1`
   > `.2f` means fixed-point with two decimals, rounded.
3. How do you read every line until the input ends?
   - [ ] `while True: input()` and nothing else
   - [x] `for line in sys.stdin:`
   - [ ] `input(all=True)`
   > Looping over `sys.stdin` stops at the end of the input. `input()` raises `EOFError` there instead.
4. What is the result of `print("a", "b", sep="-", end="!\n")`?
   - [ ] `a b!`
   - [x] `a-b!`
   - [ ] `a-b-!`
   > `sep` goes between the arguments and `end` after the last one.
<!-- /quiz -->

<!-- task -->
## Sum and average

The first line holds `n`, the second line `n` whole numbers separated by spaces (n ≥ 1). Print their sum on the first line and their average with two decimals on the second.

```text
input: 4             output: 20
       2 9 4 5               5.00
```

```python starter
n = int(input())
# your code here
```

```python solution
n = int(input())
numbers = list(map(int, input().split()))
total = sum(numbers)
print(total)
print(f"{total / n:.2f}")
```

```tests
in:
4
2 9 4 5
out:
20
5.00
---
in:
1
7
out:
7
7.00
---
in:
3
1 2 2
out:
5
1.67
---
in:
5
-3 0 3 10 -10
out:
0
0.00
```

<!-- explain -->
**Theory.** One `input()` reads one line, however many numbers it holds. `split()` turns it into a list of strings and `map(int, ...)` converts each one. Dividing with `/` always gives a float, which `:.2f` shows with two decimals.

**Practice.** Reading the numbers with `n` separate `input()` calls fails here, because all numbers are on the same line. Use `sum()` instead of a manual loop, and format only when printing.
<!-- /task -->

<!-- task -->
## Receipt

Each input line holds an item name (one word) and a price (a whole number), separated by a space, until the input ends. Print each item as a row with the name left-aligned in 10 characters and the price right-aligned in 8, then a line of 18 `-`, then `TOTAL` aligned the same way.

```text
input:  tea 4500        output: tea           4500
        bread 12000             bread        12000
                                ------------------
                                TOTAL        16500
```

```python starter
import sys

total = 0
for line in sys.stdin:
    # your code here
    pass
```

```python solution
import sys

total = 0
for line in sys.stdin:
    name, price = line.split()
    price = int(price)
    total += price
    print(f"{name:<10}{price:>8}")
print("-" * 18)
print(f"{'TOTAL':<10}{total:>8}")
```

```tests
in:
tea 4500
bread 12000
out:
tea           4500
bread        12000
------------------
TOTAL        16500
---
in:
rice 72000
out:
rice         72000
------------------
TOTAL        72000
---
in:
a 1
b 2
c 3
out:
a                1
b                2
c                3
------------------
TOTAL            6
```

<!-- explain -->
**Theory.** Format specs set width and alignment: `:<10` pads on the right to 10 characters, `:>8` pads on the left to 8. Looping over `sys.stdin` reads lines until the input ends.

**Practice.** Keep a running total while printing each row, and print the total after the loop, not inside it. Aligning `TOTAL` with the same `:<10` keeps the column straight.
<!-- /task -->
