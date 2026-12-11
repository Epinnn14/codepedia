---
title: Task Notes in JavaScript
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

1. **`Task`**, a class, holds one task and knows how to show itself as a line.
2. **`TaskList`** owns all the tasks in a private `#tasks` map: adding, finding, removing, sorting and counting. It never prints; it returns values or throws `TaskError`.
3. **`run()`** turns one command into the lines to print. Its `switch` is the only place that knows the command names.
4. **`main()`** reads lines with `prompt()` until it returns `null`, prints each command after `>` and its result, and turns a `TaskError` into an `error:` line. Any other error is thrown again, because it is a bug, not a user mistake.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `console.log`, the JSDoc comment at the top | [Introduction and your first program](#/javascript/intro) |
| `const PRIORITIES`, `let shown`, numbers and booleans | [Variables, values and types](#/javascript/variables) |
| `a.done - b.done \|\| …` in the sort, `??`, `===` | [Operators and expressions](#/javascript/operators) |
| template literals, `padStart(3)`, `trim`, `split(/\s+/)`, `join` | [Strings and text](#/javascript/strings) |
| reading lines with `prompt()` until `null` | [Input and output](#/javascript/input-output) |
| the `switch` in `run()`, the `if`/`else if` chain in `add` | [Making decisions](#/javascript/conditionals) |
| `for…of` over words and tasks, the `while` loop in `main()` | [Loops](#/javascript/loops) |
| `run()` and `main()`, default parameters, early `return` | [Functions](#/javascript/functions) |
| the title words array, `[...tasks].sort(…)`, `filter`, `map` | [Lists, arrays and tuples](#/javascript/collections) |
| the `#tasks` `Map` keyed by id, the tag counts | [Maps, dictionaries and sets](#/javascript/maps-sets) |
| the `Task` and `TaskList` classes, private `#` fields | [Classes, structs and objects](#/javascript/oop) |
| `run()` only needs objects with `add`, `get`, `sorted`… (duck typing) | [Interfaces and generics](#/javascript/interfaces) |
| `TaskError extends Error`, `throw`, `try`/`catch`, `instanceof` | [Errors and exceptions](#/javascript/errors) |
| one file here; `TaskList` would move to its own module with `export` | [Modules and packages](#/javascript/modules) |
| `JSON.stringify` in `export` | [Files and data formats](#/javascript/files) |
| the arrow functions passed to `sort`, `filter` and `map` | [Functional tools](#/javascript/functional) |
| `[...tasks]` copies before sorting; each task gets its own `tags` array | [Memory, references and mutability](#/javascript/memory) |
| everything is synchronous: one command finishes before the next starts | [Concurrency](#/javascript/concurrency) |
| `TaskList` never prints, so it is easy to test | [Testing](#/javascript/testing) |
| destructuring `const [command, ...args]`, `??`, guard clauses | [Idiomatic JavaScript](#/javascript/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn; anything that is not a tag or a known priority is part of the title.

```javascript run
const PRIORITIES = { high: 0, normal: 1, low: 2 };

function splitAdd(words) {
  const title = [], tags = [];
  let priority = "normal";
  for (const w of words) {
    if (w.startsWith("#") && w.length > 1) tags.push(w.slice(1).toLowerCase());
    else if (w.startsWith("!") && w.slice(1) in PRIORITIES) priority = w.slice(1);
    else title.push(w);
  }
  return [title.join(" "), tags, priority];
}

console.log(splitAdd("Buy rice #Home !high".split(" ")));
console.log(splitAdd("Pay 100! bill #".split(" ")));
```
```output
[ 'Buy rice', [ 'home' ], 'high' ]
[ 'Pay 100! bill #', [], 'normal' ]
```

The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. `in` checks whether the object has that key.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. The comparator subtracts each key in turn and moves on with `||` only when the result is `0` (a tie). `true - false` is `1`, so finished tasks go last.

```javascript run
const tasks = [
  { id: 1, done: true, priority: 0 },
  { id: 2, done: false, priority: 1 },
  { id: 4, done: false, priority: 2 },
  { id: 5, done: false, priority: 0 },
];
const order = tasks.toSorted((a, b) => a.done - b.done || a.priority - b.priority || a.id - b.id);
console.log(order.map((t) => t.id));
```
```output
[ 5, 2, 4, 1 ]
```

## Exercises

1. Add a `rename <id> <new title>` command. Only `run()` and one new `TaskList` method need to change.
2. Add a `due:2026-08-17` word that sets a due date, and show overdue tasks first. `new Date("2026-08-17")` parses the date; `Temporal.PlainDate` is the newer API where available.
3. In Node.js, save the tasks to `tasks.json` after each change with `fs/promises` and load them at start (lesson 15). Handle a missing file.
4. Move `Task`, `TaskList` and `TaskError` into `tasks.mjs` with `export`, and write `node:test` tests for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
