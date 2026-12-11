---
title: Exam: Classes, structs and objects
---

<!-- quiz -->
1. What is `self` in a method?
   - [ ] The class itself
   - [x] The object the method was called on
   - [ ] A reserved keyword like `this`
   > `a.deposit(5)` is `Account.deposit(a, 5)`: Python passes the object as the first parameter, named `self` by convention.
2. When does `__init__` run?
   - [ ] When the class is defined
   - [x] When an object is created
   - [ ] When the program ends
   > `Account("Nina")` creates the object and then calls `__init__` on it to set up its attributes.
3. What does `super().__init__(name)` do in a subclass?
   - [ ] Creates a second object
   - [x] Runs the parent class setup on this object
   - [ ] Copies all methods
   > `super()` reaches the parent class, so the parent can set its own attributes before the subclass adds more.
4. Which method controls what `print(obj)` shows?
   - [x] `__str__` (or `__repr__` if there is none)
   - [ ] `__print__`
   - [ ] `__init__`
   > `print` uses `str(obj)`, which calls `__str__` and falls back to `__repr__`.
<!-- /quiz -->

<!-- task -->
## Bank account

Complete the class `Account`. `deposit(amount)` adds money; `withdraw(amount)` removes it but must raise `ValueError` when the balance is too small. The program reads commands until the input ends: `deposit 100`, `withdraw 30` or `balance`. Print the balance for `balance`, and `refused` when a withdrawal fails.

```python starter
import sys


class Account:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        # your code here
        pass

    def withdraw(self, amount):
        pass


acc = Account()
for line in sys.stdin:
    cmd, *rest = line.split()
    if cmd == "deposit":
        acc.deposit(int(rest[0]))
    elif cmd == "withdraw":
        try:
            acc.withdraw(int(rest[0]))
        except ValueError:
            print("refused")
    elif cmd == "balance":
        print(acc.balance)
```

```python solution
import sys


class Account:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount


acc = Account()
for line in sys.stdin:
    cmd, *rest = line.split()
    if cmd == "deposit":
        acc.deposit(int(rest[0]))
    elif cmd == "withdraw":
        try:
            acc.withdraw(int(rest[0]))
        except ValueError:
            print("refused")
    elif cmd == "balance":
        print(acc.balance)
```

```tests
in:
deposit 100
withdraw 30
balance
out:
70
---
in:
withdraw 5
balance
out:
refused
0
---
in:
deposit 50
withdraw 50
balance
withdraw 1
out:
0
refused
---
in:
balance
deposit 7
deposit 8
balance
out:
0
15
```

<!-- explain -->
**Theory.** An object bundles data (`self.balance`) with the methods that change it, so the rule "never below zero" lives in one place. Raising an exception lets the method refuse without deciding how the program reports it.

**Practice.** Change the attribute through `self` (`self.balance += amount`); a plain `balance += amount` creates a local variable and fails. Check before you subtract, so a refused withdrawal leaves the balance untouched.
<!-- /task -->

<!-- task -->
## Rectangles

Write a class `Rectangle` with `width` and `height`, methods `area()` and `perimeter()`, and `__str__` returning `Rectangle(WxH)`. Read rectangles (`width height` per line) until the input ends and print each one as `Rectangle(WxH) area=A perimeter=P`, sorted by area from largest to smallest (keep input order for equal areas).

```python starter
import sys


class Rectangle:
    # your code here
    pass


shapes = [Rectangle(*map(int, line.split())) for line in sys.stdin if line.strip()]
for r in sorted(shapes, key=lambda r: r.area(), reverse=True):
    print(f"{r} area={r.area()} perimeter={r.perimeter()}")
```

```python solution
import sys


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Rectangle({self.width}x{self.height})"


shapes = [Rectangle(*map(int, line.split())) for line in sys.stdin if line.strip()]
for r in sorted(shapes, key=lambda r: r.area(), reverse=True):
    print(f"{r} area={r.area()} perimeter={r.perimeter()}")
```

```tests
in:
2 3
5 5
out:
Rectangle(5x5) area=25 perimeter=20
Rectangle(2x3) area=6 perimeter=10
---
in:
1 1
out:
Rectangle(1x1) area=1 perimeter=4
---
in:
2 6
3 4
10 1
out:
Rectangle(2x6) area=12 perimeter=16
Rectangle(3x4) area=12 perimeter=14
Rectangle(10x1) area=10 perimeter=22
```

<!-- explain -->
**Theory.** `__init__` stores the data, methods compute from it, and `__str__` decides how the object prints inside an f-string. `sorted` with `reverse=True` is stable: equal keys keep their original order.

**Practice.** Compute `area()` from the attributes instead of storing it, so it can never be out of date. Let the class describe itself (`__str__`) rather than formatting its fields from outside.
<!-- /task -->
