---
title: Interfaces and generics
level: intermediate
minutes: 30
summary: Duck typing, abstract base classes that force methods to exist, Protocols checked by type checkers, and generic functions and classes that work for any type.
---

## Duck typing

Many languages need an explicit *interface*: a list of methods a type promises to have. Python's default answer is **duck typing**: "if it walks like a duck and quacks like a duck, it is a duck". A function simply calls the methods it needs, and any object that has them works.

```python run
class Duck:
    def sound(self):
        return "quack"

class Robot:
    def sound(self):
        return "beep"

def make_noise(thing):
    print(thing.sound())

make_noise(Duck())
make_noise(Robot())
make_noise(42)
```
```output
quack
beep
Traceback (most recent call last):
  File "main.py", line 14, in <module>
    make_noise(42)
    ~~~~~~~~~~^^^^
  File "main.py", line 10, in make_noise
    print(thing.sound())
          ^^^^^^^^^^^
AttributeError: 'int' object has no attribute 'sound'
```

Duck typing is flexible, but a missing method is only discovered when the line runs. The two tools below catch it earlier.

## Abstract base classes

An **abstract base class** (ABC) declares methods that subclasses *must* implement. Python refuses to create an object of a class that still has abstract methods, so the mistake shows up when the object is made, not deep inside some later call.

```python run
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    def describe(self):
        return f"{type(self).__name__} with area {self.area():.2f}"

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return math.pi * self.r ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

print(Circle(1).describe())
Square(2)
```
```output
Circle with area 3.14
Traceback (most recent call last):
  File "main.py", line 22, in <module>
    Square(2)
    ~~~~~~^^^
TypeError: Can't instantiate abstract class Square without an implementation for abstract method 'area'
```

The standard library uses ABCs everywhere: `collections.abc.Iterable`, `Mapping` and `Sequence` describe what lists, dicts and your own containers can do.

## Protocols: interfaces without inheritance

A `typing.Protocol` describes the methods a type must have, but classes do **not** need to inherit from it: any class with matching methods fits. This is duck typing that a type checker such as *mypy* or your editor can verify before running. At run time Python ignores it.

```python run
from typing import Protocol

class Greeter(Protocol):
    def greet(self, name: str) -> str: ...

class English:
    def greet(self, name: str) -> str:
        return f"Hello, {name}"

class Indonesian:
    def greet(self, name: str) -> str:
        return f"Halo, {name}"

def welcome(g: Greeter, people: list[str]) -> None:
    for p in people:
        print(g.greet(p))

welcome(English(), ["Ana"])
welcome(Indonesian(), ["Budi", "Citra"])
```
```output
Hello, Ana
Halo, Budi
Halo, Citra
```

Use a Protocol when you want to describe a shape that existing classes (even ones you did not write) already have; use an ABC when you also want to share code and force subclasses to fill gaps.

## Generic functions

A **generic** function works for many types while keeping track of which one. Since Python 3.12 you write the type parameter in square brackets after the name. Here `T` says: whatever type the list holds, `first` returns that same type.

```python run
def first[T](items: list[T]) -> T | None:
    return items[0] if items else None

def largest[T: (int, float)](a: T, b: T) -> T:
    return a if a >= b else b

print(first([10, 20, 30]))
print(first(["x", "y"]))
print(first([]))
print(largest(3, 7), largest(2.5, 1.5))
```
```output
10
x
None
7 2.5
```

`T: (int, float)` *constrains* `T` to those types. The checker then knows that `first(["x"])` is a `str`, so it can warn if you later call a number method on it.

## Generic classes

Containers are the classic generic classes. `Stack[int]` and `Stack[str]` share one implementation, and the type checker keeps their contents apart.

```python run
class Stack[T]:
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)

s = Stack[str]()
s.push("a")
s.push("b")
print(s.pop(), len(s))
```
```output
b 1
```

Remember that Python does not enforce these types when the program runs: `s.push(42)` would work. Run *mypy* (or rely on your editor) to get the checks; on older Python versions the same ideas are written with `TypeVar` and `Generic[T]`.

<!-- quiz -->
1. What is duck typing?
   - [ ] Checking types before the program runs
   - [x] Accepting any object that has the methods you call, whatever its class
   - [ ] Converting objects to a common type
   > Python does not ask what class an object is, only whether the method exists when it is called.
2. When does Python complain about a missing abstract method?
   - [x] When you try to create an instance of the incomplete class
   - [ ] When the module is imported
   - [ ] Only when the missing method is called
   > `abc` checks at instantiation, which is earlier and clearer than an `AttributeError` later.
3. How does a class satisfy a `Protocol`?
   - [ ] It must inherit from the Protocol
   - [x] It just needs methods with matching names and signatures
   - [ ] It must be registered with `Protocol.register`
   > Protocols are *structural*: the shape matters, not the family tree.
4. What does Python do at run time with `def f[T](x: T) -> T`?
   - [ ] It rejects arguments of the wrong type
   - [x] It runs the function normally; the type parameter is for type checkers and readers
   - [ ] It creates one compiled copy of `f` per type
   > Type hints, generics included, are not enforced when the code runs.
<!-- /quiz -->
