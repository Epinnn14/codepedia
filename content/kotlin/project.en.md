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

## How each part works

The program has the same nine parts in every language. For each part: what it does and how its logic works, then what Kotlin brings to it. The whole program is at the bottom of this page, so you can read the code next to the explanation.

### 1. Adding a task: `TaskList.add(words)`

Reads the words after `add` one at a time and puts each in one of three piles: a word that starts with `#` and has more after it is a tag (stored in lowercase), a word that is `!` followed by a known priority sets the priority, and every other word belongs to the title. If no title words are left it refuses with an error instead of creating an empty task. Otherwise the task gets the next id, the counter goes up, and the task is stored under its id. Ids are never reused, even after `remove`, so a number always means the same task.

**In Kotlin:** A `when` without a subject picks the pile, `tags += ...` adds to a mutable list, and `Task(nextId++, ...)` hands out the id and moves the counter in one step.

### 2. Finding a task by its id: `TaskList.get(text)`

Turns what the user typed after `done`, `undo` or `remove` into a task. A leading `#` is allowed (`done #3`), the rest must be digits, and the id must exist. Every other case becomes the same error, `no task …`, so the commands that use it do not each repeat these checks.

**In Kotlin:** `digits.all { it.isDigit() }` and `toIntOrNull()` return `null` instead of throwing, and `id?.let { tasks[it] } ?: throw TaskException(...)` turns every failure into the same error.

### 3. Showing a task as a row: `Task.line()`

Turns one task into the row that `list` and `find` print, such as `  1 [ ] ! Buy rice and eggs  #home`. The id is padded to three characters so the columns line up, the box is `[x]` for a finished task and `[ ]` otherwise, the mark is `!` for high, a space for normal and `.` for low priority, and the tags follow after two spaces, each with its `#` put back.

**In Kotlin:** `"%3d %s %s %s%s".format(...)` lays out the row and `joinToString(" ") { "#$it" }` builds the tags.

### 4. The display order: `TaskList.sorted()`

Returns the tasks with a three-part key: unfinished before finished, then high, normal, low, then by id, which is also the order in which they were added. Each part only decides when all the parts before it are equal. `list`, `find` and `export` all use this one order, so the program never shows the same tasks in two different orders.

**In Kotlin:** `sortedWith(compareBy({ it.done }, { PRIORITIES.getValue(it.priority) }, { it.id }))`: each selector is used only when the earlier ones tie, and `false` comes before `true`.

### 5. Searching: `find in run()`

Lowercases the search word once, then keeps every task, in display order, whose lowercased title contains the word or whose tags include it exactly. So `find rice` matches "Buy rice and eggs" and `find home` matches the tag `#home`, but `find hom` does not match the tag.

**In Kotlin:** `filter { word in it.title.lowercase() || it.hasTag(word) }`; `in` calls `contains` for both text and lists.

### 6. Statistics: `TaskList.stats()`

Counts all tasks and the finished ones and rounds the percentage to a whole number (half rounds up, so 1 of 8 is 13%). Then it counts how often each tag appears and lists the tags from most to least used, with ties in alphabetical order, so the output is the same every time.

**In Kotlin:** `(100 * done + total / 2) / total` rounds with whole numbers, `groupingBy { it }.eachCount()` counts the tags, and `compareBy({ -it.value }, { it.key })` orders them.

### 7. Exporting as JSON: `Task.json() and jsonString()`

Writes each task, in display order, as one line of JSON: an object with `id`, `title`, `priority`, `tags` and `done`. Quotes and backslashes inside the text must be escaped (`\"` and `\\`), otherwise a title such as `Say "hi"` would end the string early and break the JSON.

**In Kotlin:** `buildString` with a `when` over the characters escapes the text without a library.

### 8. Carrying out one command: `run(tasks, command, args)`

The dispatcher. It looks at the command word, checks that commands which need an argument got one (`usage: done <id>`), calls the matching method and turns the result into the lines to print, including the messages for an empty result such as `(no tasks)`. It is the only part that knows the command names, so adding a command means changing only this part.

**In Kotlin:** `when` is an expression, so `return when (command) { ... }` returns the lines of whichever branch ran; `first ?: throw ...` handles a missing argument.

### 9. The main loop: `main()`

Reads a line, trims it, and skips it if it is empty or starts with `//`. Otherwise it prints the line after `> ` so the output reads like a transcript, splits it on whitespace into the command (lowercased) and its arguments, and runs it. A task error becomes an `error:` line and the loop goes on with the next line. When the input ends it prints `bye`.

**In Kotlin:** `generateSequence(::readlnOrNull)` reads lines until the input ends, `split(Regex("\\s+"))` splits, and `try`/`catch (e: TaskException)` prints the error line.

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
