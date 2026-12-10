---
title: Classes, structs and objects
level: intermediate
minutes: 35
summary: Defining classes with attributes and methods, __init__ and self, readable objects with __repr__, dataclasses, inheritance with super(), properties and special methods.
---

## A class is a blueprint

A **class** describes a kind of thing: the data it holds (*attributes*) and what it can do (*methods*). Each **object** (or *instance*) made from the class has its own copy of the data. You have used objects all along: every string is an instance of `str` with methods like `upper()`.

<!-- diagram: class-instances -->

```python run
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def describe(self):
        return f"{self.owner}: {self.balance:,}"

a = Account("Nina", 50_000)
b = Account("Omar")
a.deposit(25_000)
print(a.describe())
print(b.describe())
```
```output
Nina: 75,000
Omar: 0
```

`__init__` runs when you create an object and sets up its attributes. `self` is the object the method was called on: `a.deposit(25_000)` is the same as `Account.deposit(a, 25_000)`. Python passes `self` for you, but you must list it as the first parameter.

## Readable objects

Printing an object shows something like `<__main__.Account object at 0x…>` unless the class says how to show itself. `__repr__` gives the developer's view (used in lists and the REPL), `__str__` the user's view (used by `print`).

```python run
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"

p = Point(3, 4)
print(p)
print([p, Point(0, 0)])
```
```output
(3, 4)
[Point(3, 4), Point(0, 0)]
```

## Dataclasses

Many classes mostly hold data. The `@dataclass` decorator writes `__init__`, `__repr__` and `__eq__` for you from the annotated fields. It is the closest thing Python has to a *struct*.

```python run
from dataclasses import dataclass, field

@dataclass
class Task:
    title: str
    priority: int = 3
    tags: list[str] = field(default_factory=list)
    done: bool = False

t = Task("Write report", 1, ["work"])
print(t)
print(t == Task("Write report", 1, ["work"]))
t.done = True
print(t.done)
```
```output
Task(title='Write report', priority=1, tags=['work'], done=False)
True
True
```

`field(default_factory=list)` gives every task its own new list; a plain `= []` would be rejected for the reason you saw in [Functions](#/python/functions). Add `@dataclass(frozen=True)` for objects that must not change after creation.

## Inheritance

A class can **inherit** from another: it gets all of the parent's methods and can add or replace some. `super()` calls the parent's version of a method.

```python run
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def introduce(self):
        return f"{self.name} says {self.speak()}"

class Cat(Animal):
    def speak(self):
        return "meow"

class Dog(Animal):
    def __init__(self, name, trick):
        super().__init__(name)
        self.trick = trick

    def speak(self):
        return "woof"

for pet in [Cat("Mochi"), Dog("Bruno", "roll over"), Animal("Generic")]:
    print(pet.introduce())
print(isinstance(Cat("x"), Animal))
```
```output
Mochi says meow
Bruno says woof
Generic says ...
True
```

`introduce` is written once in `Animal`, yet each object answers with its own `speak`: that is **polymorphism**. Prefer shallow hierarchies; when one class merely *uses* another, store it as an attribute instead of inheriting (*composition*).

## Encapsulation and properties

Python has no `private` keyword. A leading underscore (`_balance`) is a convention meaning "internal, do not touch from outside". A **property** lets a method look like an attribute, so you can validate or compute a value without changing how it is used.

```python run
class Thermometer:
    def __init__(self, celsius):
        self.celsius = celsius        # goes through the setter below

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

t = Thermometer(30)
print(t.fahrenheit)
t.celsius = 100
print(t.fahrenheit)
t.celsius = -300
```
```output
86.0
212.0
Traceback (most recent call last):
  File "main.py", line 23, in <module>
    t.celsius = -300
    ^^^^^^^^^
  File "main.py", line 12, in celsius
    raise ValueError("below absolute zero")
ValueError: below absolute zero
```

## Special methods

Methods with double underscores (*dunder* methods) let your objects work with Python's operators and built-ins: `__len__` for `len()`, `__eq__` for `==`, `__lt__` for `<` and sorting, `__add__` for `+`, `__iter__` for `for` loops.

```python run
class Money:
    def __init__(self, cents):
        self.cents = cents

    def __add__(self, other):
        return Money(self.cents + other.cents)

    def __lt__(self, other):
        return self.cents < other.cents

    def __repr__(self):
        return f"Rp{self.cents / 100:,.2f}"

wallet = [Money(150_000), Money(2_500), Money(99_950)]
print(sorted(wallet))
print(wallet[0] + wallet[1])
```
```output
[Rp25.00, Rp999.50, Rp1,500.00]
Rp1,525.00
```

<!-- quiz -->
1. What is `self` in a method?
   - [ ] The class itself
   - [x] The object the method was called on
   - [ ] A keyword that must never be renamed
   > `obj.method(x)` becomes `Class.method(obj, x)`; the first parameter receives `obj`. The name `self` is a strong convention, not a keyword.
2. What does `@dataclass` generate for you?
   - [ ] A database table
   - [x] `__init__`, `__repr__` and `__eq__` from the annotated fields
   - [ ] Private attributes that cannot be read
   > Dataclasses remove the boilerplate of data-holding classes.
3. In `class Dog(Animal)`, what does `super().__init__(name)` do?
   - [x] Runs `Animal.__init__` so the parent's setup also happens
   - [ ] Creates a second Animal object
   - [ ] Makes `Dog` inherit from `Animal`
   > Inheritance comes from `class Dog(Animal)`. `super()` reaches the parent's version of a method you overrode.
4. Which method makes `sorted()` work on your own objects?
   - [ ] `__sort__`
   - [ ] `__str__`
   - [x] `__lt__`
   > Sorting compares items with `<`, which calls `__lt__`. Alternatively pass `key=` to `sorted`.
<!-- /quiz -->
