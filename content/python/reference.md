# Python reference

One short, complete snippet per concept. The Reference page shows these side by side with other languages.

## hello
```python
print("hello what can we build now?")
```

## comment
```python
# a comment runs to the end of the line
total = 3  # it can follow code

def area(w, h):
    """A docstring documents a function."""
    return w * h
```

## variable
```python
count = 3
count = count + 1
name = "Sari"
print(count, name)
```

## constant
```python
MAX_USERS = 100        # a convention: Python does not stop reassignment
from typing import Final
TAX_RATE: Final = 0.11 # type checkers flag any reassignment
```

## types
```python
age = 25               # int (any size)
price = 4.5            # float
name = "Sari"          # str
ok = True              # bool
nothing = None         # NoneType
print(type(age).__name__, type(price).__name__)
```

## convert
```python
n = int("42")
x = float("3.5")
s = str(99)
print(n + 1, x * 2, s + "!", int(7.9), round(7.9))
```

## arithmetic
```python
print(7 + 2, 7 - 2, 7 * 2)
print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)
```

## logic
```python
a, b = 5, 9
print(a < b, a == b, a != b)
print(a > 0 and b > 0, a > 6 or b > 6, not a)
print(1 < a < 10)
```

## format
```python
name, price = "tea", 4500.5
print(f"{name:<8}|{price:>10,.2f}|")
print(f"{0.257:.1%}", f"{42:05d}", f"{name!r}")
```

## string-ops
```python
s = "  Hello, World  "
t = s.strip()
print(t.lower(), t.upper(), len(t))
print(t.split(", "), "-".join(["a", "b"]))
print(t.replace("World", "Python"), "World" in t, t[0:5])
```

## read-line
```python
name = input("Name: ")
age = int(input("Age: "))
print(f"Hi {name}, next year you will be {age + 1}")
```

## if
```python
score = 72
if score >= 80:
    grade = "A"
elif score >= 70:
    grade = "B"
else:
    grade = "C"
print(grade)
```

## match
```python
command = "stop"
match command:
    case "start" | "go":
        print("starting")
    case "stop":
        print("stopping")
    case _:
        print("unknown")
```

## for-range
```python
for i in range(1, 6):
    print(i, end=" ")
print()
for i in range(10, 0, -3):
    print(i, end=" ")
print()
```

## for-each
```python
fruits = ["mango", "salak", "durian"]
for fruit in fruits:
    print(fruit)
for i, fruit in enumerate(fruits, start=1):
    print(i, fruit)
```

## while
```python
n = 1
while n < 100:
    n *= 2
print(n)
```

## function
```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Sari"))
print(greet("Budi", greeting="Hi"))
```

## lambda
```python
square = lambda x: x * x
words = ["kiwi", "fig", "banana"]
print(square(7), sorted(words, key=len))
```

## list
```python
items = [3, 1, 2]
items.append(5)
items.insert(0, 9)
items.remove(1)
print(items, items[0], items[-1], len(items))
```

## list-ops
```python
nums = [5, 2, 8, 1]
print(sorted(nums), sorted(nums, reverse=True))
print(len(nums), sum(nums), max(nums))
print(nums[1:3], nums[::-1], 8 in nums)
```

## map
```python
stock = {"rice": 25, "salt": 4}
stock["coffee"] = 7
stock["salt"] -= 1
print(stock.get("tea", 0), "rice" in stock)
for item, qty in stock.items():
    print(item, qty)
```

## set
```python
a = {"red", "green", "blue"}
b = {"blue", "yellow"}
a.add("black")
print(a & b, a | b, a - b, "red" in a)
```

## class
```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

a = Account("Nina", 50_000)
a.deposit(25_000)
print(a.owner, a.balance)
```

## interface
```python
from typing import Protocol

class Shape(Protocol):
    def area(self) -> float: ...

class Square:
    def __init__(self, side): self.side = side
    def area(self): return self.side ** 2

def total_area(shapes: list[Shape]) -> float:
    return sum(s.area() for s in shapes)

print(total_area([Square(2), Square(3)]))
```

## generic
```python
def first[T](items: list[T]) -> T | None:
    return items[0] if items else None

print(first([3, 4]), first(["a"]), first([]))
```

## error
```python
try:
    n = int("abc")
except ValueError as e:
    print("not a number:", e)
else:
    print("got", n)
finally:
    print("done")
```

## raise
```python
class OutOfStock(Exception):
    pass

def take(stock, n):
    if n > stock:
        raise OutOfStock(f"only {stock} left")
    return stock - n

try:
    take(2, 5)
except OutOfStock as e:
    print("error:", e)
```

## import
```python
import math
from datetime import date
from collections import Counter

print(math.sqrt(16), date(2026, 8, 17).year)
print(Counter("banana").most_common(1))
```

## file
```python
from pathlib import Path

with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("first line\nsecond line\n")

with open("notes.txt", encoding="utf-8") as f:
    for line in f:
        print(line.rstrip())
print(Path("notes.txt").read_text(encoding="utf-8").count("\n"))
```

## json
```python
import json

data = {"name": "Sari", "tags": ["a", "b"], "active": True}
text = json.dumps(data)
print(text)
print(json.loads(text)["tags"])
```

## map-filter
```python
nums = [1, 2, 3, 4, 5, 6]
print([n * n for n in nums if n % 2 == 0])
print(list(map(str, nums)), list(filter(lambda n: n > 3, nums)))
print(sum(n * n for n in nums))
```

## reference
```python
import copy

a = [[1, 2], [3]]
b = a                    # shares the same list
c = a.copy()             # new outer list, shared inner lists
d = copy.deepcopy(a)     # fully independent
a[0].append(9)
print(b, c, d)
```

## concurrent
```python
import asyncio

async def fetch(name, delay):
    await asyncio.sleep(delay)
    return f"{name} done"

async def main():
    print(await asyncio.gather(fetch("a", 0.2), fetch("b", 0.1)))

asyncio.run(main())
```

## assert
```python
def add(a, b):
    return a + b

assert add(2, 3) == 5
assert add(-1, 1) == 0, "should cancel out"
print("all checks pass")
```
