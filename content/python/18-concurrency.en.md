---
title: Concurrency
level: advanced
minutes: 40
summary: Doing several things at once with asyncio (coroutines, tasks, gather, timeouts, queues), and when to use threads or processes instead.
---

## Waiting versus working

Most programs spend much of their time **waiting**: for a web server to answer, a file to load, a database to reply. That is **I/O-bound** work. Other work keeps the processor busy, like resizing images or crunching numbers: **CPU-bound** work.

- **Concurrency** means several tasks are in progress at the same time, taking turns. It speeds up I/O-bound work, because while one task waits, another runs.
- **Parallelism** means tasks literally run at the same instant on different processor cores. Only that speeds up CPU-bound work.

Python offers three tools: `asyncio` (many tasks on one thread, for I/O), threads (also mainly for I/O), and processes (for CPU work). This page teaches `asyncio` with runnable examples; threads and processes are shown at the end as code to run on your own computer, because Python in the browser cannot start threads.

## Coroutines and await

`async def` defines a **coroutine function**. Calling it does not run it yet; it creates a coroutine object. `await` runs another coroutine and, while that one waits, hands control back to the **event loop**, which runs whichever task is ready. `asyncio.run(main())` starts the loop and runs `main` to the end.

<!-- diagram: event-loop -->

```python run
import asyncio
import time

async def fetch(name, seconds):
    print(f"start {name}")
    await asyncio.sleep(seconds)      # stands in for a network request
    print(f"done  {name}")
    return f"{name} data"

async def one_by_one():
    for name in ["users", "orders", "stock"]:
        await fetch(name, 0.3)

async def together():
    results = await asyncio.gather(
        fetch("users", 0.3), fetch("orders", 0.3), fetch("stock", 0.3)
    )
    print(results)

def timed(job):
    t = time.perf_counter()
    asyncio.run(job())
    print(f"{job.__name__}: {time.perf_counter() - t:.1f} s")

timed(one_by_one)
print()
timed(together)
```
```output
start users
done  users
start orders
done  orders
start stock
done  stock
one_by_one: 0.9 s

start users
start orders
start stock
done  users
done  orders
done  stock
['users data', 'orders data', 'stock data']
together: 0.3 s
```

`gather` runs the coroutines concurrently and returns their results **in the order you passed them**, whatever order they finish in. Three waits of 0.3 s overlap, so the whole thing takes 0.3 s instead of 0.9 s.

## Tasks

`asyncio.create_task(coro)` schedules a coroutine to start running in the background and gives you a **Task** to await later. A `TaskGroup` (Python 3.11+) starts several tasks and waits for all of them when the `async with` block ends; if one fails, the others are cancelled.

```python run
import asyncio

async def cook(dish, minutes):
    await asyncio.sleep(minutes / 10)
    print(f"{dish} ready")
    return dish

async def main():
    async with asyncio.TaskGroup() as kitchen:
        rice = kitchen.create_task(cook("rice", 3))
        soup = kitchen.create_task(cook("soup", 2))
        print("both started, setting the table")
    print("served:", rice.result(), "and", soup.result())

asyncio.run(main())
```
```output
both started, setting the table
soup ready
rice ready
served: rice and soup
```

## Timeouts

Never wait forever on something outside your control. `asyncio.timeout` (or `wait_for`) cancels the operation and raises `TimeoutError` when time runs out.

```python run
import asyncio

async def slow_server():
    await asyncio.sleep(2)
    return "finally"

async def main():
    try:
        async with asyncio.timeout(0.5):
            print(await slow_server())
    except TimeoutError:
        print("gave up after 0.5 s, using the cached copy")

asyncio.run(main())
```
```output
gave up after 0.5 s, using the cached copy
```

## Producers and consumers with a queue

An `asyncio.Queue` passes work between tasks safely. Producers `put` items; consumers `get` them. `join()` waits until every item has been marked done.

```python run
import asyncio

async def producer(queue):
    for n in range(1, 6):
        await queue.put(f"order {n}")
        await asyncio.sleep(0.05)

async def worker(name, queue):
    while True:
        order = await queue.get()
        await asyncio.sleep(0.12)          # packing takes a while
        print(f"{name} packed {order}")
        queue.task_done()

async def main():
    queue = asyncio.Queue()
    workers = [asyncio.create_task(worker(w, queue)) for w in ("Ana", "Budi")]
    await producer(queue)
    await queue.join()                     # wait until all orders are done
    for w in workers:
        w.cancel()                         # workers loop forever; stop them

asyncio.run(main())
```
```output
Ana packed order 1
Budi packed order 2
Ana packed order 3
Budi packed order 4
Ana packed order 5
```

