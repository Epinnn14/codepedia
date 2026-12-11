---
title: Task Notes in Go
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

1. **`Task`**, a struct with JSON tags, holds one task; its `Line` method shows it as a line.
2. **`TaskList`** owns all the tasks in a map keyed by id: adding, finding, removing, sorting and counting. It never prints; its methods return values and an `error` (a `*TaskError`).
3. **`run()`** turns one command into the lines to print. Its `switch` is the only place that knows the command names.
4. **`main()`** scans standard input line by line, prints each command after `>` and its result, and turns a `*TaskError` (found with `errors.As`) into an `error:` line.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `fmt.Println`, the package comment at the top | [Introduction and your first program](#/go/intro) |
| `:=` declarations, zero values such as `priority := "normal"` | [Variables, values and types](#/go/variables) |
| the rounded percentage in `Stats`, `==` and `&&` | [Operators and expressions](#/go/operators) |
| `strings.Fields`, `Join`, `TrimPrefix`, `fmt.Sprintf("%3d …")` | [Strings and text](#/go/strings) |
| reading `os.Stdin` with `bufio.Scanner` | [Input and output](#/go/input-output) |
| the `switch` in `run()` and in `Add` | [Making decisions](#/go/conditionals) |
| `for … range` over words, tasks and tags | [Loops](#/go/loops) |
| functions with several results such as `(*Task, error)` | [Functions](#/go/functions) |
| slices of words and tasks, `slices.SortFunc`, `slices.DeleteFunc` | [Lists, arrays and tuples](#/go/collections) |
| `map[int]*Task` keyed by id, the tag counts, comma-ok lookups | [Maps, dictionaries and sets](#/go/maps-sets) |
| the `Task` and `TaskList` structs with pointer-receiver methods, `NewTaskList` | [Classes, structs and objects](#/go/oop) |
| `*TaskError` satisfies `error` through its `Error()` method | [Interfaces and generics](#/go/interfaces) |
| `TaskError`, `fail()`, `errors.As` in `main` | [Errors and exceptions](#/go/errors) |
| one package `main`; `TaskList` could move to its own package | [Modules and the standard library](#/go/modules) |
| `encoding/json` with struct tags in `export` | [Files and data formats](#/go/files) |
| the comparison functions with `cmp.Or` and `cmp.Compare` | [Functional style and iterators](#/go/functional) |
| `*Task` pointers: `t.Done = …` changes the stored task | [Memory, references and mutability](#/go/memory) |
| one goroutine: each command finishes before the next | [Concurrency](#/go/concurrency) |
| `TaskList` never prints, so it is easy to test | [Testing and debugging](#/go/testing) |
| early returns on errors, `tags := []string{}` so JSON shows `[]` | [Idioms and good style](#/go/idioms) |

## A closer look: parsing a command

`Add` has to separate the title from tags and the priority. A value-less `switch` checks each word: a tag, a known priority (comma-ok lookup in the map), or part of the title.

```go run
package main

import (
	"fmt"
	"strings"
)

var priorities = map[string]int{"high": 0, "normal": 1, "low": 2}

func splitAdd(words []string) (string, []string, string) {
	var title []string
	tags := []string{}
	priority := "normal"
	for _, w := range words {
		rest := w[1:]
		_, known := priorities[rest]
		switch {
		case strings.HasPrefix(w, "#") && rest != "":
			tags = append(tags, strings.ToLower(rest))
		case strings.HasPrefix(w, "!") && known:
			priority = rest
		default:
			title = append(title, w)
		}
	}
	return strings.Join(title, " "), tags, priority
}

func main() {
	for _, line := range []string{"Buy rice #Home !high", "Pay 100! bill #"} {
		title, tags, prio := splitAdd(strings.Fields(line))
		fmt.Printf("%q %q %q\n", title, tags, prio)
	}
}
```
```output
"Buy rice" ["home"] "high"
"Pay 100! bill #" [] "normal"
```

The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. `cmp.Or` returns the first comparison that is not zero, so each key only matters when the earlier ones tie. Go cannot compare booleans with `<`, so `boolInt` turns them into 0 and 1.

```go run
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type T struct {
	ID, Priority int
	Done         bool
}

func boolInt(b bool) int {
	if b {
		return 1
	}
	return 0
}

func main() {
	tasks := []T{{1, 0, true}, {2, 1, false}, {4, 2, false}, {5, 0, false}}
	slices.SortFunc(tasks, func(a, b T) int {
		return cmp.Or(cmp.Compare(boolInt(a.Done), boolInt(b.Done)), cmp.Compare(a.Priority, b.Priority), cmp.Compare(a.ID, b.ID))
	})
	for _, t := range tasks {
		fmt.Print(t.ID, " ")
	}
	fmt.Println()
}
```
```output
5 2 4 1 
```

## Exercises

1. Add a `rename <id> <new title>` command. Only `run()` and one new `TaskList` method need to change.
2. Add a `due:2026-08-17` word parsed with `time.Parse("2006-01-02", …)`, and show overdue tasks first.
3. On your computer, save the tasks to `tasks.json` with `json.MarshalIndent` and `os.WriteFile` after each change, and load them at start; treat `fs.ErrNotExist` as an empty list (lesson 15).
4. Move `Task` and `TaskList` into a package `tasks` and write a table-driven `tasks_test.go` for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
