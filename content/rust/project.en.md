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

## How each part works

The program has the same nine parts in every language. For each part: what it does and how its logic works, then what Rust brings to it. The whole program is at the bottom of this page, so you can read the code next to the explanation.

### 1. Adding a task: `TaskList::add(&mut self, words)`

Reads the words after `add` one at a time and puts each in one of three piles: a word that starts with `#` and has more after it is a tag (stored in lowercase), a word that is `!` followed by a known priority sets the priority, and every other word belongs to the title. If no title words are left it refuses with an error instead of creating an empty task. Otherwise the task gets the next id, the counter goes up, and the task is stored under its id. Ids are never reused, even after `remove`, so a number always means the same task.

**In Rust:** `strip_prefix('#')` returns an `Option`, so `if let Some(tag) = ...` handles "starts with #" and "the rest" in one step. It returns `Result<&Task, TaskError>`, and `self.tasks.entry(id).or_insert(task)` stores the task and hands back a reference to it.

### 2. Finding a task by its id: `TaskList::id_of, get_mut, remove`

Turns what the user typed after `done`, `undo` or `remove` into a task. A leading `#` is allowed (`done #3`), the rest must be digits, and the id must exist. Every other case becomes the same error, `no task …`, so the commands that use it do not each repeat these checks.

**In Rust:** `text.parse::<u32>()` gives a `Result`, and `Ok(id) if self.tasks.contains_key(&id)` uses a match guard to accept only existing ids. The borrow checker needs two versions: `get_mut` for `done`/`undo`, `remove` to take the task out.

### 3. Showing a task as a row: `Task::line(&self)`

Turns one task into the row that `list` and `find` print, such as `  1 [ ] ! Buy rice and eggs  #home`. The id is padded to three characters so the columns line up, the box is `[x]` for a finished task and `[ ]` otherwise, the mark is `!` for high, a space for normal and `.` for low priority, and the tags follow after two spaces, each with its `#` put back.

**In Rust:** `format!("{:>3} {check} {mark} {}", ...)` lays out the row, and a `match` on the priority picks the mark.

### 4. The display order: `TaskList::sorted(&self)`

Returns the tasks with a three-part key: unfinished before finished, then high, normal, low, then by id, which is also the order in which they were added. Each part only decides when all the parts before it are equal. `list`, `find` and `export` all use this one order, so the program never shows the same tasks in two different orders.

**In Rust:** `sort_by_key(|t| (t.done, t.rank(), t.id))`: tuples compare item by item and `false < true`. It returns `Vec<&Task>`, references to the stored tasks, not copies.

### 5. Searching: `TaskList::find(&self, word)`

Lowercases the search word once, then keeps every task, in display order, whose lowercased title contains the word or whose tags include it exactly. So `find rice` matches "Buy rice and eggs" and `find home` matches the tag `#home`, but `find hom` does not match the tag.

**In Rust:** An iterator chain: `into_iter().filter(...).collect()`.

### 6. Statistics: `TaskList::stats(&self)`

Counts all tasks and the finished ones and rounds the percentage to a whole number (half rounds up, so 1 of 8 is 13%). Then it counts how often each tag appears and lists the tags from most to least used, with ties in alphabetical order, so the output is the same every time.

**In Rust:** `(100 * done + total / 2) / total` rounds with whole numbers. A `BTreeMap` keeps the tag names sorted, `*counts.entry(tag).or_insert(0) += 1` counts them, and the stable `sort_by` on the count keeps ties alphabetical.

### 7. Exporting as JSON: `Task::json(&self) and quote()`

Writes each task, in display order, as one line of JSON: an object with `id`, `title`, `priority`, `tags` and `done`. Quotes and backslashes inside the text must be escaped (`\"` and `\\`), otherwise a title such as `Say "hi"` would end the string early and break the JSON.

**In Rust:** Without the serde crate the JSON is built with `format!` (note the doubled braces `{{` for a literal `{`), and `quote()` escapes with `replace`.

### 8. Carrying out one command: `run(tasks, command, args)`

The dispatcher. It looks at the command word, checks that commands which need an argument got one (`usage: done <id>`), calls the matching method and turns the result into the lines to print, including the messages for an empty result such as `(no tasks)`. It is the only part that knows the command names, so adding a command means changing only this part.

**In Rust:** A `match` on the command that returns `Result<Vec<String>, TaskError>`; the `?` operator passes any error straight up, and `let Some(text) = first else { ... }` handles a missing argument.

### 9. The main loop: `main()`

Reads a line, trims it, and skips it if it is empty or starts with `//`. Otherwise it prints the line after `> ` so the output reads like a transcript, splits it on whitespace into the command (lowercased) and its arguments, and runs it. A task error becomes an `error:` line and the loop goes on with the next line. When the input ends it prints `bye`.

**In Rust:** `io::stdin().lock().lines()` reads line by line, `split_whitespace()` splits, and `match run(...) { Ok(lines) => ..., Err(e) => ... }` prints either the lines or the error.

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
