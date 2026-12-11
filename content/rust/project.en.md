---
title: Task Notes in Rust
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

1. **`Task`** holds one task and knows how to show itself with `line()` and `json()`. The priority is a `&'static str` taken from the `PRIORITIES` constant, so only the three known values can appear.
2. **`TaskList`** owns the tasks in a `BTreeMap` keyed by id: adding, finding, removing, sorting and counting. It never prints; every operation that can fail returns `Result<_, TaskError>`.
3. **`run()`** turns one command into the lines to print with a `match`. It is the only place that knows the command names.
4. **`main()`** reads standard input line by line, prints each command after `>` and its result, and turns a `TaskError` into an `error:` line.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `println!`, the `//!` and `///` doc comments | [Introduction and your first program](#/rust/intro) |
| the `PRIORITIES` and `HELP` constants | [Variables, values and types](#/rust/variables) |
| the rounded percentage `(100 * done + total / 2) / total`, `\|\|` in `find` | [Operators and expressions](#/rust/operators) |
| `format!("{:>3} …")`, `strip_prefix`, `split_whitespace`, `join` | [Strings and text](#/rust/strings) |
| `io::stdin().lock().lines()` in `main()` | [Input and output](#/rust/input-output) |
| the `match` in `run()`, `if let … else if let` in `add` | [Making decisions](#/rust/conditionals) |
| `for` over words, tags and input lines | [Loops](#/rust/loops) |
| free functions `run`, `lines`, `quote` and the generic `fail` | [Functions](#/rust/functions) |
| `Vec<&str>` of words, slices `&words[1..]`, `retain` | [Lists, arrays and tuples](#/rust/collections) |
| the `BTreeMap` of tasks and of tag counts with `entry` | [Maps, dictionaries and sets](#/rust/maps-sets) |
| the structs `Task` and `TaskList` with `impl` blocks and `#[derive(Default)]` | [Classes, structs and objects](#/rust/oop) |
| `Display` and `Error` implemented for `TaskError` | [Interfaces and generics](#/rust/interfaces) |
| `Result`, the `?` operator and `let … else` for missing arguments | [Errors and exceptions](#/rust/errors) |
| `use std::collections::BTreeMap` and the other `use` lines | [Modules and packages](#/rust/modules) |
| hand-written JSON with escaping in `json()` and `quote()` | [Files and data formats](#/rust/files) |
| iterator chains with `filter`, `map`, `flat_map` and `collect` | [Functional programming](#/rust/functional) |
| `sorted()` returns borrowed `&Task`s, `remove` returns the owned `Task` | [Memory, references and copying](#/rust/memory) |
| one thread: each command finishes before the next | [Concurrency and async](#/rust/concurrency) |
| `TaskList` never prints, so it is easy to test with `#[test]` | [Testing and debugging](#/rust/testing) |
| `sort_by_key` with a tuple key, `strip_prefix(…).filter(…)` | [Idioms and style](#/rust/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn: `strip_prefix` returns `Some(rest)` only when the word starts with the prefix, and `filter` or `find` then decide whether the rest is acceptable. Anything else is part of the title.

```rust run
const PRIORITIES: [&str; 3] = ["high", "normal", "low"];

fn split_add<'a>(words: &[&'a str]) -> (String, Vec<String>, &'static str) {
    let (mut title, mut tags, mut priority) = (Vec::new(), Vec::new(), "normal");
    for w in words {
        if let Some(tag) = w.strip_prefix('#').filter(|t| !t.is_empty()) {
            tags.push(tag.to_lowercase());
        } else if let Some(p) = w.strip_prefix('!').and_then(|p| PRIORITIES.iter().find(|k| **k == p)) {
            priority = p;
        } else {
            title.push(*w);
        }
    }
    (title.join(" "), tags, priority)
}

fn main() {
    let a: Vec<&str> = "Buy rice #Home !high".split(' ').collect();
    let b: Vec<&str> = "Pay 100! bill #".split(' ').collect();
    println!("{:?}", split_add(&a));
    println!("{:?}", split_add(&b));
}
```
```output
("Buy rice", ["home"], "high")
("Pay 100! bill #", [], "normal")
```

The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. Because `p` comes from the `PRIORITIES` array, it is a `&'static str` and can be stored without copying.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. A tuple compares field by field, so one `sort_by_key` with `(done, rank, id)` expresses all three rules; `false` sorts before `true`.

```rust run
fn main() {
    // (id, done, priority rank: 0 high, 1 normal, 2 low)
    let mut tasks = vec![(1, true, 0), (2, false, 1), (4, false, 2), (5, false, 0)];
    tasks.sort_by_key(|&(id, done, rank)| (done, rank, id));
    let ids: Vec<u32> = tasks.iter().map(|t| t.0).collect();
    println!("{ids:?}");
}
```
```output
[5, 2, 4, 1]
```

## Exercises

1. Add a `rename <id> <new title>` command. Reuse `get_mut`, and decide whether an empty new title should be an error.
2. Replace the `&'static str` priority with an `enum Priority { High, Normal, Low }` deriving `PartialOrd` and `Ord`, so the sort key no longer needs `rank()` (lessons 11 and 12).
3. Save the tasks to `tasks.json` with `serde_json` after each change and load them at start; treat a missing file as an empty list (lesson 15).
4. Move `Task` and `TaskList` into `src/tasks.rs`, then add a `#[cfg(test)]` module that tests adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
