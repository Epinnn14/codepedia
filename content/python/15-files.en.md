---
title: Files and data formats
level: intermediate
minutes: 30
summary: Reading and writing text files with open and with, file modes, pathlib, and the two everyday data formats, CSV and JSON.
---

## Files live outside your program

Variables vanish when the program ends. To keep data, write it to a **file**; to use data from elsewhere, read one. A text file is a sequence of characters on disk, usually stored as UTF-8.

The examples on this page run in your browser, which gives Python a small private disk that disappears when you close the tab. The code is exactly what you would write on your own computer.

## Writing and reading with `with`

`open(path, mode)` returns a file object. Use it inside a `with` block: the file is closed when the block ends, even if an error happens, so data is flushed to disk and the file is not left locked.

```python run
with open("diary.txt", "w", encoding="utf-8") as f:
    f.write("Monday: started Python\n")
    f.write("Tuesday: wrote my first loop\n")

with open("diary.txt", "a", encoding="utf-8") as f:
    print("Wednesday: read a file", file=f)

with open("diary.txt", encoding="utf-8") as f:
    text = f.read()

print(text, end="")
print(len(text), "characters")
```
```output
Monday: started Python
Tuesday: wrote my first loop
Wednesday: read a file
75 characters
```

| Mode | Meaning |
| --- | --- |
| `"r"` | read (the default); the file must exist |
| `"w"` | write; creates the file or **empties** an existing one |
| `"a"` | append to the end; creates the file if needed |
| `"x"` | create; fails if the file already exists |
| `"b"` added, as in `"rb"` | binary: bytes instead of text, for images and other non-text files |

Always pass `encoding="utf-8"` for text. Without it Python uses the system's default, which differs between computers and breaks on accented letters.

## Reading line by line

Looping over a file gives one line at a time, including its `\n`. This handles files far larger than memory.

```python run
with open("scores.txt", "w", encoding="utf-8") as f:
    f.write("ana 82\nbudi 67\n\ncitra 91\n")

total = 0
with open("scores.txt", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        line = line.strip()
        if not line:
            continue                     # skip blank lines
        name, score = line.split()
        total += int(score)
        print(f"line {number}: {name:<6}{score:>4}")
print("total", total)
```
```output
line 1: ana     82
line 2: budi    67
line 4: citra   91
total 240
```

## pathlib

`pathlib.Path` represents a path and knows how to join parts, read, write and list folders. It works the same on Windows, macOS and Linux, so prefer it to building paths from strings.

```python run
from pathlib import Path

folder = Path("notes")
folder.mkdir(exist_ok=True)
(folder / "a.txt").write_text("first", encoding="utf-8")
(folder / "b.md").write_text("# second", encoding="utf-8")

for p in sorted(folder.iterdir()):
    print(p.name, p.suffix, p.stat().st_size, "bytes")

target = folder / "missing.txt"
print(target, "exists?", target.exists())
print((folder / "b.md").read_text(encoding="utf-8"))
```
```output
a.txt .txt 5 bytes
b.md .md 8 bytes
notes/missing.txt exists? False
# second
```

## When the file is not there

Opening a missing file raises `FileNotFoundError`. Handle it where you can do something sensible, such as starting with empty data.

```python run
def load_lines(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        print(f"({path} not found, starting empty)")
        return []

print(load_lines("todo.txt"))
```
```output
(todo.txt not found, starting empty)
[]
```

## CSV: tables as text

CSV ("comma-separated values") stores a table one row per line. Do not split on commas yourself, because a value may itself contain a comma inside quotes. The `csv` module handles that, and `DictReader` gives each row as a dictionary keyed by the header.

```python run
import csv

rows = [
    {"item": "Rice, 5 kg", "price": "72000", "qty": "1"},
    {"item": "Eggs", "price": "2500", "qty": "10"},
]
with open("shopping.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["item", "price", "qty"])
    writer.writeheader()
    writer.writerows(rows)

print(open("shopping.csv", encoding="utf-8").read(), end="")

with open("shopping.csv", newline="", encoding="utf-8") as f:
    total = sum(int(r["price"]) * int(r["qty"]) for r in csv.DictReader(f))
print("total:", total)
```
```output
item,price,qty
"Rice, 5 kg",72000,1
Eggs,2500,10
total: 97000
```

`newline=""` lets the `csv` module control line endings itself; without it you get blank lines between rows on Windows.

## JSON: nested data

JSON stores dictionaries, lists, strings, numbers, `true`/`false` and `null`. It is the common format for settings files and web APIs. `json.dump` writes Python data to a file; `json.load` reads it back.

```python run
import json

settings = {"theme": "dark", "font_size": 14, "recent": ["a.py", "b.py"], "beta": False, "token": None}
with open("settings.json", "w", encoding="utf-8") as f:
    json.dump(settings, f, indent=2)

print(open("settings.json", encoding="utf-8").read())

with open("settings.json", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded == settings, type(loaded["recent"]).__name__)
print(json.dumps({"city": "Bandung", "temp": 23.5}))
```
```output
{
  "theme": "dark",
  "font_size": 14,
  "recent": [
    "a.py",
    "b.py"
  ],
  "beta": false,
  "token": null
}
True list
{"city": "Bandung", "temp": 23.5}
```

`dumps` and `loads` (with an **s**, for "string") do the same with strings instead of files. JSON has no tuples, sets or dates: tuples come back as lists, and the others need converting first.

<!-- quiz -->
1. What does opening an existing file with mode `"w"` do?
   - [ ] Adds new text to the end
   - [x] Empties the file before writing
   - [ ] Raises an error because the file exists
   > Use `"a"` to add to the end, or `"x"` to refuse to overwrite.
2. Why open files in a `with` block?
   - [ ] It makes reading faster
   - [x] The file is closed automatically, even if an error happens
   - [ ] It is the only way to write UTF-8
   > Closing flushes buffered data and releases the file.
3. Why use the `csv` module instead of `line.split(",")`?
   - [x] A value can contain a comma inside quotes, which split would break
   - [ ] split does not work on files
   - [ ] CSV files are binary
   > The csv module follows the quoting rules of the format.
4. What does `json.load` give for a JSON array?
   - [ ] A tuple
   - [ ] A string
   - [x] A list
   > JSON arrays become lists and JSON objects become dictionaries.
<!-- /quiz -->
