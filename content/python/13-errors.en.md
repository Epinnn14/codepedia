---
title: Errors and exceptions
level: intermediate
minutes: 30
summary: Catching exceptions with try and except, else and finally, raising your own errors, custom exception classes, chaining, and when to check first versus ask forgiveness.
---

## Exceptions travel up the call stack

When something goes wrong at run time, Python **raises an exception**: an object describing the problem. The current function stops, and the exception travels up through its callers until some code **catches** it. If nobody does, the program ends and prints the traceback you have seen many times.

<!-- diagram: exception-flow -->

## try and except

Put the risky code in a `try` block and the recovery in an `except` block for the exception type you expect.

```python run stdin="abc\n0\n8\n"
while True:
    text = input("Divide 100 by: ")
    try:
        n = int(text)
        print("Result:", 100 / n)
        break
    except ValueError:
        print("  That is not a whole number.")
    except ZeroDivisionError:
        print("  Cannot divide by zero.")
```
```output
Divide 100 by: abc
  That is not a whole number.
Divide 100 by: 0
  Cannot divide by zero.
Divide 100 by: 8
Result: 12.5
```

Catch the **specific** exception you can handle. A bare `except:` or `except Exception:` also swallows bugs you did not expect, such as a misspelled variable name, and makes them very hard to find.

## The exception object

`except SomeError as e` gives you the exception object, whose message you can show or log. One `except` can name several types in a tuple.

```python run
data = {"name": "Rudi"}
for key in ["name", "age"]:
    try:
        print(key, "=", data[key])
    except (KeyError, IndexError) as e:
        print(f"missing {e!r} ({type(e).__name__})")
```
```output
name = Rudi
missing KeyError('age') (KeyError)
```

## else and finally

`else` runs only if the `try` block raised nothing, which keeps the `try` block small. `finally` runs **always**, error or not, and is the place for cleanup such as closing a connection.

```python run
def load(source):
    print(f"opening {source}")
    try:
        if source == "broken":
            raise OSError("disk not ready")
        content = f"<data from {source}>"
    except OSError as e:
        print("  failed:", e)
    else:
        print("  loaded", content)
    finally:
        print("  closing", source)

load("notes")
load("broken")
```
```output
opening notes
  loaded <data from notes>
  closing notes
opening broken
  failed: disk not ready
  closing broken
```

In practice you rarely write `finally` for files, because the `with` statement closes them for you (see [Files and data formats](#/python/files)).

## Raising exceptions

`raise` signals an error from your own code. Raise as soon as you detect bad input, with a message that says what was wrong; that is far easier to debug than a strange result much later.

```python run
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError(f"amount must be positive, got {amount}")
    if amount > balance:
        raise ValueError(f"insufficient funds: {balance} < {amount}")
    return balance - amount

print(withdraw(100, 30))
try:
    withdraw(100, 500)
except ValueError as e:
    print("refused:", e)
withdraw(100, -5)
```
```output
70
refused: insufficient funds: 100 < 500
Traceback (most recent call last):
  File "main.py", line 13, in <module>
    withdraw(100, -5)
    ~~~~~~~~^^^^^^^^^
  File "main.py", line 3, in withdraw
    raise ValueError(f"amount must be positive, got {amount}")
ValueError: amount must be positive, got -5
```

Read a traceback from the bottom up: the last line is the error, the frames above show the path that led there, innermost last.

## Your own exception types

For errors that belong to your program, define a class that inherits from `Exception`. Callers can then catch exactly your errors, and a small hierarchy lets them catch a whole family at once.

```python run
class ShopError(Exception):
    """Base class for errors in the shop."""

class OutOfStock(ShopError):
    def __init__(self, item):
        super().__init__(f"{item} is out of stock")
        self.item = item

class UnknownItem(ShopError):
    pass

stock = {"tea": 0, "coffee": 3}

def buy(item):
    if item not in stock:
        raise UnknownItem(item)
    if stock[item] == 0:
        raise OutOfStock(item)
    stock[item] -= 1
    return f"bought {item}"

for item in ["coffee", "tea", "juice"]:
    try:
        print(buy(item))
    except OutOfStock as e:
        print("sorry,", e, "- try", [k for k, v in stock.items() if v])
    except ShopError as e:
        print("error:", type(e).__name__, e)
```
```output
bought coffee
sorry, tea is out of stock - try ['coffee']
error: UnknownItem juice
```

## Chaining: raise … from …

When you catch a low-level error and raise a clearer one, use `raise NewError(...) from e`. The traceback then shows both, so no information is lost.

```python run
def parse_age(text):
    try:
        return int(text)
    except ValueError as e:
        raise ValueError(f"age must be a number, got {text!r}") from e

parse_age("twelve")
```
```output
Traceback (most recent call last):
  File "main.py", line 3, in parse_age
    return int(text)
ValueError: invalid literal for int() with base 10: 'twelve'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "main.py", line 7, in <module>
    parse_age("twelve")
    ~~~~~~~~~^^^^^^^^^^
  File "main.py", line 5, in parse_age
    raise ValueError(f"age must be a number, got {text!r}") from e
ValueError: age must be a number, got 'twelve'
```

## Ask forgiveness or look before you leap

Python code often uses **EAFP** ("easier to ask forgiveness than permission"): try the operation and handle the exception. The alternative, **LBYL** ("look before you leap"), checks first with `if`. EAFP avoids checking twice and is safe when the situation can change between the check and the action (another program deleting a file, for example). Use `if` when the case is common and cheap to test, such as `if key in d`.

<!-- quiz -->
1. What happens to an exception that no `except` catches?
   - [ ] It is ignored and the program continues
   - [x] The program stops and prints a traceback
   - [ ] Python retries the line once
   > Uncaught exceptions propagate to the top and end the program with a traceback.
2. When does a `finally` block run?
   - [ ] Only when an exception happened
   - [ ] Only when no exception happened
   - [x] Always, whether or not an exception happened
   > `finally` is for cleanup that must happen in every case.
3. Why is `except Exception:` around a large block a bad habit?
   - [x] It also hides unexpected bugs such as typos, making them hard to find
   - [ ] It is slower than catching nothing
   - [ ] It cannot catch `ValueError`
   > Catch the specific exceptions you know how to handle and let the rest surface.
4. What does `raise B(...) from a` add?
   - [ ] It converts `a` into `B` silently
   - [x] It records `a` as the cause, so the traceback shows both errors
   - [ ] It retries the operation that raised `a`
   > Chaining keeps the original error visible while giving the caller a clearer one.
<!-- /quiz -->
