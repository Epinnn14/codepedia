---
title: Task Notes in C#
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

1. **`TodoTask`** is a class with read-only properties (only `Done` can change) and two methods, `Line()` and `Json()`, that show it.
2. **`TaskList`** owns a private `SortedDictionary<int, TodoTask>`: adding, finding, removing, sorting and counting. It never prints; when something is wrong it throws a `TaskException`.
3. **`Commands.Run`** turns one command into the lines to print. It is the only place that knows the command names.
4. **The top-level statements** read lines with `Console.ReadLine`, print each command after `>`, and catch `TaskException` to print an `error:` line.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `Console.WriteLine`, the `//` comment block at the top | [Introduction and your first program](#/csharp/intro) |
| `readonly` fields, the `Help` array, `var` and `int` locals | [Variables, values and types](#/csharp/variables) |
| the rounded percentage in `Stats()`, `\|\|` in the find filter | [Operators and expressions](#/csharp/operators) |
| `{Id,3}` alignment, `StartsWith`, ranges like `w[1..]`, `ToLowerInvariant` | [Strings and text](#/csharp/strings) |
| `Console.ReadLine` until `null`, `int.TryParse` for ids | [Input and output](#/csharp/input-output) |
| the `switch` in `Run`, the `switch` expression in `Line()`, `is "high" or "normal" or "low"` | [Conditions and decisions](#/csharp/conditionals) |
| `foreach` over words, tags and output lines | [Loops and repetition](#/csharp/loops) |
| static methods `Run`, `Show` and `Quote`, expression-bodied members | [Functions](#/csharp/functions) |
| `List<string>` of words, collection expressions like `[empty]` | [Lists, arrays and tuples](#/csharp/collections) |
| `SortedDictionary<int, TodoTask>` of tasks and `SortedDictionary<string, int>` of tag counts | [Maps, dictionaries and sets](#/csharp/maps-sets) |
| the `TodoTask` and `TaskList` classes with primary constructors and private members | [Classes, structs and objects](#/csharp/oop) |
| `IReadOnlyList<string>` for tags, `IEnumerable<string>` as the result of `Run` | [Interfaces and generics](#/csharp/interfaces) |
| the custom `TaskException`, `throw` expressions with `??`, one `catch` in the main loop | [Errors and exceptions](#/csharp/errors) |
| `using System.Text`, static classes `Commands` and `Text` grouping helpers | [Modules and packages](#/csharp/modules) |
| hand-written JSON with escaping in `Quote()` and a raw interpolated string `$$"""…"""` | [Files and data formats](#/csharp/files) |
| LINQ: `OrderBy().ThenBy()`, `Where`, `Select`, `SelectMany`, `Count` | [Functional programming](#/csharp/functional) |
| `Sorted()` returns references to the same task objects, so `done` changes the stored task | [Memory, references and copying](#/csharp/memory) |
| one thread: each command finishes before the next | [Concurrency and async](#/csharp/concurrency) |
| `TaskList` never prints, so it is easy to test with xUnit | [Testing and debugging](#/csharp/testing) |
| `enum Priority`, nullable `string?`, string interpolation, no magic numbers | [Idioms and style](#/csharp/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. A tuple carries the three results.

```csharp run
static (string Title, List<string> Tags, string Priority) SplitAdd(string line)
{
    var title = new List<string>();
    var tags = new List<string>();
    string priority = "normal";
    foreach (string w in line.Split(' ', StringSplitOptions.RemoveEmptyEntries))
    {
        string rest = w[1..];
        if (w[0] == '#' && rest.Length > 0)
            tags.Add(rest);
        else if (w[0] == '!' && rest is "high" or "normal" or "low")
            priority = rest;
        else
            title.Add(w);
    }
    return (string.Join(" ", title), tags, priority);
}

foreach (string line in new[] { "Buy rice #home !high", "Pay 100! bill #" })
{
    var (title, tags, priority) = SplitAdd(line);
    Console.WriteLine($"\"{title}\" tags={tags.Count} priority={priority}");
}
```
```output
"Buy rice" tags=1 priority=high
"Pay 100! bill #" tags=0 priority=normal
```

The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. Deconstruction unpacks the returned tuple in one line.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. `OrderBy` followed by `ThenBy` expresses the three rules in order, and an `enum` sorts by its underlying number, so `High` (0) comes before `Low` (2).

```csharp run
var tasks = new List<T> { new(1, true, Priority.High), new(2, false, Priority.Normal), new(4, false, Priority.Low), new(5, false, Priority.High) };
var sorted = tasks.OrderBy(t => t.Done).ThenBy(t => t.Priority).ThenBy(t => t.Id);
Console.WriteLine(string.Join(" ", sorted.Select(t => t.Id)));

enum Priority { High, Normal, Low }

record T(int Id, bool Done, Priority Priority);
```
```output
5 2 4 1
```

## Exercises

1. Add a `rename <id> <new title>` command. Reuse `Get`, and decide whether an empty new title should throw a `TaskException`.
2. Turn `TodoTask` into a `record` with `init` properties and make `done` return a copy made with `with` (lessons 11 and 20).
3. Save the tasks to `tasks.json` with `System.Text.Json` after each change and load them at start; treat a missing file as an empty list (lesson 15).
4. Move `TodoTask` and `TaskList` into a class library project and write xUnit tests for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
