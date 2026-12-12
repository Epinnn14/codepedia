---
title: Task Notes in PHP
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

1. **`Task`** is a class with readonly properties (only `done` can change) and two methods, `line()` and `json()`, that show it. **`Priority`** is a backed enum that knows its mark and its sort rank.
2. **`TaskList`** owns a private array of tasks keyed by id: adding, finding, removing, sorting and counting. It never prints; when something is wrong it throws a `TaskError`.
3. **`run()`** turns one command into the lines to print. It is the only place that knows the command names.
4. **The main loop** at the bottom reads lines with `fgets(STDIN)`, prints each command after `>`, and catches `TaskError` to print an `error:` line.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `echo`, the `//` comment block at the top, `declare(strict_types=1)` | [Introduction and your first program](#/php/intro) |
| the `HELP` constant, typed properties, `$nextId` | [Variables and types](#/php/variables) |
| `intdiv` for the rounded percentage, `===`, `<=>`, `??` and `||` | [Operators and expressions](#/php/operators) |
| `sprintf("%3d …")`, `substr`, `strtolower`, `str_contains`, `str_starts_with` | [Strings and text](#/php/strings) |
| `fgets(STDIN)` until `false`, `preg_split` into words, `ctype_digit` for ids | [Input and output](#/php/input-output) |
| the `switch` in `run()`, `match` in the enum methods | [Conditionals](#/php/conditionals) |
| `foreach` over words, tags and output lines | [Loops](#/php/loops) |
| typed functions `run` and `show`, default-free parameters, `throw` as an expression with `??` | [Functions](#/php/functions) |
| lists of words and tags, `array_values`, `array_shift`, `array_map` | [Arrays as lists](#/php/collections) |
| the array of tasks keyed by id and the `$counts` map of tags | [Associative arrays and sets](#/php/maps-sets) |
| the `Task` and `TaskList` classes with constructor promotion and private members | [Classes and objects](#/php/oop) |
| the `Priority` enum with methods, `Priority::tryFrom` | [Interfaces, abstract classes and traits](#/php/interfaces) |
| the custom `TaskError`, one `try`/`catch` in the main loop | [Errors and exceptions](#/php/errors) |
| one file with classes, an enum and functions; PHPDoc types such as `list<Task>` | [Namespaces, files and Composer](#/php/modules) |
| `json_encode` for the export lines | [Files and paths](#/php/files) |
| `array_filter`, `array_map`, `usort` with `<=>` on arrays, `uksort` | [Functional programming](#/php/functional) |
| `sorted()` returns the same `Task` objects, so `done` changes the stored task | [Memory, references and copying](#/php/memory) |
| one process, one command at a time; a web version would keep tasks in a database | [Concurrency](#/php/concurrency) |
| `TaskList` never prints, so it is easy to test with PHPUnit | [Testing and debugging](#/php/testing) |
| `final` classes, `readonly` properties, enums instead of magic strings | [Idioms and style](#/php/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. `Priority::tryFrom` returns `null` for an unknown priority, so `!soon` stays in the title.

```php run
<?php
enum Priority: string
{
    case High = 'high';
    case Normal = 'normal';
    case Low = 'low';
}

function splitAdd(string $line): array
{
    $title = [];
    $tags = [];
    $priority = Priority::Normal;
    foreach (preg_split('/\s+/', trim($line)) as $w) {
        $rest = substr($w, 1);
        if ($w[0] === '#' && $rest !== '') {
            $tags[] = $rest;
        } elseif ($w[0] === '!' && ($p = Priority::tryFrom($rest)) !== null) {
            $priority = $p;
        } else {
            $title[] = $w;
        }
    }
    return [implode(' ', $title), $tags, $priority];
}

foreach (["Buy rice #home !high", "Pay 100! bill # !soon"] as $line) {
    [$title, $tags, $priority] = splitAdd($line);
    echo "\"$title\" tags=", count($tags), " priority={$priority->value}\n";
}
```
```output
"Buy rice" tags=1 priority=high
"Pay 100! bill # !soon" tags=0 priority=normal
```

The second line shows the edge cases: `100!` and `!soon` are not priorities and a lone `#` is not a tag, so all three stay in the title. Array destructuring unpacks the three results in one line.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. Comparing two arrays with `<=>` goes element by element, so `[done, rank, id]` expresses all three rules in one `usort` callback.

```php run
<?php
$tasks = [
    ['id' => 1, 'done' => true, 'rank' => 0],
    ['id' => 2, 'done' => false, 'rank' => 1],
    ['id' => 4, 'done' => false, 'rank' => 2],
    ['id' => 5, 'done' => false, 'rank' => 0],
];
usort($tasks, fn($a, $b) => [$a['done'], $a['rank'], $a['id']] <=> [$b['done'], $b['rank'], $b['id']]);
echo implode(' ', array_column($tasks, 'id')), "\n";
```
```output
5 2 4 1
```

## Exercises

1. Add a `rename <id> <new title>` command. Reuse `get`, and decide whether an empty new title should throw a `TaskError`.
2. Make `Task` a `readonly class` and have `done` return a new task built with the new state (lessons 11 and 20).
3. Save the tasks to `tasks.json` after each change and load them at start, using `flock` so two terminals cannot overwrite each other; treat a missing file as an empty list (lessons 15 and 18).
4. Move the classes into `src/` with the namespace `App\Tasks`, set up Composer autoloading, and write PHPUnit tests for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
