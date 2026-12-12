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

## How each part works

The program has the same nine parts in every language. For each part: what it does and how its logic works, then what Ruby brings to it. The whole program is at the bottom of this page, so you can read the code next to the explanation.

### 1. Adding a task: `TaskList#add(words)`

Reads the words after `add` one at a time and puts each in one of three piles: a word that starts with `#` and has more after it is a tag (stored in lowercase), a word that is `!` followed by a known priority sets the priority, and every other word belongs to the title. If no title words are left it refuses with an error instead of creating an empty task. Otherwise the task gets the next id, the counter goes up, and the task is stored under its id. Ids are never reused, even after `remove`, so a number always means the same task.

**In Ruby:** `w[1..]` takes everything after the first character, `if`/`elsif` picks the pile, `raise TaskError, "..." if title.empty?` refuses an empty title, and `Task.new(id:, title:, priority:, tags:)` uses keyword arguments.

### 2. Finding a task by its id: `TaskList#get(text)`

Turns what the user typed after `done`, `undo` or `remove` into a task. A leading `#` is allowed (`done #3`), the rest must be digits, and the id must exist. Every other case becomes the same error, `no task …`, so the commands that use it do not each repeat these checks.

**In Ruby:** `digits.match?(/\A\d+\z/) && @tasks[digits.to_i]` gives the task or a false value, and `task || raise(TaskError, ...)` turns every failure into the same error.

### 3. Showing a task as a row: `Task#line`

Turns one task into the row that `list` and `find` print, such as `  1 [ ] ! Buy rice and eggs  #home`. The id is padded to three characters so the columns line up, the box is `[x]` for a finished task and `[ ]` otherwise, the mark is `!` for high, a space for normal and `.` for low priority, and the tags follow after two spaces, each with its `#` put back.

**In Ruby:** `format("%3d %s %s %s%s", ...)` lays out the row and `tags.map { |t| "##{t}" }.join(" ")` builds the tags.

### 4. The display order: `TaskList#sorted`

Returns the tasks with a three-part key: unfinished before finished, then high, normal, low, then by id, which is also the order in which they were added. Each part only decides when all the parts before it are equal. `list`, `find` and `export` all use this one order, so the program never shows the same tasks in two different orders.

**In Ruby:** `sort_by { |t| [t.done ? 1 : 0, PRIORITIES[t.priority], t.id] }`: arrays compare item by item, and `done ? 1 : 0` is needed because `true` and `false` cannot be compared.

### 5. Searching: `find in run`

Lowercases the search word once, then keeps every task, in display order, whose lowercased title contains the word or whose tags include it exactly. So `find rice` matches "Buy rice and eggs" and `find home` matches the tag `#home`, but `find hom` does not match the tag.

**In Ruby:** `select { |t| t.title.downcase.include?(word) || t.tag?(word) }`; methods ending in `?` return true or false by convention.

### 6. Statistics: `TaskList#stats`

Counts all tasks and the finished ones and rounds the percentage to a whole number (half rounds up, so 1 of 8 is 13%). Then it counts how often each tag appears and lists the tags from most to least used, with ties in alphabetical order, so the output is the same every time.

**In Ruby:** `(100 * done + total / 2) / total` rounds with whole numbers, `flat_map(&:tags).tally` counts the tags in one call, and `sort_by { |tag, n| [-n, tag] }` orders them.

### 7. Exporting as JSON: `Task#json`

Writes each task, in display order, as one line of JSON: an object with `id`, `title`, `priority`, `tags` and `done`. Quotes and backslashes inside the text must be escaped (`\"` and `\\`), otherwise a title such as `Say "hi"` would end the string early and break the JSON.

**In Ruby:** `JSON.generate({ id:, title:, priority:, tags:, done: })`: the shorthand `id:` means `id: id`, and the `json` library escapes the text.

### 8. Carrying out one command: `run(tasks, command, args)`

The dispatcher. It looks at the command word, checks that commands which need an argument got one (`usage: done <id>`), calls the matching method and turns the result into the lines to print, including the messages for an empty result such as `(no tasks)`. It is the only part that knows the command names, so adding a command means changing only this part.

**In Ruby:** A `case`/`when` on the command; every branch is an expression, so its last line is the value `run` returns.

### 9. The main loop: `the loop at the bottom`

Reads a line, trims it, and skips it if it is empty or starts with `//`. Otherwise it prints the line after `> ` so the output reads like a transcript, splits it on whitespace into the command (lowercased) and its arguments, and runs it. A task error becomes an `error:` line and the loop goes on with the next line. When the input ends it prints `bye`.

**In Ruby:** `$stdin.each_line` reads line by line, `command, *args = line.split` unpacks the words, and `rescue TaskError => e` prints the error line.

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
