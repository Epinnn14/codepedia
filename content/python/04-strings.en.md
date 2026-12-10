---
title: Strings and text
level: beginner
minutes: 25
summary: Making strings, indexing and slicing, the methods you use every day, f-strings for formatting, and why strings cannot be changed in place.
---

## Writing strings

A string is a sequence of characters. Use single or double quotes, whichever avoids escaping; triple quotes span several lines. A backslash starts an *escape*: `\n` is a newline, `\t` a tab, `\\` a backslash. A raw string `r"..."` keeps backslashes as they are, handy for Windows paths and regular expressions.

```python run
quote = "It's easy"
reply = 'She said "yes"'
poem = """Roses are red,
violets are blue"""
print(quote)
print(reply)
print(poem)
print("one\ttwo\nthree")
print(r"C:\new\table")
```
```output
It's easy
She said "yes"
Roses are red,
violets are blue
one	two
three
C:\new\table
```

Python strings are Unicode: `"Jakarta 🌏"`, `"Ðiếu"` and `"日本"` are all ordinary strings.

## Indexing and slicing

Each character has a position, counted from 0. Negative positions count from the end. A *slice* `s[start:stop]` takes the characters from `start` up to, but not including, `stop`; a third number is the step.

```python run
word = "codepedia"
print(word[0], word[4], word[-1])
print(word[0:4], word[4:], word[:4], word[-3:])
print(word[::2], word[::-1])
print(len(word))
```
```output
c p a
code pedia code dia
cdpda aidepedoc
9
```

Slicing never fails with a position out of range (`word[5:100]` just stops at the end), but indexing does: `word[20]` raises an `IndexError`.

## Strings cannot change

Strings are **immutable**. Methods such as `upper()` return a *new* string and leave the original alone. To "change" a string you build a new one and assign it.

```python run
name = "ana"
name.upper()
print(name)          # unchanged
name = name.upper()
print(name)
name[0] = "E"
```
```output
ana
ANA
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    name[0] = "E"
    ~~~~^^^
TypeError: 'str' object does not support item assignment
```

## Methods you use every day

```python run
text = "  Learn Python, write Python  "
clean = text.strip()
print(clean)
print(clean.lower(), "|", clean.upper())
print(clean.replace("Python", "Go"))
print(clean.count("Python"), clean.find("write"), clean.startswith("Learn"))
words = clean.split(", ")
print(words)
print(" + ".join(["a", "b", "c"]))
print("42".isdigit(), "abc".isalpha(), "Hello World".title())
```
```output
Learn Python, write Python
learn python, write python | LEARN PYTHON, WRITE PYTHON
Learn Go, write Go
2 14 True
['Learn Python', 'write Python']
a + b + c
True True Hello World
```

`split` turns a string into a list of pieces and `join` glues a list back together; you will use this pair constantly when reading files and input. `find` returns `-1` when the text is not there.

## f-strings

An f-string (`f"..."`) puts the value of any expression inside `{}`. After a colon you can give a *format spec*: width, alignment, decimal places, thousands separators.

```python run
name, score, total = "Rani", 47, 50
print(f"{name} scored {score}/{total}")
print(f"That is {score / total:.1%}")
print(f"{1234567.891:,.2f}")
print(f"[{name:<8}] [{name:>8}] [{name:^8}]")
print(f"{7:03d} {255:x} {255:b}")
print(f"{score = }")    # handy for debugging
```
```output
Rani scored 47/50
That is 94.0%
1,234,567.89
[Rani    ] [    Rani] [  Rani  ]
007 ff 11111111
score = 47
```

f-strings are the modern way to format text. You will still see `"Hi %s" % name` and `"Hi {}".format(name)` in older code; they do the same job.

## Building text from pieces

Joining strings with `+` inside a loop creates a new string each time. For many pieces, collect them in a list and `join` once at the end, which is clearer and faster.

```python run
rows = []
for i in range(1, 4):
    rows.append(f"{i} x 7 = {i * 7}")
print("\n".join(rows))
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
```

<!-- quiz -->
1. With `s = "python"`, what is `s[1:4]`?
   - [ ] `pyt`
   - [x] `yth`
   - [ ] `ytho`
   > A slice starts at index 1 (`y`) and stops before index 4, so it takes indices 1, 2 and 3.
2. What happens after `s = "hi"` then `s.upper()` on its own line?
   - [x] Nothing changes: `upper()` returns a new string that is thrown away
   - [ ] `s` becomes `"HI"`
   - [ ] An error, strings have no `upper` method
   > Strings are immutable. You must keep the result: `s = s.upper()`.
3. Which f-string prints `3.14` from `pi = 3.14159`?
   - [ ] `f"{pi:2}"`
   - [x] `f"{pi:.2f}"`
   - [ ] `f"{pi:.2%}"`
   > `.2f` means fixed-point with two decimals. `.2%` would multiply by 100 and add a percent sign.
4. How do you turn `"a,b,c"` into `["a", "b", "c"]`?
   - [ ] `list("a,b,c")`
   - [ ] `"a,b,c".join(",")`
   - [x] `"a,b,c".split(",")`
   > `split` cuts at each separator. `list()` would give every single character, including the commas.
<!-- /quiz -->
