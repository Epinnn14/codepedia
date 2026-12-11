---
title: Exam: Functional tools
---

<!-- quiz -->
1. What does `map(f, items)` return in Python 3?
   - [ ] A list
   - [x] A lazy iterator
   - [ ] A tuple
   > `map` and `filter` compute values on demand; wrap them in `list(...)` to see them all.
2. What happens when you loop over the same generator twice?
   - [ ] The second loop sees the values again
   - [x] The second loop sees nothing
   - [ ] An error
   > A generator is used up after one pass; call the generator function again for a fresh one.
3. What does a closure remember?
   - [ ] Nothing
   - [x] The variables of the function call that created it
   - [ ] Every global variable at the time
   > An inner function keeps access to the enclosing call’s variables even after that call returns.
4. `@timer` above `def work():` is shorthand for…
   - [x] `work = timer(work)`
   - [ ] `timer = work(timer)`
   - [ ] `work.timer = True`
   > A decorator receives the function and its return value replaces it.
<!-- /quiz -->

<!-- task -->
## Sort people

Each input line holds a name and an age (`name age`). Print the people sorted by age from oldest to youngest, and by name A to Z when ages are equal, as `name (age)`. Then print the names of everyone under 18, separated by commas and spaces, using `filter` and `map` (print `-` if there are none).

```python starter
import sys

people = [(name, int(age)) for name, age in (line.split() for line in sys.stdin if line.strip())]
# your code here
```

```python solution
import sys

people = [(name, int(age)) for name, age in (line.split() for line in sys.stdin if line.strip())]
for name, age in sorted(people, key=lambda p: (-p[1], p[0])):
    print(f"{name} ({age})")
young = list(map(lambda p: p[0], filter(lambda p: p[1] < 18, people)))
print(", ".join(young) if young else "-")
```

```tests
in:
Rina 17
Andi 30
Budi 30
Cici 9
out:
Andi (30)
Budi (30)
Rina (17)
Cici (9)
Rina, Cici
---
in:
Sam 40
out:
Sam (40)
-
---
in:
b 1
a 1
out:
a (1)
b (1)
b, a
```

<!-- explain -->
**Theory.** A `key` function turns each item into the value to compare; a tuple key `(-age, name)` sorts by age descending, then name ascending. `filter` keeps items that pass a test and `map` transforms each one; both are lazy until `list` or `join` consumes them.

**Practice.** The under-18 list keeps the **input** order, because it filters `people`, not the sorted list. A list comprehension (`[n for n, a in people if a < 18]`) is the more common Python style; `map`/`filter` with `lambda` is shown here because the task asks for it.
<!-- /task -->

<!-- task -->
## Fibonacci generator

Write a generator `fib()` that yields the Fibonacci numbers 0, 1, 1, 2, 3, 5, … forever. Read `n` and print the first `n` numbers on one line (use `itertools.islice`), then the sum of the even ones among them.

```python starter
from itertools import islice


def fib():
    # your code here
    yield 0


n = int(input())
first = list(islice(fib(), n))
print(" ".join(map(str, first)))
print(sum(x for x in first if x % 2 == 0))
```

```python solution
from itertools import islice


def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


n = int(input())
first = list(islice(fib(), n))
print(" ".join(map(str, first)))
print(sum(x for x in first if x % 2 == 0))
```

```tests
in:
7
out:
0 1 1 2 3 5 8
10
---
in:
1
out:
0
0
---
in:
12
out:
0 1 1 2 3 5 8 13 21 34 55 89
44
---
in:
0
out:

0
```

<!-- explain -->
**Theory.** `yield` pauses the function and hands out one value; the next request resumes right after it. An infinite generator is safe because nothing is computed until asked, and `islice` asks for exactly `n` values.

**Practice.** The tuple assignment `a, b = b, a + b` updates both numbers at once; writing `a = b` then `b = a + b` uses the new `a` and gives the wrong sequence. Turning the slice into a list lets you use it twice (print and sum).
<!-- /task -->
