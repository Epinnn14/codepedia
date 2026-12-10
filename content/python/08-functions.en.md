---
title: Functions
level: beginner
minutes: 30
summary: Defining functions with def, parameters and return values, default and keyword arguments, *args and **kwargs, local scope, docstrings and recursion on the call stack.
---

## Why functions

A function gives a name to a piece of work, so you can use it many times, test it on its own and read the program at a higher level. You already used built-in functions: `print`, `len`, `int`. Now you write your own with `def`.

```python run
def greet(name):
    print(f"Hello, {name}!")

greet("Ayu")
greet("Bayu")
```
```output
Hello, Ayu!
Hello, Bayu!
```

`name` is a *parameter*: a local name that receives the *argument* given in each call. The body only runs when the function is called, not when it is defined.

## Returning a value

`return` sends a value back to the caller and ends the function. A function that never reaches `return` gives back `None`. Returning a value, rather than printing it, lets the caller decide what to do with it.

```python run
def area(width, height):
    return width * height

def shout(text):
    print(text.upper())

room = area(3, 4) + area(2, 2)
print(room)
result = shout("hi")
print(result)
```
```output
16
HI
None
```

A function can return several values as a tuple, which the caller unpacks:

```python run
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([7, 2, 9, 4])
print(low, high)
```
```output
2 9
```

## Default and keyword arguments

A parameter with a default value may be left out. Arguments can also be passed by name, in any order, which makes calls with several options readable.

```python run
def price(amount, tax=0.11, discount=0):
    return round(amount * (1 + tax) - discount)

print(price(100_000))
print(price(100_000, discount=5_000))
print(price(amount=50_000, tax=0))
```
```output
111000
106000
50000
```

A default value is created **once**, when the function is defined. Never use a mutable value such as `[]` as a default: it would be shared between calls. Use `None` and create the list inside.

```python run
def add_bad(item, basket=[]):
    basket.append(item)
    return basket

def add_good(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket

print(add_bad("a"), add_bad("b"))
print(add_good("a"), add_good("b"))
```
```output
['a', 'b'] ['a', 'b']
['a'] ['b']
```

## Any number of arguments

`*args` collects extra positional arguments into a tuple, and `**kwargs` collects extra keyword arguments into a dictionary. The names are a convention; the stars do the work.

```python run
def total(*numbers):
    return sum(numbers)

def tag(name, **attrs):
    parts = " ".join(f'{k}="{v}"' for k, v in attrs.items())
    return f"<{name} {parts}>"

print(total(1, 2, 3), total())
print(tag("img", src="cat.png", alt="A cat"))
nums = [4, 5, 6]
print(total(*nums))     # * spreads a list into arguments
```
```output
6 0
<img src="cat.png" alt="A cat">
15
```

## Scope: where names live

Names created inside a function are **local**: they exist only while that call runs, and they do not clash with names outside. A function can *read* names from the module around it, but assigning to a name inside a function makes it local unless you declare it `global`, which is rarely a good idea; return values instead.

```python run
rate = 2          # a global name

def double(x):
    result = x * rate   # reads the global rate
    return result

print(double(21))
print(result)
```
```output
42
Traceback (most recent call last):
  File "main.py", line 8, in <module>
    print(result)
          ^^^^^^
NameError: name 'result' is not defined
```

## Docstrings and type hints

A string right after `def` is the function's *docstring*: `help()` and editors show it. Type hints document what goes in and comes out.

```python run
def bmi(weight_kg: float, height_m: float) -> float:
    """Body mass index: weight divided by height squared."""
    return weight_kg / height_m ** 2

print(f"{bmi(60, 1.65):.1f}")
print(bmi.__doc__)
```
```output
22.0
Body mass index: weight divided by height squared.
```

## Recursion and the call stack

<!-- diagram: call-stack -->

Every call gets its own *frame* on the **call stack**, holding its parameters and local names. When the function returns, its frame is removed and execution continues in the caller. A function that calls itself is *recursive*; it needs a *base case* that stops the calls.

```python run
def factorial(n):
    if n <= 1:            # base case
        return 1
    return n * factorial(n - 1)

print(factorial(5))
print(len(str(factorial(100))), "digits in 100!")
```
```output
120
158 digits in 100!
```

`factorial(5)` waits for `factorial(4)`, which waits for `factorial(3)`, down to the base case; then the results multiply their way back up. Python limits the depth (about 1000 frames by default), so for long sequences a loop is usually better.

<!-- quiz -->
1. What does a function return if it has no `return` statement?
   - [ ] `0`
   - [x] `None`
   - [ ] An error is raised
   > Reaching the end of the body returns `None` automatically.
2. What is wrong with `def add(item, items=[])`?
   - [ ] Defaults are not allowed for the last parameter
   - [x] The same list is shared by every call that uses the default
   - [ ] Lists cannot be parameters
   > Default values are created once, at definition time. Use `None` and create a new list inside the function.
3. Inside `def f(*args):`, what is `args` for the call `f(1, 2)`?
   - [ ] A list `[1, 2]`
   - [x] A tuple `(1, 2)`
   - [ ] Two separate variables
   > `*args` packs the extra positional arguments into a tuple.
4. What makes a recursive function stop?
   - [ ] Python stops it after ten calls
   - [x] A base case that returns without calling itself again
   - [ ] The `break` statement
   > Without a base case, frames pile up until Python raises `RecursionError`.
<!-- /quiz -->
