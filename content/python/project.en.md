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
