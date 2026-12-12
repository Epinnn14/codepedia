---
title: Task Notes in Python
level: intermediate
minutes: 20
summary: A complete to-do list program that uses most of what the twenty lessons teach, with a map from each part of the code back to its lesson.
---

## What the program does

Task Notes is a to-do list you drive with typed commands. It reads one command per line, prints the result, and keeps the tasks in memory. The same program exists in every language on this site, with the same commands, so you can compare how each language solves the same problems.

| Command | What it does |
| --- | --- |
| `add Buy rice #home !high` | adds a task; words starting with `#` are tags, `!high` or `!low` sets the priority |
| `list` or `list #home` | shows tasks, unfinished first, then by priority |
| `done 1`, `undo 1` | marks a task finished or unfinished |
| `remove 1` | deletes a task |
| `find rice` | searches titles and tags |
| `stats` | counts tasks by status and by tag |
| `export` | prints each task as one line of JSON |
| `help` | lists the commands |

Lines starting with `//` are ignored, so you can leave notes in the input. Mistakes such as `done 9` or an unknown command print an `error:` line and the program carries on.

## How it is organised

The program is split so that each part has one job:

1. **`Task`**, a dataclass, holds one task and knows how to show itself as a line.
2. **`TaskList`** owns all the tasks: adding, finding, removing, sorting and counting. It never prints; it returns values or raises `TaskError`.
3. **`run()`** turns one command into the lines to print. It is the only place that knows the command names.
4. **`main()`** reads standard input, prints each command after `>` and its result, and turns a `TaskError` into an `error:` line.

Keeping printing out of `TaskList` means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercise below).

## How each part works

The program has the same nine parts in every language. For each part: what it does and how its logic works, then what Python brings to it. The whole program is at the bottom of this page, so you can read the code next to the explanation.

### 1. Adding a task: `TaskList.add(words)`

Reads the words after `add` one at a time and puts each in one of three piles: a word that starts with `#` and has more after it is a tag (stored in lowercase), a word that is `!` followed by a known priority sets the priority, and every other word belongs to the title. If no title words are left it refuses with an error instead of creating an empty task. Otherwise the task gets the next id, the counter goes up, and the task is stored under its id. Ids are never reused, even after `remove`, so a number always means the same task.

**In Python:** The three piles are made in one line (`title, tags, priority = [], [], "normal"`), `w[1:]` slices off the first character, and `raise TaskError(...)` stops with the message.

### 2. Finding a task by its id: `TaskList.get(text)`

Turns what the user typed after `done`, `undo` or `remove` into a task. A leading `#` is allowed (`done #3`), the rest must be digits, and the id must exist. Every other case becomes the same error, `no task …`, so the commands that use it do not each repeat these checks.

**In Python:** `int(text.lstrip("#"))` converts the text. A bad number (`ValueError`) and a missing id (`KeyError`) are caught by one `except`, and `raise ... from None` keeps the original error out of the message.

### 3. Showing a task as a row: `Task.line()`

Turns one task into the row that `list` and `find` print, such as `  1 [ ] ! Buy rice and eggs  #home`. The id is padded to three characters so the columns line up, the box is `[x]` for a finished task and `[ ]` otherwise, the mark is `!` for high, a space for normal and `.` for low priority, and the tags follow after two spaces, each with its `#` put back.

**In Python:** An f-string does the layout: `{self.id:>3}` right-aligns the id in three characters, and a small dict maps each priority to its mark.

### 4. The display order: `TaskList.sorted()`

Returns the tasks with a three-part key: unfinished before finished, then high, normal, low, then by id, which is also the order in which they were added. Each part only decides when all the parts before it are equal. `list`, `find` and `export` all use this one order, so the program never shows the same tasks in two different orders.

**In Python:** `sorted(..., key=lambda t: (t.done, PRIORITIES[t.priority], t.id))`: tuples compare item by item, and `False` sorts before `True`.

### 5. Searching: `TaskList.find(word)`

Lowercases the search word once, then keeps every task, in display order, whose lowercased title contains the word or whose tags include it exactly. So `find rice` matches "Buy rice and eggs" and `find home` matches the tag `#home`, but `find hom` does not match the tag.

**In Python:** One list comprehension, with `in` doing both checks: text inside the title and membership in the tags list.

### 6. Statistics: `TaskList.stats()`

Counts all tasks and the finished ones and rounds the percentage to a whole number (half rounds up, so 1 of 8 is 13%). Then it counts how often each tag appears and lists the tags from most to least used, with ties in alphabetical order, so the output is the same every time.

**In Python:** `sum(t.done for t in ...)` counts the finished tasks because `True` counts as 1, and `round()` rounds the percentage. The tag counts live in a dict (`tags.get(tag, 0) + 1`) sorted by the key `(-count, name)`.

### 7. Exporting as JSON: `export in run()`

