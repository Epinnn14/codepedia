---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What Python is, how your code turns into a running program, and the print function you will use in every lesson.
---

## What Python is

Python is a general-purpose programming language created by Guido van Rossum and first released in 1991. Its design goal is code that reads almost like English: there are few symbols, blocks are marked by indentation instead of braces, and the standard library comes with tools for files, dates, maths, JSON, networking and much more.

You find Python in web back ends (Django, FastAPI), data analysis and machine learning (pandas, NumPy, PyTorch), scripting and automation, science, and in many first programming courses. Everything in this volume uses Python 3; Python 2 reached its end of life in 2020.

## How your code runs

<!-- diagram: how-code-runs -->

Languages turn source code into a running program in different ways. C, Rust and Go **compile** the whole program to machine code before it runs. Python feels **interpreted**: you hand it a file and it starts running straight away. Under the hood, CPython (the standard Python) first compiles your file to *bytecode*, a compact list of instructions, and then a virtual machine executes that bytecode one instruction at a time. You never see the compile step, which is why the quick edit, run, edit cycle feels so direct.

On this site your Python runs in CPython 3.14 compiled to WebAssembly (Pyodide), inside your browser. Nothing is sent to a server.

## Your first program

A program is a list of instructions run from top to bottom. The `print` function writes a line of text to the screen. Press **Run**, then change the text and run it again.

```python run title="hello.py"
print("Hello, world!")
print("Python runs these lines from top to bottom.")
```
```output
Hello, world!
Python runs these lines from top to bottom.
```

Text in quotes is a *string*. Single and double quotes mean the same thing in Python: `'hi'` and `"hi"` are equal.

## print takes several values

`print` accepts any number of values, separated by commas. It puts a space between them and a newline at the end. The keyword arguments `sep` and `end` change those two.

```python run
print("Answer:", 42)
print(2026, 12, 10, sep="-")
print("no newline here", end=" ")
print("so this continues the same line")
```
```output
Answer: 42
2026-12-10
no newline here so this continues the same line
```

Numbers do not need quotes. `print(2 + 3)` prints `5`, because Python works out the expression before printing it.

## Comments

Everything after a `#` on a line is a *comment*: Python ignores it. Comments explain **why** the code does something; the code itself already says *what* it does.

```python run
# This whole line is a comment.
print("Comments are not printed")  # and this one sits at the end of a line
```
```output
Comments are not printed
```

## When something goes wrong

Mistakes are part of programming, and Python's error messages tell you what went wrong and where. Here `Print` is written with a capital P. Python is case-sensitive, so it does not know that name. Run it and read the last line of the message first: it names the kind of error.

```python run
print("This line runs")
Print("This one does not")
```
```output
This line runs
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    Print("This one does not")
    ^^^^^
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

The *traceback* shows the file, the line number and the line itself, with markers under the part that failed. Notice that the first line ran: Python stops at the first error it meets while running.

## Running Python on your own computer

Install Python 3 from [python.org](https://www.python.org/downloads/) (on macOS and Linux it is often already there). Save your code in a file such as `hello.py` and run it from a terminal:

```bash
python3 hello.py
```

On Windows the command is usually `py hello.py`. Typing `python3` alone opens the interactive *REPL*, where every line runs as soon as you press Enter, handy for quick experiments.

<!-- quiz -->
1. What does `print("a", "b", sep="")` print?
   - [ ] `a b`
   - [x] `ab`
   - [ ] `a,b`
   > `sep` is the text placed between the values. An empty string means nothing goes between them.
2. How does CPython run a `.py` file?
   - [ ] It compiles it to machine code for your processor first
   - [x] It compiles it to bytecode, then a virtual machine runs the bytecode
   - [ ] It sends it to a server that runs it
   > The bytecode step is hidden and fast, so it feels like interpretation. Compiling to native machine code is what C, Rust and Go do.
3. A program fails with `NameError: name 'pritn' is not defined`. What is the most likely cause?
   - [ ] The quotes are wrong
   - [x] A name is misspelled, so Python does not know it
   - [ ] Python is not installed
   > A `NameError` means Python met a name that was never defined. Misspellings and wrong capitalisation are the usual reasons.
4. What does Python do with `# print("hi")`?
   - [ ] Prints `hi`
   - [ ] Raises an error
   - [x] Nothing, the line is a comment
   > Everything after `#` is ignored, so a commented-out line never runs. Commenting out code is a common way to switch it off for a moment.
<!-- /quiz -->
