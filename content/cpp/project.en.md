---
title: Task Notes in C++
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

1. **`Task`** is a struct with default member values and two const methods, `line()` and `json()`, that show it.
2. **`TaskList`** is a class owning a private `std::map<int, Task>`: adding, finding, removing, sorting and counting. It never prints; `add` returns a `std::variant` of the new task or an `Error`.
3. **`run()`** turns one command into a `Result`, which is either the lines to print or an `Error`. It is the only place that knows the command names.
4. **`main()`** reads lines with `std::getline`, splits them with `std::istringstream`, prints each command after `>` and turns an `Error` into an `error:` line.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `std::cout`, the `//` comment block at the top | [Introduction and your first program](#/cpp/intro) |
| `constexpr std::array` tables `PRIORITIES`, `MARKS` and `HELP` | [Variables, values and types](#/cpp/variables) |
| the rounded percentage in `stats()`, `&&` and `\|\|` in the find filter | [Operators and expressions](#/cpp/operators) |
| `std::format("{:>3} …")`, `starts_with`, `substr`, `std::string_view` | [Strings and text](#/cpp/strings) |
| `std::getline` in `main()`, `std::from_chars` for ids | [Input and output](#/cpp/input-output) |
| the `if` chain in `run()`, ternaries in `line()` | [Conditions and decisions](#/cpp/conditionals) |
| range-for over words, tags and tasks | [Loops and repetition](#/cpp/loops) |
| free functions `run`, `show`, `lower`, `quote` | [Functions](#/cpp/functions) |
| `std::vector<std::string>` of words, `std::erase_if` | [Lists, arrays and tuples](#/cpp/collections) |
| `std::map<int, Task>` of tasks and `std::map<std::string, int>` of tag counts | [Maps, dictionaries and sets](#/cpp/maps-sets) |
| the `Task` struct and the `TaskList` class with private members | [Classes, structs and objects](#/cpp/oop) |
| `std::ranges::sort` with a projection, `std::variant` for "task or error" | [Interfaces and generics](#/cpp/interfaces) |
| `Error` values instead of exceptions, `std::get_if` to check them | [Errors and exceptions](#/cpp/errors) |
| standard headers and an anonymous namespace for everything but `main` | [Modules and packages](#/cpp/modules) |
| hand-written JSON with escaping in `quote()` and a raw string literal | [Files and data formats](#/cpp/files) |
| lambdas in `std::erase_if`, `count_if` and the sort projection | [Functional programming](#/cpp/functional) |
| `sorted()` returns pointers into the map, so tasks are never copied | [Memory, references and copying](#/cpp/memory) |
| one thread: each command finishes before the next | [Concurrency and async](#/cpp/concurrency) |
| `TaskList` never prints, so it is easy to test | [Testing and debugging](#/cpp/testing) |
| `const` methods, `constexpr` tables, structured bindings, no raw `new` | [Idioms and style](#/cpp/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. A small struct carries the three results.

```cpp run
#include <algorithm>
#include <array>
#include <iostream>
#include <sstream>
#include <string>
#include <string_view>
#include <vector>

constexpr std::array<std::string_view, 3> PRIORITIES = {"high", "normal", "low"};

struct Parsed {
    std::string title;
    std::vector<std::string> tags;
    std::string_view priority = "normal";
};

Parsed split_add(const std::string& line) {
    Parsed p;
    std::istringstream words(line);
    for (std::string w; words >> w;) {
        std::string rest = w.substr(1);
        if (w[0] == '#' && !rest.empty()) {
            p.tags.push_back(rest);
        } else if (w[0] == '!' && std::ranges::find(PRIORITIES, rest) != PRIORITIES.end()) {
            p.priority = *std::ranges::find(PRIORITIES, rest);
        } else {
            p.title += (p.title.empty() ? "" : " ") + w;
        }
    }
    return p;
}

int main() {
    for (auto line : {"Buy rice #home !high", "Pay 100! bill #"}) {
        auto [title, tags, priority] = split_add(line);
        std::cout << '"' << title << "\" tags=" << tags.size() << " priority=" << priority << '\n';
    }
}
```
```output
"Buy rice" tags=1 priority=high
"Pay 100! bill #" tags=0 priority=normal
```

The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. Structured bindings unpack the returned struct in one line.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. `std::tuple` compares element by element, so a projection that returns `(done, priority, id)` expresses all three rules in one sort.

```cpp run
#include <algorithm>
#include <iostream>
#include <tuple>
#include <vector>

struct T {
    int id;
    bool done;
    int priority; // 0 high, 1 normal, 2 low
};

int main() {
    std::vector<T> tasks = {{1, true, 0}, {2, false, 1}, {4, false, 2}, {5, false, 0}};
    std::ranges::sort(tasks, {}, [](const T& t) { return std::tuple(t.done, t.priority, t.id); });
    for (const auto& t : tasks) {
        std::cout << t.id << ' ';
    }
    std::cout << '\n';
}
```
```output
5 2 4 1 
```

## Exercises

1. Add a `rename <id> <new title>` command. Reuse `get`, and decide whether an empty new title should be an `Error`.
2. Replace the priority index with an `enum class Priority { High, Normal, Low }` and use it directly in the sort projection (lessons 6 and 11).
3. Save the tasks to `tasks.json` with nlohmann/json after each change and load them at start; treat a missing file as an empty list (lesson 15).
4. Move `Task` and `TaskList` into `tasks.hpp` and `tasks.cpp`, build with CMake, and write GoogleTest tests for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