Writes each task, in display order, as one line of JSON: an object with `id`, `title`, `priority`, `tags` and `done`. Quotes and backslashes inside the text must be escaped (`\"` and `\\`), otherwise a title such as `Say "hi"` would end the string early and break the JSON.

**In Python:** `json.dumps(asdict(t))` turns the dataclass into a dict and then into JSON; the `json` module does the escaping.

### 8. Carrying out one command: `run(tasks, command, args)`

The dispatcher. It looks at the command word, checks that commands which need an argument got one (`usage: done <id>`), calls the matching method and turns the result into the lines to print, including the messages for an empty result such as `(no tasks)`. It is the only part that knows the command names, so adding a command means changing only this part.

**In Python:** An `if` chain on the command name. `[...] or ["(no tasks)"]` uses the fact that an empty list counts as false to supply the empty message.

### 9. The main loop: `main()`

Reads a line, trims it, and skips it if it is empty or starts with `//`. Otherwise it prints the line after `> ` so the output reads like a transcript, splits it on whitespace into the command (lowercased) and its arguments, and runs it. A task error becomes an `error:` line and the loop goes on with the next line. When the input ends it prints `bye`.

**In Python:** `for raw in sys.stdin` reads line by line, `command, *args = line.split()` unpacks the first word and the rest, and `if __name__ == "__main__"` runs `main()` only when the file is started directly.

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `print`, the module docstring, comments | [Introduction and your first program](#/python/intro) |
| `next_id`, `PRIORITIES` written as a constant | [Variables, values and types](#/python/variables) |
| `round(100 * done / total)`, `and`, `or`, comparisons in the sort key | [Operators and expressions](#/python/operators) |
| f-strings with `{self.id:>3}`, `strip`, `split`, `join`, `lstrip("#")` | [Strings and text](#/python/strings) |
| reading `sys.stdin` line by line | [Input and output](#/python/input-output) |
| the `if command == …` chain in `run()` | [Making decisions](#/python/conditionals) |
| `for w in words`, list comprehensions in `find` and `list` | [Loops](#/python/loops) |
| `run()` and `main()`, default arguments, early `return` | [Functions](#/python/functions) |
| the list of title words, `sorted(…, key=…)` | [Lists, arrays and tuples](#/python/collections) |
| `self.tasks` as a dict keyed by id, the tag counts | [Maps, dictionaries and sets](#/python/maps-sets) |
| the `Task` and `TaskList` classes | [Classes, structs and objects](#/python/oop) |
| type hints such as `list[Task]` and `dict[int, Task]` | [Interfaces and generics](#/python/interfaces) |
| `TaskError`, `try`/`except`, `raise … from None` | [Errors and exceptions](#/python/errors) |
| `import json`, `import sys`, `if __name__ == "__main__"` | [Modules and packages](#/python/modules) |
| `json.dumps` in `export` | [Files and data formats](#/python/files) |
| the `lambda` sort keys, `sum(t.done for t in …)` | [Functional tools](#/python/functional) |
| `field(default_factory=list)` instead of a shared `[]` | [Memory, references and mutability](#/python/memory) |
| `TaskList` never prints, so it is easy to test | [Testing](#/python/testing) |
| dataclass, unpacking `command, *args = line.split()`, guard clauses | [Pythonic idioms](#/python/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn; anything that is not a tag or a known priority is part of the title.

```python run
PRIORITIES = {"high": 0, "normal": 1, "low": 2}

def split_add(words):
    title, tags, priority = [], [], "normal"
    for w in words:
        if w.startswith("#") and len(w) > 1:
            tags.append(w[1:].lower())
        elif w.startswith("!") and w[1:] in PRIORITIES:
            priority = w[1:]
        else:
            title.append(w)
    return " ".join(title), tags, priority

print(split_add("Buy rice #Home !high".split()))
print(split_add("Pay 100! bill #".split()))
```
```output
('Buy rice', ['home'], 'high')
('Pay 100! bill #', [], 'normal')
```

The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. A tuple as the sort key does this in one step, because tuples compare item by item and `False` sorts before `True`.

```python run
tasks = [
    {"id": 1, "done": True, "priority": 0},
    {"id": 2, "done": False, "priority": 1},
    {"id": 4, "done": False, "priority": 2},
    {"id": 5, "done": False, "priority": 0},
]
order = sorted(tasks, key=lambda t: (t["done"], t["priority"], t["id"]))
print([t["id"] for t in order])
```
```output
[5, 2, 4, 1]
```

## Exercises

1. Add a `rename <id> <new title>` command. Only `run()` and one new `TaskList` method need to change.
2. Add a `due:2026-08-17` word that sets a due date, and show overdue tasks first. The `datetime` module parses the date.
3. Save the tasks to `tasks.json` after each change and load them at start (lesson 15). Handle a missing file.
4. Write `unittest` tests for `TaskList` alone: adding, finishing, removing a missing id (lesson 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
