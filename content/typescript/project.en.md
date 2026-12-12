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

## How each part works

The program has the same nine parts in every language. For each part: what it does and how its logic works, then what TypeScript brings to it. The whole program is at the bottom of this page, so you can read the code next to the explanation.

### 1. Adding a task: `TaskList.add(words)`

Reads the words after `add` one at a time and puts each in one of three piles: a word that starts with `#` and has more after it is a tag (stored in lowercase), a word that is `!` followed by a known priority sets the priority, and every other word belongs to the title. If no title words are left it refuses with an error instead of creating an empty task. Otherwise the task gets the next id, the counter goes up, and the task is stored under its id. Ids are never reused, even after `remove`, so a number always means the same task.

**In TypeScript:** `isPriority(rest)` is a type guard (`word is Priority`), so after the check TypeScript knows `rest` is `"high"`, `"normal"` or `"low"`. The `Task` constructor declares its fields as parameter properties (`public title: string`).

### 2. Finding a task by its id: `TaskList.get(text)`

Turns what the user typed after `done`, `undo` or `remove` into a task. A leading `#` is allowed (`done #3`), the rest must be digits, and the id must exist. Every other case becomes the same error, `no task …`, so the commands that use it do not each repeat these checks.

**In TypeScript:** `Map<number, Task>.get` returns `Task | undefined`, and the compiler will not let you use the task until the `if (!task) throw` has ruled out `undefined`.

### 3. Showing a task as a row: `Task.line()`

Turns one task into the row that `list` and `find` print, such as `  1 [ ] ! Buy rice and eggs  #home`. The id is padded to three characters so the columns line up, the box is `[x]` for a finished task and `[ ]` otherwise, the mark is `!` for high, a space for normal and `.` for low priority, and the tags follow after two spaces, each with its `#` put back.

**In TypeScript:** The same template literal as JavaScript; `MARKS` is typed `Record<Priority, string>`, so a missing mark would be a compile error.

### 4. The display order: `TaskList.sorted()`

Returns the tasks with a three-part key: unfinished before finished, then high, normal, low, then by id, which is also the order in which they were added. Each part only decides when all the parts before it are equal. `list`, `find` and `export` all use this one order, so the program never shows the same tasks in two different orders.

**In TypeScript:** The same `||` chain as JavaScript; the parameter has a default value (`tasks: Iterable<Task> = this.#tasks.values()`).

### 5. Searching: `TaskList.find(word)`

Lowercases the search word once, then keeps every task, in display order, whose lowercased title contains the word or whose tags include it exactly. So `find rice` matches "Buy rice and eggs" and `find home` matches the tag `#home`, but `find hom` does not match the tag.

**In TypeScript:** `filter` with `includes` on the title and on the tags, returning `Task[]`.

### 6. Statistics: `TaskList.stats()`

Counts all tasks and the finished ones and rounds the percentage to a whole number (half rounds up, so 1 of 8 is 13%). Then it counts how often each tag appears and lists the tags from most to least used, with ties in alphabetical order, so the output is the same every time.

**In TypeScript:** `Math.round` for the percentage, a `Map<string, number>` for the tag counts, and `??` to start a missing count at 0.

### 7. Exporting as JSON: `export in run()`

Writes each task, in display order, as one line of JSON: an object with `id`, `title`, `priority`, `tags` and `done`. Quotes and backslashes inside the text must be escaped (`\"` and `\\`), otherwise a title such as `Say "hi"` would end the string early and break the JSON.

**In TypeScript:** `JSON.stringify(t)`; TypeScript types disappear when compiled, so the JSON is exactly what JavaScript would write.

### 8. Carrying out one command: `run(tasks, command, args): string[]`

The dispatcher. It looks at the command word, checks that commands which need an argument got one (`usage: done <id>`), calls the matching method and turns the result into the lines to print, including the messages for an empty result such as `(no tasks)`. It is the only part that knows the command names, so adding a command means changing only this part.

**In TypeScript:** A `switch`; `first` has type `string | undefined`, so each command that needs it must check for `undefined` before using it.

### 9. The main loop: `main(): void`

Reads a line, trims it, and skips it if it is empty or starts with `//`. Otherwise it prints the line after `> ` so the output reads like a transcript, splits it on whitespace into the command (lowercased) and its arguments, and runs it. A task error becomes an `error:` line and the loop goes on with the next line. When the input ends it prints `bye`.

**In TypeScript:** `let raw: string | null` with `while ((raw = prompt()) !== null)`; `TaskError` sets `override name` so the error knows its class name.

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
