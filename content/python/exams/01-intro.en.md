---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. What does `print("a", "b")` show?
   - [ ] `ab`
   - [x] `a b`
   - [ ] `a, b`
   > `print` puts one space between its arguments by default (`sep=" "`) and ends with a newline.
2. Which line is a comment in Python?
   - [ ] `// note`
   - [x] `# note`
   - [ ] `<!-- note -->`
   > Python comments start with `#` and run to the end of the line. `//` is integer division in Python.
3. Python reads your program and runs it statement by statement. What is the program that does this called?
   - [x] An interpreter
   - [ ] A linker
   - [ ] A browser
   > CPython is an interpreter: it compiles your code to bytecode and runs it straight away, with no separate build step.
4. What does `print("x", end="")` change?
   - [ ] Nothing is printed
   - [x] No newline is added after `x`
   - [ ] `x` is printed twice
   > `end` is what `print` writes after the last argument; the default is `"\n"`.
<!-- /quiz -->

<!-- task -->
## Greeting

Read a name (one line) and print two lines:

```text
Hello, <name>!
Welcome to codepedia.
```

Example: for the input `Sari` the output is `Hello, Sari!` and then `Welcome to codepedia.`

```python starter
name = input()
# your code here
```

```python solution
name = input()
print(f"Hello, {name}!")
print("Welcome to codepedia.")
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to codepedia.
---
in:
Budi
out:
Hello, Budi!
Welcome to codepedia.
---
in:
Ada Lovelace
out:
Hello, Ada Lovelace!
Welcome to codepedia.
```

<!-- explain -->
**Theory.** `input()` returns one line of text without its newline. An f-string (`f"...{name}..."`) inserts a value into text, and each `print` call writes one line.

**Practice.** A common mistake is `print("Hello,", name, "!")`: commas add spaces, so the output becomes `Hello, Sari !`. Build the exact text with an f-string, or with `+` (`"Hello, " + name + "!"`). Do not print a prompt such as `input("Name: ")` in an exam: the prompt becomes part of your output and the test fails.
<!-- /task -->

<!-- task -->
## Framed word

Read one word and print it inside a frame of `*`, with one space on each side:

```text
********
* code *
********
```

The top and bottom lines are as long as the middle line.

```python starter
word = input()
# your code here
```

```python solution
word = input()
middle = f"* {word} *"
print("*" * len(middle))
print(middle)
print("*" * len(middle))
```

```tests
in:
code
out:
********
* code *
********
---
in:
a
out:
*****
* a *
*****
---
in:
Python
out:
**********
* Python *
**********
```

<!-- explain -->
**Theory.** A string times a number repeats it: `"*" * 5` is `*****`. `len(text)` counts characters.

**Practice.** Build the middle line first and measure it; the border is `len(middle)` stars. Counting by hand (`len(word) + 4`) also works, but measuring the line you actually print cannot get out of step if you change the padding later.
<!-- /task -->
