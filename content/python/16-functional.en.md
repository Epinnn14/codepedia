---
title: Functional tools
level: advanced
minutes: 35
summary: Functions as values, closures, map and filter, generators and lazy pipelines, itertools and functools, and decorators.
---

## Functions are values

In Python a function is an object like any other. You can store it in a variable, put it in a dictionary, pass it to another function, and return it from one. A function that takes or returns functions is called a **higher-order function**.

```python run
def shout(text):
    return text.upper() + "!"

def whisper(text):
    return text.lower() + "..."

styles = {"loud": shout, "quiet": whisper}
for name, style in styles.items():
    print(name, "->", style("Hello"))

words = ["kiwi", "Banana", "fig", "apple"]
print(sorted(words, key=len))
print(sorted(words, key=str.lower))
print(max(words, key=lambda w: w.count("a")))
```
```output
loud -> HELLO!
quiet -> hello...
['fig', 'kiwi', 'apple', 'Banana']
['apple', 'Banana', 'fig', 'kiwi']
Banana
```

A `lambda` is a small anonymous function written as one expression. Use it for short `key=` arguments; give anything longer a proper `def` and a name.

## Closures

A function defined inside another function remembers the variables around it, even after the outer function has returned. That remembered environment is a **closure**, and it lets you build configured functions.

```python run
def make_counter(step=1):
    count = 0
    def counter():
        nonlocal count          # assign to the outer variable, not a new local
        count += step
        return count
    return counter

by_one = make_counter()
by_ten = make_counter(10)
print(by_one(), by_one(), by_one())
print(by_ten(), by_ten())
print(by_one())
```
```output
1 2 3
10 20
4
```

Each call to `make_counter` creates a separate `count`, so the two counters do not interfere.

## map, filter and comprehensions

`map(f, items)` applies `f` to every item; `filter(pred, items)` keeps the items for which `pred` is true. Both return lazy iterators. In Python a comprehension usually reads better for the same job.

```python run
prices = [12000, 4500, 30000, 8000]

with_tax = list(map(lambda p: round(p * 1.11), prices))
cheap = list(filter(lambda p: p < 10000, prices))
print(with_tax, cheap)

# the same with comprehensions
print([round(p * 1.11) for p in prices], [p for p in prices if p < 10000])

from functools import reduce
print(reduce(lambda total, p: total + p, prices, 0), sum(prices))
```
```output
[13320, 4995, 33300, 8880] [4500, 8000]
[13320, 4995, 33300, 8880] [4500, 8000]
54500 54500
```

`reduce` folds a sequence into one value. Built-ins like `sum`, `max`, `any` and `all` cover the common cases more clearly.

## Generators: values on demand

A function containing `yield` is a **generator**. Calling it returns an iterator that runs the body only as far as the next `yield`, pauses, and continues when the next value is requested. Nothing is computed until someone asks, so a generator can even be infinite.

```python run
def countdown(n):
    print("  (starting)")
    while n > 0:
        yield n
        n -= 1
    print("  (finished)")

gen = countdown(3)
print("created, nothing ran yet")
print(next(gen))
print(next(gen))
for value in gen:          # takes the rest
    print(value)

squares = (x * x for x in range(1_000_000))   # generator expression: no list built
print(sum(x for x in squares if x % 7 == 0))
```
```output
created, nothing ran yet
  (starting)
3
2
1
  (finished)
47619404762214285
```

## Lazy pipelines

Chained generators form a **pipeline**: each stage pulls one item at a time from the stage before, so even a huge input needs almost no memory.

<!-- diagram: pipeline -->

