---
title: Task Notes in TypeScript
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

1. **`Task`**, a class with parameter properties, holds one task and knows how to show itself as a line. `id` is `readonly`.
2. **`TaskList`** owns all the tasks in a private `#tasks` map: adding, finding, removing, sorting and counting. It never prints; it returns values or throws `TaskError`.
3. **`run()`** turns one command into the lines to print. Its `switch` is the only place that knows the command names.
4. **`main()`** reads lines with `prompt()` until it returns `null`, prints each command after `>` and its result, and turns a `TaskError` into an `error:` line. Any other error is thrown again, because it is a bug, not a user mistake.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `console.log`, the JSDoc comments | [Introduction and your first program](#/typescript/intro) |
| `PRIORITIES` `as const`, inferred `let` and `const` types | [Variables, values and types](#/typescript/variables) |
| `Number(a.done) - Number(b.done) \|\| …` in the sort, `??` | [Operators and expressions](#/typescript/operators) |
| template literals, `padStart(3)`, `trim`, `split(/\s+/)`, `join` | [Strings and text](#/typescript/strings) |
| reading `string \| null` lines with `prompt()` until `null` | [Input and output](#/typescript/input-output) |
| the `switch` in `run()`, narrowing `first !== undefined` | [Making decisions](#/typescript/conditionals) |
| `for…of` over words and tasks, the `while` loop in `main()` | [Loops](#/typescript/loops) |
| typed parameters and return types, default parameters | [Functions](#/typescript/functions) |
| `string[]` for title words, `readonly string[]` parameters | [Lists, arrays and tuples](#/typescript/collections) |
| `Map<number, Task>` keyed by id, `Record<Priority, string>` | [Maps, dictionaries and sets](#/typescript/maps-sets) |
| the `Task` and `TaskList` classes, `readonly`, private `#` fields | [Classes, structs and objects](#/typescript/oop) |
| `Iterable<Task>` parameter, the `Priority` type from `keyof typeof` | [Interfaces and generics](#/typescript/interfaces) |
| `TaskError extends Error`, `override`, narrowing with `instanceof` | [Errors and exceptions](#/typescript/errors) |
| one file here; `TaskList` would move to its own module with `export` | [Modules and the standard library](#/typescript/modules) |
| `JSON.stringify` in `export` | [Files and data formats](#/typescript/files) |
| the arrow functions passed to `sort`, `filter` and `map` | [Functional style and iterators](#/typescript/functional) |
| `[...tasks]` copies before sorting; each task gets its own `tags` array | [Memory, references and mutability](#/typescript/memory) |
| everything is synchronous: one command finishes before the next starts | [Concurrency](#/typescript/concurrency) |
| `TaskList` never prints, so it is easy to test | [Testing and debugging](#/typescript/testing) |
| the type guard `isPriority`, `as const` instead of an enum | [Idioms and good style](#/typescript/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. The type guard `isPriority` checks a word at run time **and** tells the checker that, inside the `if`, the word is a `Priority`, so it can be assigned without a cast.

```typescript run
const PRIORITIES = { high: 0, normal: 1, low: 2 } as const;
type Priority = keyof typeof PRIORITIES;
const isPriority = (word: string): word is Priority => word in PRIORITIES;

function splitAdd(words: string[]): [title: string, tags: string[], priority: Priority] {
  const title: string[] = [], tags: string[] = [];
  let priority: Priority = "normal";
  for (const w of words) {
    const rest = w.slice(1);
    if (w.startsWith("#") && rest) tags.push(rest.toLowerCase());
    else if (w.startsWith("!") && isPriority(rest)) priority = rest;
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

The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. The labelled tuple return type documents what each position means.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. The comparator subtracts each key in turn and moves on with `||` only on a tie. TypeScript does not allow arithmetic on booleans, so `Number(done)` turns `false`/`true` into `0`/`1` explicitly.

```typescript run
type T = { id: number; done: boolean; priority: number };
const tasks: T[] = [
  { id: 1, done: true, priority: 0 },
  { id: 2, done: false, priority: 1 },
  { id: 4, done: false, priority: 2 },
  { id: 5, done: false, priority: 0 },
];
const order = tasks.toSorted((a, b) => Number(a.done) - Number(b.done) || a.priority - b.priority || a.id - b.id);
console.log(order.map((t) => t.id));
```
```output
[ 5, 2, 4, 1 ]
```

## Exercises

1. Add a `rename <id> <new title>` command. Only `run()` and one new `TaskList` method need to change; the checker will point at anything you forget.
2. Add a `due:2026-08-17` word that sets an optional `due?: string` on `Task`, and show overdue tasks first.
3. Turn the command names into a union type `Command` and make `run` exhaustive with a `never` check (lesson 6).
4. Move `Task`, `TaskList` and `TaskError` into `tasks.ts` with `export`, and write Vitest tests for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
