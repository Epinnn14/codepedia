---
title: Exam: Interfaces and generics
---

<!-- quiz -->
1. What is "duck typing"?
   - [ ] Checking `type(x)` before every call
   - [x] Using any object that has the needed methods, whatever its class
   - [ ] A way to copy objects
   > If it has `area()`, it can be used as a shape. Python checks the method when it is called, not the class.
2. What happens when you create an object from an ABC with an unimplemented `@abstractmethod`?
   - [ ] It works, the method returns `None`
   - [x] `TypeError`: cannot instantiate
   - [ ] A warning only
   > Abstract base classes refuse to create objects until every abstract method is implemented.
3. What does a `typing.Protocol` give you?
   - [ ] A runtime check on every call
   - [x] A structural type that checkers like mypy verify, with no inheritance needed
   - [ ] Faster method calls
   > Protocols describe the shape an object must have; static checkers confirm it, while Python itself stays duck-typed.
4. In `def first[T](items: list[T]) -> T`, what is `T`?
   - [x] A type variable: the result has the same type as the items
   - [ ] A class named T
   - [ ] A runtime parameter
   > Generics (Python 3.12 syntax) link types together for checkers; they do nothing at run time.
<!-- /quiz -->

<!-- task -->
## Shapes by area

Each input line describes a shape: `circle r`, `square s` or `rect w h` (numbers may have decimals). Complete the classes so each has `area()` and `name()`, then print each shape as `name: area` with two decimals, from the largest area to the smallest. Use `math.pi`.

```python starter
import math
import sys
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def name(self) -> str: ...


# your code here


def parse(line: str) -> Shape:
    kind, *nums = line.split()
    values = [float(x) for x in nums]
    return {"circle": Circle, "square": Square, "rect": Rect}[kind](*values)


shapes = [parse(line) for line in sys.stdin if line.strip()]
for s in sorted(shapes, key=lambda s: s.area(), reverse=True):
    print(f"{s.name()}: {s.area():.2f}")
```

```python solution
import math
import sys
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def name(self) -> str: ...


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def name(self):
        return "circle"


class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s ** 2

    def name(self):
        return "square"


class Rect(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

    def name(self):
        return "rect"


def parse(line: str) -> Shape:
    kind, *nums = line.split()
    values = [float(x) for x in nums]
    return {"circle": Circle, "square": Square, "rect": Rect}[kind](*values)


shapes = [parse(line) for line in sys.stdin if line.strip()]
for s in sorted(shapes, key=lambda s: s.area(), reverse=True):
    print(f"{s.name()}: {s.area():.2f}")
```

```tests
in:
circle 1
square 2
rect 2 3
out:
rect: 6.00
square: 4.00
circle: 3.14
---
in:
square 1.5
out:
square: 2.25
---
in:
rect 10 0.5
circle 2
out:
circle: 12.57
rect: 5.00
```

<!-- explain -->
**Theory.** The abstract base class `Shape` is a contract: every subclass must provide `area()` and `name()`, otherwise creating it fails. The sorting loop only calls those two methods, so it works for any shape, including ones added later.

**Practice.** Each class stores what it needs and implements both methods. The `parse` function maps a word to a class with a dictionary, which is cleaner than a long `if` chain and fails loudly (`KeyError`) on unknown shapes.
<!-- /task -->

<!-- task -->
## A generic pair maximum

Write a generic function `largest[T](items: list[T], key) -> T` that returns the item with the largest `key(item)`, keeping the **first** one on ties, without using `max`. Read words on one line and print the longest word (first one on ties), then read numbers on the next line and print the one with the largest absolute value (first one on ties).

```python starter
from typing import Callable


def largest[T](items: list[T], key: Callable[[T], float]) -> T:
    # your code here
    return items[0]


words = input().split()
numbers = [int(x) for x in input().split()]
print(largest(words, len))
print(largest(numbers, abs))
```

```python solution
from typing import Callable


def largest[T](items: list[T], key: Callable[[T], float]) -> T:
    best = items[0]
    for item in items[1:]:
        if key(item) > key(best):
            best = item
    return best


words = input().split()
numbers = [int(x) for x in input().split()]
print(largest(words, len))
print(largest(numbers, abs))
```

```tests
in:
kiwi banana fig cherry
3 -7 5
out:
banana
-7
---
in:
a bb cc
-4 4
out:
bb
-4
---
in:
solo
0
out:
solo
0
```

<!-- explain -->
**Theory.** The type parameter `T` says "the result has the same type as the items", so a checker knows `largest(words, len)` is a `str`. Passing `key` as a function makes one algorithm work for any comparison.

**Practice.** Use a strict `>` so a later item with an equal key does not replace the first one; `>=` would return the last tie instead. Start from `items[0]` and loop over the rest.
<!-- /task -->