```python run
import itertools

log = """\
200 /home 12ms
500 /pay 340ms
200 /cart 25ms
404 /old 3ms
500 /pay 512ms
200 /home 9ms""".splitlines()

def parse(lines):
    for line in lines:
        status, path, ms = line.split()
        yield int(status), path, int(ms.removesuffix("ms"))

def errors(records):
    return (r for r in records if r[0] >= 500)

slowest_errors = sorted(errors(parse(log)), key=lambda r: -r[2])
print(slowest_errors)

# itertools: building blocks for iterators
evens = itertools.count(0, 2)
print(list(itertools.islice(evens, 5)))
print(list(itertools.accumulate([3, 1, 4, 1, 5])))
pairs = itertools.groupby(sorted(parse(log), key=lambda r: r[0]), key=lambda r: r[0])
print({status: len(list(group)) for status, group in pairs})
```
```output
[(500, '/pay', 512), (500, '/pay', 340)]
[0, 2, 4, 6, 8]
[3, 4, 8, 9, 14]
{200: 3, 404: 1, 500: 2}
```

A generator can be consumed only **once**. After the first loop it is empty; call the generator function again for a fresh one.

## functools: partial and cache

```python run
from functools import partial, lru_cache

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square(9), list(map(square, [1, 2, 3])))

calls = 0

@lru_cache(maxsize=None)
def fib(n):
    global calls
    calls += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80), "computed with", calls, "calls")
```
```output
81 [1, 4, 9]
23416728348467685 computed with 81 calls
```

Without the cache, `fib(80)` would make about 76 quadrillion calls, centuries of work for Python. `lru_cache` remembers results by argument, which is safe only for **pure** functions: ones whose result depends only on their arguments and that change nothing outside.

## Decorators

A **decorator** is a function that takes a function and returns a replacement, usually a wrapper that adds behaviour before or after the original. `@name` above a `def` is shorthand for `f = name(f)`.

```python run
import functools

def logged(func):
    @functools.wraps(func)          # keep the original name and docstring
    def wrapper(*args, **kwargs):
        print(f"-> {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"<- {func.__name__} = {result!r}")
        return result
    return wrapper

def retry(times):
    def decorate(func):
        @functools.wraps(func)
        def wrapper(*args):
            for attempt in range(1, times + 1):
                try:
                    return func(*args)
                except ConnectionError as e:
                    print(f"   attempt {attempt} failed: {e}")
            raise ConnectionError(f"gave up after {times} attempts")
        return wrapper
    return decorate

@logged
def add(a, b):
    return a + b

answers = iter([ConnectionError("timeout"), ConnectionError("timeout"), "pong"])

@retry(times=3)
def ping(host):
    result = next(answers)
    if isinstance(result, Exception):
        raise result
    return result

add(2, 3)
print(ping("example.com"), add.__name__)
```
```output
-> add(2, 3)
<- add = 5
   attempt 1 failed: timeout
   attempt 2 failed: timeout
pong add
```

`retry(times=3)` is a decorator **factory**: it takes settings and returns the actual decorator. You have already met decorators from the standard library: `@property`, `@staticmethod`, `@dataclass` and `@lru_cache`.

<!-- quiz -->
1. What does calling a generator function return?
   - [ ] A list of all the yielded values
   - [x] An iterator that runs the body only when values are requested
   - [ ] The first yielded value
   > Generators are lazy; the body runs up to each `yield` on demand.
2. Why does each counter from `make_counter()` keep its own count?
   - [x] Each call creates a new `count`, captured by the inner function's closure
   - [ ] Python copies global variables into every function
   - [ ] `nonlocal` makes the variable private to the class
   > Closures capture the variables of the call that created them.
3. When is `@lru_cache` safe to use?
   - [ ] On any function that is slow
   - [ ] Only on functions without arguments
   - [x] On pure functions, whose result depends only on their arguments
   > A cached result would be wrong if the function read or changed outside state.
4. What is `@logged` above `def add` shorthand for?
   - [ ] `logged = add(logged)`
   - [x] `add = logged(add)`
   - [ ] `add.logged = True`
   > The decorator receives the function and its return value replaces it.
<!-- /quiz -->
