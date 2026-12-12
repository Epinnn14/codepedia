---
title: Task Notes in Kotlin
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

1. **`Task`** is a class with read-only properties for its fields (only `done` is a `var`) and two functions, `line` and `json`, that show it.
2. **`TaskList`** owns a private map of tasks keyed by id: adding, finding, removing, sorting and counting. It never prints; when something is wrong it throws a `TaskException`.
3. **`run`** turns one command into the lines to print. It is the only place that knows the command names.
4. **`main`** reads lines with `generateSequence(::readlnOrNull)`, prints each command after `>`, and catches `TaskException` to print an `error:` line.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `fun main`, `println`, the `//` comment block at the top | [Introduction and your first program](#/kotlin/intro) |
| top-level `val` maps `PRIORITIES` and `MARKS`, `var nextId` | [Variables and types](#/kotlin/variables) |
| the rounded percentage in `stats` with integer division, `&&` and `||` | [Operators and expressions](#/kotlin/operators) |
| `"%3d …".format`, string templates, `startsWith`, `removePrefix`, `lowercase`, `drop(1)` | [Strings and text](#/kotlin/strings) |
| `generateSequence(::readlnOrNull)`, `split(Regex("\\s+"))`, `toIntOrNull` | [Input and output](#/kotlin/input-output) |
| `when` with string branches in `run`, `when` without a subject in `add`, `if` as an expression | [Conditionals](#/kotlin/conditionals) |
| `for` over words and lines, `continue` in `main` | [Loops](#/kotlin/loops) |
| functions `run` and `show`, expression bodies, `buildString` in `jsonString` | [Functions](#/kotlin/functions) |
| lists of words, tags and output lines, `firstOrNull`, `ifEmpty` | [Lists and arrays](#/kotlin/collections) |
| the `linkedMapOf` of tasks keyed by id and `groupingBy { }.eachCount()` for tag counts | [Maps and sets](#/kotlin/maps-sets) |
| the `Task` and `TaskList` classes, a primary constructor, `private val` | [Classes and objects](#/kotlin/oop) |
| `show` takes any `List<Task>`; the same idea scales to an interface with `line()` | [Interfaces, sealed types and generics](#/kotlin/interfaces) |
| the custom `TaskException`, `throw` as an expression after `?:`, one `try`/`catch` in `main` | [Errors and exceptions](#/kotlin/errors) |
| one file with top-level declarations; a real project splits them by package | [Packages, visibility and Gradle](#/kotlin/modules) |
| JSON built by hand with escaping, the job kotlinx.serialization does in larger programs | [Files and paths](#/kotlin/files) |
| `filter`, `map`, `sortedWith(compareBy(…))`, `count`, `flatMap`, `?.let` | [Functional programming](#/kotlin/functional) |
| `sorted()` returns the same `Task` objects, so `done` changes the stored task | [Memory, references and copying](#/kotlin/memory) |
| one thread: each command finishes before the next | [Coroutines and concurrency](#/kotlin/concurrency) |
| `TaskList` never prints, so it is easy to test with kotlin.test | [Testing and debugging](#/kotlin/testing) |
| `val` by default, a private setter for `nextId` through `private var`, nullable types instead of sentinels | [Idioms and style](#/kotlin/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn by a `when` without a subject: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. The three results come back as a `Triple` and are unpacked in one line.

```kotlin run
val PRIORITIES = setOf("high", "normal", "low")

fun splitAdd(line: String): Triple<String, List<String>, String> {
    val title = mutableListOf<String>()
    val tags = mutableListOf<String>()
    var priority = "normal"
    for (w in line.split(" ")) {
        val rest = w.drop(1)
        when {
            w.startsWith("#") && rest.isNotEmpty() -> tags += rest
            w.startsWith("!") && rest in PRIORITIES -> priority = rest
            else -> title += w
        }
    }
    return Triple(title.joinToString(" "), tags, priority)
}

fun main() {
    for (line in listOf("Buy rice #home !high", "Pay 100! bill # !soon")) {
        val (title, tags, priority) = splitAdd(line)
        println("\"$title\" tags=${tags.size} priority=$priority")
    }
}
```
```output
"Buy rice" tags=1 priority=high
"Pay 100! bill # !soon" tags=0 priority=normal
```

The second line shows the edge cases: `100!` and `!soon` are not priorities and a lone `#` is not a tag, so all three stay in the title.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. `compareBy` takes several selectors and compares by the next one only on a tie, so one line expresses all three rules.

```kotlin run
data class T(val id: Int, val done: Boolean, val rank: Int)

fun main() {
    val tasks = listOf(T(1, true, 0), T(2, false, 1), T(4, false, 2), T(5, false, 0))
    println(tasks.sortedWith(compareBy({ it.done }, { it.rank }, { it.id })).map { it.id })
}
```
```output
[5, 2, 4, 1]
```

`Boolean` is `Comparable` with `false` before `true`, so `{ it.done }` puts unfinished tasks first without turning the flag into a number.

## Exercises

1. Add a `rename <id> <new title>` command. Reuse `get`, and decide whether an empty new title should throw a `TaskException`.
2. Turn `Task` into a `data class` with `val done` and make `done` replace the stored task with `copy(done = true)` (lessons 11 and 20).
3. Save the tasks to `tasks.json` after each change and load them at start with kotlinx.serialization; treat a missing file as an empty list (lesson 15).
4. Move `Task` and `TaskList` into their own package, and write kotlin.test tests for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
