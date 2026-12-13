---
title: Exam: Stacks, queues and heaps
---

<!-- quiz -->
1. A queue receives A, B, C in that order. What does the second removal return?
   - [ ] A
   - [x] B
   - [ ] C
   > First in, first out: A leaves first, then B.
2. Which structure gives you "undo the most recent action"?
   - [x] A stack
   - [ ] A queue
   - [ ] A set
   > The most recent action is on top of the stack and comes off first.
3. After `heappush` of 5, 1, 8, 3 into an empty heap `h`, what is `h[0]`?
   - [ ] 5
   - [x] 1
   - [ ] 3
   > A heap always keeps its smallest item at index 0; the rest is not fully sorted.
4. How do you get the largest item first from `heapq`?
   - [x] Push negated values and negate them again when popping
   - [ ] Call `heapq.reverse()`
   - [ ] Use `heappop(h, -1)`
   > `heapq` is a min-heap only; the biggest number becomes the smallest negative.
<!-- /quiz -->

<!-- task -->
## Bracket checker

Each line of input is one piece of text (read until the input ends). For each line print `ok` if the brackets `()`, `[]` and `{}` are balanced and correctly nested, otherwise `error at P`, where P is the position (from 0) of the first closing bracket with no matching opener, or the length of the line if brackets are still open at the end.

```python starter
import sys

PAIRS = {")": "(", "]": "[", "}": "{"}
for line in sys.stdin.read().splitlines():
    # your code here
    pass
```

```python solution
import sys

PAIRS = {")": "(", "]": "[", "}": "{"}
for line in sys.stdin.read().splitlines():
    stack = []
    error = None
    for i, ch in enumerate(line):
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                error = i
                break
    if error is None and stack:
        error = len(line)
    print("ok" if error is None else f"error at {error}")
```

```tests
in:
(a[1] + b) * {c}
(]
((x)
f(g(h()))
)
out:
ok
error at 1
error at 4
ok
error at 0
---
in:
no brackets here
[{()}]
{[}]
out:
ok
ok
error at 2
---
in:
print(len([1, 2]))
{"a": [1, 2}
out:
ok
error at 11
```

<!-- explain -->
**Theory.** The most recently opened bracket must close first: last in, first out, a stack. Anything still on the stack at the end was never closed.

**Practice.** `stack.pop()` both removes and returns the top, so the comparison checks the pair in one step. Test `not stack` first, or popping an empty list raises an error on a stray `)`.
<!-- /task -->

<!-- task -->
## Help desk

Each line is a command until the input ends: `arrive NAME PRIORITY` adds a customer (priority 1 is the most urgent), `serve` serves the most urgent customer, and among equal priorities the one who arrived first. For each `serve` print `serving NAME`, or `nobody waiting`. At the end print `waiting: N`.

```python starter
import heapq
import sys

heap = []
arrival = 0
for line in sys.stdin.read().splitlines():
    # your code here
    pass
```

```python solution
import heapq
import sys

heap = []
arrival = 0
for line in sys.stdin.read().splitlines():
    parts = line.split()
    if parts[0] == "arrive":
        heapq.heappush(heap, (int(parts[2]), arrival, parts[1]))
        arrival += 1
    elif heap:
        print("serving", heapq.heappop(heap)[2])
    else:
        print("nobody waiting")
print("waiting:", len(heap))
```

```tests
in:
arrive Ana 3
arrive Budi 1
arrive Citra 3
serve
serve
arrive Dewi 2
serve
out:
serving Budi
serving Ana
serving Dewi
waiting: 1
---
in:
serve
arrive Eko 5
out:
nobody waiting
waiting: 1
---
in:
arrive Zed 2
arrive Amir 2
serve
serve
serve
out:
serving Zed
serving Amir
nobody waiting
waiting: 0
```

<!-- explain -->
**Theory.** A heap returns the smallest item in O(log n). Pushing `(priority, arrival, name)` makes ties fall back to the arrival number, so equal priorities are served first come, first served.

**Practice.** The arrival counter matters: without it, two customers with the same priority would be compared by name, and Zed would wait behind Amir although he came first.
<!-- /task -->