To limit how many tasks do something at once (for example, at most 3 downloads), wrap that part in `async with semaphore:` using an `asyncio.Semaphore(3)`.

## Do not block the loop

The loop can switch tasks only at an `await`. A normal blocking call such as `time.sleep` or a heavy calculation freezes **every** task until it finishes.

```python run
import asyncio
import time

async def ticker():
    for _ in range(3):
        print("tick", round(time.perf_counter() - start, 1))
        await asyncio.sleep(0.2)

async def bad_job():
    time.sleep(0.6)                   # blocks the whole loop
    print("bad job done")

async def good_job():
    await asyncio.sleep(0.6)          # lets other tasks run
    print("good job done")

async def main(job):
    await asyncio.gather(ticker(), job())

for job in (bad_job, good_job):
    start = time.perf_counter()
    asyncio.run(main(job))
```
```output
tick 0.0
bad job done
tick 0.6
tick 0.8
tick 0.0
tick 0.2
tick 0.4
good job done
```

With `bad_job`, the ticks stall for 0.6 s. For blocking code you cannot rewrite, `await asyncio.to_thread(func, ...)` runs it in a thread so the loop stays free.

## Threads

Threads run functions concurrently inside one process and share its memory. They suit I/O-bound code that uses ordinary blocking libraries. Because threads share data, two threads updating the same value can interleave and lose updates, so protect shared state with a `Lock`.

```python
import threading
from concurrent.futures import ThreadPoolExecutor
import urllib.request

counter = 0
lock = threading.Lock()

def add_many():
    global counter
    for _ in range(100_000):
        with lock:                 # without the lock, updates can be lost
            counter += 1

threads = [threading.Thread(target=add_many) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()                       # wait for each thread to finish
print(counter)                     # 400000

def size(url):
    with urllib.request.urlopen(url, timeout=10) as r:
        return url, len(r.read())

urls = ["https://example.com", "https://www.python.org"]
with ThreadPoolExecutor(max_workers=4) as pool:
    for url, n in pool.map(size, urls):
        print(url, n)
```

In the standard CPython build, the **Global Interpreter Lock** (GIL) lets only one thread run Python code at a time, so threads do not make CPU-bound Python faster. Python 3.13 introduced an optional free-threaded build without the GIL, and 3.14 made it officially supported; it is still a separate download (`python3.14t`), not the default.

## Processes for CPU-bound work

To use several cores for heavy calculation, run work in separate **processes**. Each has its own interpreter and memory, so arguments and results are copied between them.

```python
from concurrent.futures import ProcessPoolExecutor

def count_primes(limit):
    return sum(all(n % d for d in range(2, int(n ** 0.5) + 1)) for n in range(2, limit))

if __name__ == "__main__":          # required: child processes import this file
    with ProcessPoolExecutor() as pool:
        print(list(pool.map(count_primes, [50_000, 60_000, 70_000, 80_000])))
```

**Choosing:** many network or disk waits → `asyncio` (or threads with blocking libraries); heavy computation → processes; a mix → `asyncio` with `to_thread` or a process pool for the heavy parts.

<!-- quiz -->
1. What does `asyncio.gather(a(), b(), c())` return?
   - [ ] The result of whichever coroutine finishes first
   - [x] A list of results in the order the coroutines were passed
   - [ ] A list of results in the order they finished
   > gather keeps the argument order, even though the coroutines run concurrently.
2. Why does `time.sleep(1)` inside an `async def` cause trouble?
   - [x] It blocks the event loop, so no other task can run during that second
   - [ ] It raises an error inside coroutines
   - [ ] It sleeps twice as long
   > Tasks can only switch at an `await`; use `await asyncio.sleep(1)`.
3. Which tool speeds up CPU-bound pure-Python work on a standard CPython build?
   - [ ] asyncio
   - [ ] Threads
   - [x] Processes, for example ProcessPoolExecutor
   > The GIL lets one thread run Python at a time; processes each have their own interpreter.
4. What is a Lock for?
   - [ ] Making threads start faster
   - [x] Letting only one thread at a time change shared data
   - [ ] Stopping the program from exiting
   > Without it, concurrent read-modify-write steps can interleave and lose updates.
<!-- /quiz -->
