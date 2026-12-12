---
title: Task Notes in Java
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

1. **`Task`** holds one task: final fields for what never changes, a mutable `done` flag, and methods `line()` and `json()` that show it.
2. **`TaskList`** owns the tasks in a `LinkedHashMap` keyed by id: adding, finding, removing, sorting and counting. It never prints; it returns values or throws the checked `TaskException`.
3. **`run()`** turns one command into the lines to print with a `switch`. It is the only place that knows the command names.
4. **`main()`** reads standard input with a `BufferedReader`, prints each command after `>` and its result, and turns a `TaskException` into an `error:` line.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## How each part works

The program has the same nine parts in every language. For each part: what it does and how its logic works, then what Java brings to it. The whole program is at the bottom of this page, so you can read the code next to the explanation.

### 1. Adding a task: `TaskList.add(words)`

Reads the words after `add` one at a time and puts each in one of three piles: a word that starts with `#` and has more after it is a tag (stored in lowercase), a word that is `!` followed by a known priority sets the priority, and every other word belongs to the title. If no title words are left it refuses with an error instead of creating an empty task. Otherwise the task gets the next id, the counter goes up, and the task is stored under its id. Ids are never reused, even after `remove`, so a number always means the same task.

**In Java:** `TaskException` is a checked exception, so `add` must declare `throws TaskException` and every caller must handle it. `List.copyOf(tags)` stores a read-only copy.

### 2. Finding a task by its id: `TaskList.get(text)`

Turns what the user typed after `done`, `undo` or `remove` into a task. A leading `#` is allowed (`done #3`), the rest must be digits, and the id must exist. Every other case becomes the same error, `no task …`, so the commands that use it do not each repeat these checks.

**In Java:** `Integer.parseInt` throws `NumberFormatException` for bad digits and `Map.get` returns `null` for a missing id; both end at the same `throw new TaskException("no task " + text)`.

### 3. Showing a task as a row: `Task.line()`

Turns one task into the row that `list` and `find` print, such as `  1 [ ] ! Buy rice and eggs  #home`. The id is padded to three characters so the columns line up, the box is `[x]` for a finished task and `[ ]` otherwise, the mark is `!` for high, a space for normal and `.` for low priority, and the tags follow after two spaces, each with its `#` put back.

**In Java:** `String.format("%3d %s %s %s", ...)` lays out the row and a stream with `Collectors.joining(" ")` builds the tags.

### 4. The display order: `TaskList.sorted()`

Returns the tasks with a three-part key: unfinished before finished, then high, normal, low, then by id, which is also the order in which they were added. Each part only decides when all the parts before it are equal. `list`, `find` and `export` all use this one order, so the program never shows the same tasks in two different orders.

**In Java:** `Comparator.comparing(t -> t.done).thenComparing(...).thenComparingInt(t -> t.id)` reads like the rule itself; `Boolean` sorts `false` first.

### 5. Searching: `TaskList.find(word)`

Lowercases the search word once, then keeps every task, in display order, whose lowercased title contains the word or whose tags include it exactly. So `find rice` matches "Buy rice and eggs" and `find home` matches the tag `#home`, but `find hom` does not match the tag.

**In Java:** A stream: `sorted().stream().filter(...).toList()`.

### 6. Statistics: `TaskList.stats()`

Counts all tasks and the finished ones and rounds the percentage to a whole number (half rounds up, so 1 of 8 is 13%). Then it counts how often each tag appears and lists the tags from most to least used, with ties in alphabetical order, so the output is the same every time.

**In Java:** `Math.round(100.0 * done / total)` rounds the percentage. A `TreeMap` keeps the tags alphabetical, `merge(tag, 1, Integer::sum)` counts them, and the stable sort by count keeps ties alphabetical.

### 7. Exporting as JSON: `Task.json() and quote()`

Writes each task, in display order, as one line of JSON: an object with `id`, `title`, `priority`, `tags` and `done`. Quotes and backslashes inside the text must be escaped (`\"` and `\\`), otherwise a title such as `Say "hi"` would end the string early and break the JSON.

**In Java:** The JDK has no JSON writer, so `json()` builds the text by hand and `quote()` escapes `\` and `"`.

### 8. Carrying out one command: `run(tasks, command, args)`

The dispatcher. It looks at the command word, checks that commands which need an argument got one (`usage: done <id>`), calls the matching method and turns the result into the lines to print, including the messages for an empty result such as `(no tasks)`. It is the only part that knows the command names, so adding a command means changing only this part.

**In Java:** A `switch` with arrow cases (`case "done", "undo" -> { ... }`), which never fall through.

### 9. The main loop: `main(String[] args)`

Reads a line, trims it, and skips it if it is empty or starts with `//`. Otherwise it prints the line after `> ` so the output reads like a transcript, splits it on whitespace into the command (lowercased) and its arguments, and runs it. A task error becomes an `error:` line and the loop goes on with the next line. When the input ends it prints `bye`.

