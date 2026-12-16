---
title: Debugging and your editor
minutes: 30
summary: A calm method for finding bugs, reading a traceback from the bottom up, print debugging and logging, stepping through code with a debugger, and the editor skills that save the most time.
---

## A method, not luck

Debugging is a search, and it goes faster with a method:

1. **Reproduce** the bug reliably: the exact input and steps.
2. **Read** the error message completely.
3. **Make a guess** about the cause, then **test** it: print a value, add a check, run a smaller input.
4. **Narrow down** until one line is left: comment out half, or find the last version that worked (`git bisect` does this for you).
5. **Fix**, then add a test so the bug cannot come back.

Explaining the problem aloud, even to a rubber duck, often makes the answer obvious: it forces you to say what you assumed.

## Reading a traceback

Python's error report is read **from the bottom up**: the last line is the error, the line above it is where it happened, and the lines above that show how the program got there.

```python run
def average(values):
    return sum(values) / len(values)

def report(groups):
    for name, values in groups.items():
        print(name, average(values))

report({"morning": [3, 5, 4], "evening": []})
```
```output
morning 4.0
Traceback (most recent call last):
  File "main.py", line 8, in <module>
    report({"morning": [3, 5, 4], "evening": []})
    ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "main.py", line 6, in report
    print(name, average(values))
                ~~~~~~~^^^^^^^^
  File "main.py", line 2, in average
    return sum(values) / len(values)
           ~~~~~~~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

`ZeroDivisionError` in `average`, called from `report`, for the group whose list was empty. The fix belongs where the empty list should have been handled.

## Print debugging and logging

Printing values is the simplest tool and perfectly fine. For programs that run for a long time, use **logging** instead: each message has a level and a time, and you can turn the detail up or down without deleting lines.

```python run
import logging, sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("shop")

def checkout(cart):
    log.info("checkout with %d items", len(cart))
    if not cart:
        log.warning("empty cart")
        return 0
    total = sum(price * qty for price, qty in cart)
    log.debug("total is %d", total)       # hidden: the level is INFO
    return total

print(checkout([(12000, 2), (5000, 1)]))
print(checkout([]))
```
```output
INFO checkout with 2 items
29000
INFO checkout with 0 items
WARNING empty cart
0
```

## A debugger

A **debugger** pauses the program at a **breakpoint** and lets you look at every variable, then run one line at a time. In VS Code, click left of a line number to set a breakpoint and press F5. In plain Python, put `breakpoint()` on a line and run the program in a terminal; `p name` prints a value, `n` runs the next line, `c` continues. The **Step through** button on the Python examples of codepedia shows the same idea.

## Editor skills that pay off

A few habits in any modern editor (VS Code, PyCharm, and others) save more time than typing faster:

- **Command palette** (Ctrl+Shift+P): every command by name.
- **Go to file** (Ctrl+P) and **go to definition** (F12): move through a project without the mouse.
- **Find in all files** (Ctrl+Shift+F) and **rename symbol** (F2): change a name everywhere, safely.
- **Multiple cursors** (Alt+click, Ctrl+D): edit several places at once.
- **Format on save** and a **linter**: let the tools keep the style and point at mistakes while you type.

On macOS, Cmd replaces Ctrl in these shortcuts.

<!-- quiz -->
1. Where do you start reading a Python traceback?
   - [ ] At the first line
   - [x] At the last line: the error, and just above it where it happened
   - [ ] In the middle
   > The lines above show how the program got there, oldest call first.
2. What is the first step when a bug is reported?
   - [x] Reproduce it reliably
   - [ ] Rewrite the function
   - [ ] Add try/except around everything
   > A bug you cannot trigger on purpose is a bug you cannot check you fixed.
3. Why use logging rather than print in a long-running program?
   - [ ] print is slower
   - [x] Messages get levels and times, and the detail can be changed without editing the code
   - [ ] logging cannot crash
   > Setting the level to DEBUG or WARNING shows more or less without deleting lines.
4. What does a breakpoint do?
   - [x] Pauses the program on that line so you can inspect the variables
   - [ ] Stops the program for good
   - [ ] Marks a line as wrong
   > From there you can step through one line at a time.
<!-- /quiz -->
