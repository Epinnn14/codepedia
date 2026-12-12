---
title: Task Notes in Ruby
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

1. **`Task`** is a class with readers for its fields (only `done` has a writer) and two methods, `line` and `json`, that show it.
2. **`TaskList`** owns a private hash of tasks keyed by id: adding, finding, removing, sorting and counting. It never prints; when something is wrong it raises a `TaskError`.
3. **`run`** turns one command into the lines to print. It is the only place that knows the command names.
4. **The main loop** at the bottom reads lines with `$stdin.each_line`, prints each command after `>`, and rescues `TaskError` to print an `error:` line.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `puts`, the `#` comment block at the top, `# frozen_string_literal: true` | [Introduction and your first program](#/ruby/intro) |
| frozen constants `PRIORITIES`, `MARKS` and `HELP`, instance variables | [Variables and types](#/ruby/variables) |
| the rounded percentage in `stats`, `||` and `&&` in the filters | [Operators and expressions](#/ruby/operators) |
| `format("%3d …")`, `start_with?`, `delete_prefix`, `downcase`, ranges like `w[1..]` | [Strings and text](#/ruby/strings) |
| `$stdin.each_line`, `split`, a regex check for ids | [Input and output](#/ruby/input-output) |
| the `case` in `run`, `if`/`elsif` in `add`, ternaries in `line` | [Conditionals](#/ruby/conditionals) |
| `each` over words, `map` over tasks, `next` in the main loop | [Loops and iterators](#/ruby/loops) |
| methods `run` and `show`, endless methods, keyword arguments for `Task.new` | [Methods and blocks](#/ruby/functions) |
| arrays of words, tags and output lines, `command, *args = line.split` | [Arrays](#/ruby/collections) |
| the hash of tasks keyed by id and `tally` for tag counts | [Hashes and sets](#/ruby/maps-sets) |
| the `Task` and `TaskList` classes, `attr_reader` and `attr_accessor` | [Classes and objects](#/ruby/oop) |
| duck typing: `show` works with anything that has `line` | [Modules, mixins and duck typing](#/ruby/interfaces) |
| the custom `TaskError`, `raise` inside `||`, one `rescue` in the main loop | [Errors and exceptions](#/ruby/errors) |
| `require "json"` from the standard library | [Files, modules and gems](#/ruby/modules) |
| `JSON.generate` for the export lines, with shorthand hash keys `{ id:, title: }` | [Files and paths](#/ruby/files) |
| `select`, `map`, `sort_by` with an array key, `count`, `flat_map`, `tally` | [Blocks, procs and Enumerable](#/ruby/functional) |
| `sorted` returns the same `Task` objects, so `done` changes the stored task | [Memory, references and copying](#/ruby/memory) |
| one thread: each command finishes before the next | [Concurrency](#/ruby/concurrency) |
| `TaskList` never prints, so it is easy to test with Minitest or RSpec | [Testing and debugging](#/ruby/testing) |
| frozen constants, predicate `tag?`, guard clauses, Enumerable instead of index loops | [Idioms and style](#/ruby/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. Three results come back as an array and are unpacked in one line.

```ruby run
PRIORITIES = %w[high normal low].freeze

def split_add(line)
  title = []
  tags = []
  priority = "normal"
  line.split.each do |w|
    rest = w[1..]
    if w.start_with?("#") && !rest.empty?
      tags << rest
    elsif w.start_with?("!") && PRIORITIES.include?(rest)
      priority = rest
    else
      title << w
    end
  end
  [title.join(" "), tags, priority]
end

["Buy rice #home !high", "Pay 100! bill # !soon"].each do |line|
  title, tags, priority = split_add(line)
  puts "#{title.inspect} tags=#{tags.size} priority=#{priority}"
end
```
```output
"Buy rice" tags=1 priority=high
"Pay 100! bill # !soon" tags=0 priority=normal
```

The second line shows the edge cases: `100!` and `!soon` are not priorities and a lone `#` is not a tag, so all three stay in the title.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. `sort_by` with an array key compares element by element, so `[done ? 1 : 0, rank, id]` expresses all three rules at once.

```ruby run
T = Data.define(:id, :done, :rank)
tasks = [T.new(1, true, 0), T.new(2, false, 1), T.new(4, false, 2), T.new(5, false, 0)]
p tasks.sort_by { |t| [t.done ? 1 : 0, t.rank, t.id] }.map(&:id)
```
```output
[5, 2, 4, 1]
```

`true` and `false` cannot be compared with `<=>`, so `done ? 1 : 0` turns the flag into a number first.

## Exercises

1. Add a `rename <id> <new title>` command. Reuse `get`, and decide whether an empty new title should raise a `TaskError`.
2. Turn `Task` into a `Data` value and make `done` return a copy made with `with` (lessons 11 and 20).
3. Save the tasks to `tasks.json` after each change and load them at start; treat a missing file as an empty list (lesson 15).
4. Move `Task` and `TaskList` into `lib/task_list.rb`, load it with `require_relative`, and write Minitest or RSpec tests for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