**In Java:** `BufferedReader.readLine()` returns `null` at the end of the input, `line.split("\\s+")` splits on whitespace, and `catch (TaskException e)` prints the error line.

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `System.out.println`, the Javadoc comment | [Introduction and your first program](#/java/intro) |
| `static final` maps `PRIORITIES` and `MARKS`, `final` fields | [Variables, values and types](#/java/variables) |
| `Math.round(100.0 * done / total)`, `&&`, `\|\|`, the ternary in `line()` | [Operators and expressions](#/java/operators) |
| `String.format("%3d …")`, `strip`, `split("\\s+")`, `String.join` | [Strings and text](#/java/strings) |
| `BufferedReader.readLine()` until `null` | [Input and output](#/java/input-output) |
| the arrow `switch` in `run()`, `if`/`else if` in `add` | [Making decisions](#/java/conditionals) |
| enhanced `for` over words and tasks, the `while` loop in `main()` | [Loops](#/java/loops) |
| static methods `run`, `lines`, `quote` | [Functions](#/java/functions) |
| `List<String>` for title words, `List.copyOf`, `subList` | [Lists, arrays and tuples](#/java/collections) |
| `LinkedHashMap` keyed by id, a `TreeMap` of tag counts with `merge` | [Maps, dictionaries and sets](#/java/maps-sets) |
| the nested classes `Task` and `TaskList` with private fields | [Classes, structs and objects](#/java/oop) |
| `Comparator.comparing(...).thenComparing(...)` built from lambdas | [Interfaces and generics](#/java/interfaces) |
| the checked `TaskException`, `throws`, `try`/`catch` | [Errors and exceptions](#/java/errors) |
| imports from `java.io`, `java.util` and `java.util.stream` | [Modules and the standard library](#/java/modules) |
| hand-written JSON with escaping in `json()` and `quote()` | [Files and data formats](#/java/files) |
| streams with `filter`, `map` and `Collectors.joining` | [Functional style and iterators](#/java/functional) |
| `List.copyOf(tags)` keeps each task’s tags its own | [Memory, references and mutability](#/java/memory) |
| one thread: each command finishes before the next | [Concurrency](#/java/concurrency) |
| `TaskList` never prints, so it is easy to test | [Testing and debugging](#/java/testing) |
| text blocks for `HELP`, `switch` expressions, `var`-free clear types | [Idioms and good style](#/java/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn; anything that is not a tag or a known priority is part of the title. A small record carries the three results.

```java run
import java.util.*;

public class Main {
    static final Map<String, Integer> PRIORITIES = Map.of("high", 0, "normal", 1, "low", 2);

    record Parsed(String title, List<String> tags, String priority) {}

    static Parsed splitAdd(List<String> words) {
        List<String> title = new ArrayList<>(), tags = new ArrayList<>();
        String priority = "normal";
        for (String w : words) {
            String rest = w.substring(1);
            if (w.startsWith("#") && !rest.isEmpty()) tags.add(rest.toLowerCase());
            else if (w.startsWith("!") && PRIORITIES.containsKey(rest)) priority = rest;
            else title.add(w);
        }
        return new Parsed(String.join(" ", title), tags, priority);
    }

    public static void main(String[] args) {
        System.out.println(splitAdd(List.of("Buy rice #Home !high".split(" "))));
        System.out.println(splitAdd(List.of("Pay 100! bill #".split(" "))));
    }
}
```
```output
Parsed[title=Buy rice, tags=[home], priority=high]
Parsed[title=Pay 100! bill #, tags=[], priority=normal]
```

The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. The record prints itself readably with no extra code.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. `Comparator.comparing` builds the first key, and each `thenComparing` only decides when the earlier keys tie. `Boolean` sorts `false` before `true`.

```java run
import java.util.*;

public class Main {
    record T(int id, boolean done, int priority) {}

    public static void main(String[] args) {
        List<T> tasks = new ArrayList<>(List.of(new T(1, true, 0), new T(2, false, 1), new T(4, false, 2), new T(5, false, 0)));
        tasks.sort(Comparator.comparing(T::done).thenComparingInt(T::priority).thenComparingInt(T::id));
        System.out.println(tasks.stream().map(T::id).toList());
    }
}
```
```output
[5, 2, 4, 1]
```

## Exercises

1. Add a `rename <id> <new title>` command. `title` is final, so either make it mutable or replace the task with a new one; decide which you prefer and why.
2. Add a `due:2026-08-17` word parsed with `LocalDate.parse`, and show overdue tasks first.
3. With a JDK, save the tasks to `tasks.json` using Jackson after each change and load them at start; treat a missing file as an empty list (lesson 15).
4. Move `Task` and `TaskList` into their own files in a package and write JUnit 5 tests for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
