---
title: Stacks, queues and heaps
level: dsa
minutes: 25
summary: A stack (last in, first out) with a list, a queue (first in, first out) with deque, checking brackets with a stack, and always getting the smallest item first with heapq.
---

## A stack: last in, first out

A **stack** is like a pile of plates: you put things on top and take them from the top. The last item in is the first out (LIFO). A Python list is a good stack, because `append` and `pop` at the end are O(1).

```python run
history = []
for page in ["home", "products", "cart"]:
    history.append(page)           # push
    print("visit", page, history)

print("back from", history.pop())  # pop: the most recent first
print("back from", history.pop())
print("now on", history[-1])       # peek without removing
```
```output
visit home ['home']
visit products ['home', 'products']
visit cart ['home', 'products', 'cart']
back from cart
back from products
now on home
```

The browser's Back button, Undo in an editor and the call stack that runs your functions all work this way.

## Checking brackets with a stack

A classic use: are the brackets in an expression balanced? Every opening bracket goes on the stack; every closing bracket must match the one on top.

```python run
PAIRS = {")": "(", "]": "[", "}": "{"}

def balanced(text):
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack               # nothing left open

for s in ["(a[1] + b) * {c}", "(]", "((x)", "f(g(h()))"]:
    print(f"{s!r:22} {balanced(s)}")
```
```output
'(a[1] + b) * {c}'     True
'(]'                   False
'((x)'                 False
'f(g(h()))'            True
```

Step through `"((x)"` and watch an opening bracket stay on the stack at the end.

## A queue: first in, first out

A **queue** works like a line at a counter: the first to arrive is served first (FIFO). Removing from the front of a list with `pop(0)` is O(n), because every other item moves up one place. `collections.deque` is built for this: adding and removing at both ends is O(1).

```python run
from collections import deque

line = deque()
for customer in ["Ana", "Budi", "Citra"]:
    line.append(customer)          # join at the back
print(line)

while line:
    print("serving", line.popleft(), "| waiting:", list(line))
```
```output
deque(['Ana', 'Budi', 'Citra'])
serving Ana | waiting: ['Budi', 'Citra']
serving Budi | waiting: ['Citra']
serving Citra | waiting: []
```

Queues hold print jobs, messages between programs, and the places still to visit in breadth-first search, which you will meet in the graphs lesson.

## A heap: the smallest first

Sometimes the order of arrival does not matter, only priority: the hospital treats the most urgent patient first. A **heap** gives you the smallest item in O(1) and adds or removes items in O(log n). Python's `heapq` keeps a heap inside a normal list.

```python run
import heapq

tasks = []
heapq.heappush(tasks, (3, "write report"))
heapq.heappush(tasks, (1, "fix the server"))
heapq.heappush(tasks, (2, "answer email"))
print("next:", tasks[0])                  # the smallest is always at index 0

while tasks:
    priority, name = heapq.heappop(tasks)
    print(priority, name)

print(heapq.nsmallest(3, [42, 7, 19, 3, 25, 11]))
```
```output
next: (1, 'fix the server')
1 fix the server
2 answer email
3 write report
[3, 7, 11]
```

Tuples compare by their first element, so `(priority, name)` pairs come out in priority order. For "largest first", push negative priorities.

| Structure | Add | Remove | Python |
| --- | --- | --- | --- |
| stack | O(1) at the top | O(1) from the top | `list.append`, `list.pop` |
| queue | O(1) at the back | O(1) from the front | `deque.append`, `deque.popleft` |
| heap | O(log n) | O(log n), smallest first | `heapq.heappush`, `heapq.heappop` |

<!-- quiz -->
1. You push 1, 2, 3 onto a stack and pop once. What comes out?
   - [ ] 1
   - [x] 3
   - [ ] 2
   > Last in, first out: 3 was pushed last.
2. Why use `deque.popleft()` instead of `list.pop(0)` for a queue?
   - [x] `pop(0)` moves every other item, O(n); `popleft` is O(1)
   - [ ] `list.pop(0)` removes from the end
   - [ ] deques sort their items
   > A list keeps its items side by side, so removing the first shifts all the rest.
3. In the bracket checker, what does a non-empty stack at the end mean?
   - [x] Some brackets were opened and never closed
   - [ ] There were too many closing brackets
   - [ ] The text is balanced
   > Every opening bracket waits on the stack until its closing partner removes it.
4. What does `heapq.heappop` return?
   - [ ] The item added last
   - [ ] The item added first
   - [x] The smallest item
   > A heap always keeps its smallest item at the front.
<!-- /quiz -->
