---
title: Input and output
level: beginner
minutes: 20
summary: Reading what the user types with input(), turning it into numbers, reading many lines from standard input, and writing results and errors to the right place.
---

## Standard input and output

A program talks to the outside world through three *streams*: **standard input** (what the user types, or a file piped in), **standard output** (normal results) and **standard error** (warnings and errors). `print` writes to standard output; `input` reads one line from standard input.

On this site the **Input** box under an example is standard input: each line in it is one line the program can read. A line read with `input()` also appears in the output, the way it would on a terminal where you type it.

## Reading a line with input()

`input(prompt)` prints the prompt, waits for one line, and returns it as a **string**, without the newline at the end.

```python run stdin="Sari\n"
name = input("What is your name? ")
print(f"Nice to meet you, {name}!")
print(f"Your name has {len(name)} letters.")
```
```output
What is your name? Sari
Nice to meet you, Sari!
Your name has 4 letters.
```

Change the name in the Input box and run it again.

## Numbers from input

`input` always gives text, even when the user types digits. Convert it with `int()` or `float()` before doing arithmetic; otherwise `+` joins strings instead of adding numbers.

```python run stdin="12\n30\n"
a = input("First number: ")
b = input("Second number: ")
print("As text:", a + b)
print("As numbers:", int(a) + int(b))
```
```output
First number: 12
Second number: 30
As text: 1230
As numbers: 42
```

## Several values on one line

When a line holds several values, `split()` cuts it at whitespace and `map` converts every piece. Unpacking assigns the pieces to names in one step.

```python run stdin="1.5 2 4\n"
width, height, depth = map(float, input().split())
print(f"Volume: {width * height * depth} cubic metres")
```
```output
1.5 2 4
Volume: 12.0 cubic metres
```

If the line has a different number of values than names, Python raises a `ValueError`, a sign that the input is not what you expected.

## Reading until the input ends

Programs that process data often read every line until there is no more input. `sys.stdin` can be looped over line by line; each line still ends with `\n`, so `strip()` it.

```python run stdin="apple 3\nbanana 5\ncherry 12\n"
import sys

total = 0
for line in sys.stdin:
    fruit, count = line.split()
    total += int(count)
    print(f"{fruit:<8}{count:>4}")
print(f"{'total':<8}{total:>4}")
```
```output
apple      3
banana     5
cherry    12
total     20
```

This pattern, read, split, convert, accumulate, is the core of countless command-line tools. On your own computer you could run it as `python3 count.py < fruits.txt`.

## Output in detail

`print` turns each value into text with `str()`. To control layout use f-string format specs (see [Strings and text](#/python/strings)). For warnings and errors, write to **standard error** so they do not mix with the program's real results when output is redirected to a file.

```python run
import sys

print("result: 42")
print("warning: using default settings", file=sys.stderr)
values = [3, 1, 2]
print(*values)              # * spreads the list into separate arguments
print(*values, sep=", ")
```
```output
result: 42
3 1 2
3, 1, 2
warning: using default settings
```

Notice that the warning appears at the end. Standard output and standard error are separate streams; this site shows errors after the normal output, and a terminal may interleave them differently.

## When there is no input

`input()` raises `EOFError` if the input has already ended. Leave the Input box empty and run this example: the program asks for a line that is not there.

```python run
answer = input("Continue? ")
print("You said", answer)
```
```output
Continue? Traceback (most recent call last):
  File "main.py", line 1, in <module>
    answer = input("Continue? ")
EOFError: EOF when reading a line
```

You will learn to handle this gracefully with `try` and `except` in [Errors and exceptions](#/python/errors).

<!-- quiz -->
1. The user types `5` for `x = input()`. What is `x * 2`?
   - [ ] `10`
   - [x] `"55"`
   - [ ] An error
   > `input` returns the string `"5"`, and multiplying a string by 2 repeats it. Convert with `int(x)` first.
2. How do you read the two whole numbers on the line `"3 4"`?
   - [x] `a, b = map(int, input().split())`
   - [ ] `a, b = int(input())`
   - [ ] `a, b = input().split(int)`
   > `split()` gives `["3", "4"]` and `map(int, …)` converts each piece before unpacking.
3. Where should a program print an error message such as `file not found`?
   - [ ] Standard input
   - [ ] Standard output
   - [x] Standard error, with `print(..., file=sys.stderr)`
   > Keeping errors on their own stream means `python3 tool.py > result.txt` saves only real results.
4. What does `for line in sys.stdin:` give you on each step?
   - [ ] One word
   - [x] One line, still ending with a newline
   - [ ] The whole input at once
   > Iterating over a text stream yields lines including `"\n"`, which is why the example calls `split()` or `strip()`.
<!-- /quiz -->
