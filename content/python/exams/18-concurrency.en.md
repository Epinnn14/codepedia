---
title: Exam: Concurrency
---

<!-- quiz -->
1. Which kind of work does `asyncio` speed up?
   - [ ] CPU-bound number crunching
   - [x] I/O-bound waiting, such as network requests
   - [ ] Both equally
   > Tasks take turns on one thread; overlapping waits saves time, but heavy computation still runs one at a time.
2. In what order does `asyncio.gather(a(), b())` return results?
   - [ ] The order they finish
   - [x] The order they were passed
   - [ ] Random
   > Results line up with the arguments, whatever order the tasks finish in.
3. Why is `time.sleep(1)` inside an `async def` a problem?
   - [x] It blocks the whole event loop
   - [ ] It raises an error
   - [ ] It only sleeps 0.5 s
   > Tasks switch only at `await`. Use `await asyncio.sleep(1)`.
4. For CPU-heavy pure-Python work on a standard CPython build, what helps most?
   - [ ] Threads
   - [x] Processes (`ProcessPoolExecutor`)
   - [ ] More `await`
   > The GIL lets one thread run Python at a time; separate processes each have their own interpreter.
<!-- /quiz -->

<!-- task -->
## Finish order

Each input line holds a task name and a delay in milliseconds (all delays differ by at least 30 ms). Run all tasks **concurrently** with `asyncio`: each waits its delay with `asyncio.sleep` and then prints `done <name>`. After all finish, print the names in input order on one line, as returned by `asyncio.gather`.

```python starter
import asyncio
import sys

jobs = [(name, int(ms)) for name, ms in (line.split() for line in sys.stdin if line.strip())]


async def task(name: str, ms: int) -> str:
    # your code here
    return name


async def main():
    results = await asyncio.gather(*(task(n, ms) for n, ms in jobs))
    print(" ".join(results))


asyncio.run(main())
```

```python solution
import asyncio
import sys

jobs = [(name, int(ms)) for name, ms in (line.split() for line in sys.stdin if line.strip())]


async def task(name: str, ms: int) -> str:
    await asyncio.sleep(ms / 1000)
    print("done", name)
    return name


async def main():
    results = await asyncio.gather(*(task(n, ms) for n, ms in jobs))
    print(" ".join(results))


asyncio.run(main())
```

```tests
in:
slow 120
fast 30
mid 70
out:
done fast
done mid
done slow
slow fast mid
---
in:
a 40
b 80
out:
done a
done b
a b
---
in:
only 10
out:
done only
only
```

<!-- explain -->
**Theory.** `asyncio.gather` starts all coroutines at once; while one waits in `asyncio.sleep`, the event loop runs the others, so "done" lines appear in order of delay. `gather` still returns the results in the order you passed the coroutines.

**Practice.** The sleep must be awaited (`await asyncio.sleep(...)`); calling `time.sleep` would block the loop and make the tasks finish in input order. Convert milliseconds to seconds with `/ 1000`.
<!-- /task -->

<!-- task -->
## Workers and a queue

The input holds whole numbers, one per line. Put them all in an `asyncio.Queue`, start 3 worker tasks that take numbers from the queue and add their **squares** to a shared total, wait with `queue.join()` until every number is processed, then print the total and how many numbers each worker handled, sorted from most to fewest (for example `4 3 3`).

Each worker must `await asyncio.sleep(0)` after each number so that the others get a turn.

```python starter
import asyncio
import sys

numbers = [int(line) for line in sys.stdin if line.strip()]


async def main():
    queue: asyncio.Queue[int] = asyncio.Queue()
    total = 0
    handled = [0, 0, 0]
    # your code here
    print(total)
    print(" ".join(map(str, sorted(handled, reverse=True))))


asyncio.run(main())
```

```python solution
import asyncio
import sys

numbers = [int(line) for line in sys.stdin if line.strip()]


async def main():
    queue: asyncio.Queue[int] = asyncio.Queue()
    total = 0
    handled = [0, 0, 0]

    async def worker(i: int):
        nonlocal total
        while True:
            n = await queue.get()
            total += n * n
            handled[i] += 1
            queue.task_done()
            await asyncio.sleep(0)

    for n in numbers:
        queue.put_nowait(n)
    workers = [asyncio.create_task(worker(i)) for i in range(3)]
    await queue.join()
    for w in workers:
        w.cancel()
    print(total)
    print(" ".join(map(str, sorted(handled, reverse=True))))


asyncio.run(main())
```

```tests
in:
1
2
3
4
5
6
7
8
9
10
out:
385
4 3 3
---
in:
3
4
out:
25
1 1 0
---
in:
-2
2
-2
out:
12
1 1 1
```

<!-- explain -->
**Theory.** A queue hands work to whichever worker is free. `task_done()` marks one item finished, and `queue.join()` waits until every item put in has been marked. Workers loop forever, so cancel them afterwards. Only one task runs at a time in asyncio, so updating `total` between awaits is safe without a lock.

**Practice.** `await asyncio.sleep(0)` yields to the loop so the three workers take turns and share the numbers; without it the first worker would take them all. `nonlocal total` lets the inner function update the variable of `main`.
<!-- /task -->
