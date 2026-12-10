---
title: Modules and packages
level: intermediate
minutes: 25
summary: Splitting code into modules, the forms of import, the standard library, the __name__ == "__main__" guard, packages, and installing third-party code with pip.
---

## One file is one module

Every `.py` file is a **module**: a namespace of names (functions, classes, constants) that other files can `import`. Modules keep a growing program readable, let you reuse code, and stop names from clashing, because `shapes.area` and `rooms.area` live in different namespaces.

## Forms of import

```python run
import math                       # the module; use math.sqrt
from statistics import mean, median   # chosen names, used without a prefix
import datetime as dt             # a shorter alias
from collections import Counter

print(math.sqrt(81), math.pi)
print(mean([3, 5, 10]), median([3, 5, 10]))
print(dt.date(2026, 8, 17).strftime("%A"))
print(Counter("mississippi").most_common(2))
```
```output
9.0 3.141592653589793
6 5
Monday
[('i', 4), ('s', 4)]
```

Prefer `import module` or `from module import name`. Avoid `from module import *`: it dumps every public name into your file, so a reader cannot tell where a name came from, and a later import can silently replace an earlier one.

## Writing your own module

A project normally has several files side by side:

```python
# shapes.py
PI = 3.14159

def circle_area(r):
    return PI * r * r

def square_area(side):
    return side * side
```

```python
# main.py
import shapes
from shapes import square_area

print(shapes.circle_area(2))
print(square_area(3))
```

This page runs a single file, so the example below writes `shapes.py` first and then imports it. On your own computer you would simply create the file in your editor.

```python run
from pathlib import Path

Path("shapes.py").write_text('''
PI = 3.14159

def circle_area(r):
    return PI * r * r

def square_area(side):
    return side * side

print("shapes.py is being imported")
''')

import shapes
from shapes import square_area
import shapes   # already loaded: the file does not run again

print(round(shapes.circle_area(2), 2))
print(square_area(3))
print(shapes.__name__, "lives in", Path(shapes.__file__).name)
```
```output
shapes.py is being imported
12.57
9
shapes lives in shapes.py
```

Importing **runs the module's top-level code once**, then caches the module in `sys.modules`. Later imports reuse the cached object, which is why the message prints only once.

## The `__main__` guard

Inside a module, `__name__` is the module's name. In the file you run directly, it is `"__main__"`. The guard below lets a file work both as a script and as a module whose functions others import, without running the demo on import.

```python run
def fahrenheit(c):
    return c * 9 / 5 + 32

def main():
    for c in (0, 37, 100):
        print(f"{c}°C = {fahrenheit(c)}°F")

print("__name__ is", repr(__name__))
if __name__ == "__main__":
    main()
```
```output
__name__ is '__main__'
0°C = 32.0°F
37°C = 98.6°F
100°C = 212.0°F
```

## Packages

A **package** is a folder of modules. A file named `__init__.py` marks it and runs when the package is imported; you can leave it empty.

```text
shop/
    __init__.py
    cart.py
    payment/
        __init__.py
        card.py
main.py
```

```python
from shop.cart import Cart              # absolute import, from the project root
from shop.payment import card

# inside shop/cart.py, a relative import of a sibling module:
from .payment.card import charge
```

## Where Python looks

`import x` searches the folder of the script you ran, then the standard library, then installed packages (the list is `sys.path`). Two classic mistakes follow from this: naming your own file `random.py` or `math.py` hides the real module, and a module cannot be imported from a folder that is not on the path.

## The standard library and pip

Python ships with a large **standard library**: `math`, `random`, `datetime`, `json`, `csv`, `pathlib`, `collections`, `itertools`, `re`, `unittest` and many more. Look there before writing something yourself.

Third-party packages come from the Python Package Index (PyPI) and are installed with `pip`, ideally inside a **virtual environment** so each project has its own versions:

```text
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install requests
python -m pip freeze > requirements.txt
```

The browser version of Python on this site includes the standard library. Pure-Python packages can be loaded with `micropip`, but that is outside what these lessons need.

<!-- quiz -->
1. What happens the second time a program runs `import shapes`?
   - [ ] The file runs again from the top
   - [x] Python reuses the module it already loaded
   - [ ] Python raises an ImportError
   > Modules are cached in `sys.modules`; their top-level code runs only on the first import.
2. In the file you run directly, what is `__name__`?
   - [ ] The file name without `.py`
   - [x] `"__main__"`
   - [ ] `None`
   > That is why `if __name__ == "__main__":` runs only when the file is the program, not when it is imported.
3. Why is naming your own file `random.py` a problem?
   - [ ] File names cannot contain the word random
   - [ ] pip will delete it
   - [x] Your file is found first and hides the standard `random` module
   > The script's own folder comes first on `sys.path`.
4. What is `__init__.py` for?
   - [x] It marks a folder as a package and runs when the package is imported
   - [ ] It is the only file allowed to contain classes
   - [ ] It lists the packages pip should install
   > It can be empty, or set up names the package exports.
<!-- /quiz -->
