---
title: Task Notes in C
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

1. **`Task`** is a plain struct: fixed-size arrays for the title and tags, an index into `PRIORITIES`, and a `done` flag. `print_line` and `print_json` show it.
2. **`TaskList`** holds up to 100 tasks in an array, with `list_add`, `list_index` and `list_sorted`. These never print: they return an error message (or `NULL`) and send results out through pointers.
3. **`run()`** turns one command into output with an `if`/`else if` chain on `strcmp`. It is the only place that knows the command names.
4. **`main()`** reads lines with `fgets`, trims them, splits them into words with `strtok`, prints each command after `>` and turns a returned message into an `error:` line.

Keeping printing out of the task list means you could put a web page or a different interface on top of it without changing it, and you could test it directly (see the exercises below).

## How each part works

The program has the same nine parts in every language. For each part: what it does and how its logic works, then what C brings to it. The whole program is at the bottom of this page, so you can read the code next to the explanation.

### 1. Adding a task: `list_add(list, words, n, &added)`

Reads the words after `add` one at a time and puts each in one of three piles: a word that starts with `#` and has more after it is a tag (stored in lowercase), a word that is `!` followed by a known priority sets the priority, and every other word belongs to the title. If no title words are left it refuses with an error instead of creating an empty task. Otherwise the task gets the next id, the counter goes up, and the task is stored under its id. Ids are never reused, even after `remove`, so a number always means the same task.

**In C:** Everything has a fixed size (`MAX_TASKS`, `MAX_TAGS`, `TEXT_SIZE`), so the function also refuses when the list is full. `snprintf` appends title words without writing past the buffer, `Task t = {.priority = 1}` starts from zeros, and the error comes back as a `const char *` message or `NULL`.

### 2. Finding a task by its id: `list_index(list, text)`

Turns what the user typed after `done`, `undo` or `remove` into a task. A leading `#` is allowed (`done #3`), the rest must be digits, and the id must exist. Every other case becomes the same error, `no task …`, so the commands that use it do not each repeat these checks.

**In C:** `strtol(text, &end, 10)` converts the digits and `end` shows where it stopped, so `*end != '\0'` catches extra characters. A loop then searches the array; `-1` means "no task".

### 3. Showing a task as a row: `print_line(const Task *t)`

Turns one task into the row that `list` and `find` print, such as `  1 [ ] ! Buy rice and eggs  #home`. The id is padded to three characters so the columns line up, the box is `[x]` for a finished task and `[ ]` otherwise, the mark is `!` for high, a space for normal and `.` for low priority, and the tags follow after two spaces, each with its `#` put back.

**In C:** C has no string type to build, so the row is printed straight away with `printf("%3d %s %s %s", ...)` and a loop for the tags.

### 4. The display order: `list_sorted(list, out) and by_display_order`

Returns the tasks with a three-part key: unfinished before finished, then high, normal, low, then by id, which is also the order in which they were added. Each part only decides when all the parts before it are equal. `list`, `find` and `export` all use this one order, so the program never shows the same tasks in two different orders.

**In C:** `qsort` sorts an array of pointers with a comparison function that returns negative, zero or positive, checking `done`, then the priority index, then the id.

### 5. Searching: `find in run()`

Lowercases the search word once, then keeps every task, in display order, whose lowercased title contains the word or whose tags include it exactly. So `find rice` matches "Buy rice and eggs" and `find home` matches the tag `#home`, but `find hom` does not match the tag.

**In C:** The title is copied and lowercased, then `strstr` looks for the word inside it, and `has_tag` compares each tag with `strcmp`.

### 6. Statistics: `stats in run()`

Counts all tasks and the finished ones and rounds the percentage to a whole number (half rounds up, so 1 of 8 is 13%). Then it counts how often each tag appears and lists the tags from most to least used, with ties in alphabetical order, so the output is the same every time.

**In C:** `(100 * done + total / 2) / total` rounds with whole numbers. With no map in the standard library, the tag counts are an array of `{tag, count}` found by a linear search, then sorted with `qsort` and `by_count_then_name`.

### 7. Exporting as JSON: `print_json and print_quoted`

Writes each task, in display order, as one line of JSON: an object with `id`, `title`, `priority`, `tags` and `done`. Quotes and backslashes inside the text must be escaped (`\"` and `\\`), otherwise a title such as `Say "hi"` would end the string early and break the JSON.

**In C:** The JSON is printed piece by piece; `print_quoted` walks the characters and prints a `\` before every `"` or `\`.

### 8. Carrying out one command: `run(list, command, args, n, buf, size)`

The dispatcher. It looks at the command word, checks that commands which need an argument got one (`usage: done <id>`), calls the matching method and turns the result into the lines to print, including the messages for an empty result such as `(no tasks)`. It is the only part that knows the command names, so adding a command means changing only this part.

**In C:** A chain of `strcmp` checks, since C cannot `switch` on strings. `remove` closes the gap in the array with `memmove`.

### 9. The main loop: `main(void)`

Reads a line, trims it, and skips it if it is empty or starts with `//`. Otherwise it prints the line after `> ` so the output reads like a transcript, splits it on whitespace into the command (lowercased) and its arguments, and runs it. A task error becomes an `error:` line and the loop goes on with the next line. When the input ends it prints `bye`.

**In C:** `fgets` reads into a fixed buffer, `line[strcspn(line, "\r\n")] = '\0'` cuts off the line ending, and `strtok` splits the words in place.

## Where each lesson appears

| In the code | Lesson |
| --- | --- |
| `printf`, the block comment at the top | [Introduction and your first program](#/c/intro) |
| the `enum` of limits and the `PRIORITIES`, `MARKS` and `HELP` tables | [Variables, values and types](#/c/variables) |
| the rounded percentage `(100 * done + total / 2) / total`, `\|\|` in `find` | [Operators and expressions](#/c/operators) |
| `snprintf` for building titles and messages, `strcmp`, `strstr`, `tolower` | [Strings and text](#/c/strings) |
| `fgets` until `NULL` in `main()` | [Input and output](#/c/input-output) |
| the `else if` chain in `run()`, the ternaries in `print_line` | [Conditions and decisions](#/c/conditionals) |
| `for` loops over words, tags and tasks | [Loops and repetition](#/c/loops) |
| small `static` helper functions such as `lower` and `has_tag` | [Functions](#/c/functions) |
| the fixed array of tasks, `memmove` to remove one | [Lists, arrays and tuples](#/c/collections) |
| `TagCount` records counted with a linear search | [Maps, dictionaries and sets](#/c/maps-sets) |
| the `Task` and `TaskList` structs and designated initialisers | [Classes, structs and objects](#/c/oop) |
| `qsort` with the comparison functions `by_display_order` and `by_count_then_name` | [Interfaces and generics](#/c/interfaces) |
| functions that return an error message or `NULL`, out-parameters like `Task **added` | [Errors and exceptions](#/c/errors) |
| `#include` of `<stdio.h>`, `<string.h>`, `<ctype.h>` and friends; `static` keeps helpers private | [Modules and packages](#/c/modules) |
| hand-written JSON with escaping in `print_quoted` | [Files and data formats](#/c/files) |
| `list_sorted` fills an array of pointers that `list`, `find` and `export` then filter | [Functional programming](#/c/functional) |
| arrays of `Task *` point into the list without copying tasks | [Memory, references and copying](#/c/memory) |
| one thread: each command finishes before the next | [Concurrency and async](#/c/concurrency) |
| `TaskList` functions never print, so they are easy to test | [Testing and debugging](#/c/testing) |
| `const` tables, `size_t`, `snprintf` with the buffer size everywhere | [Idioms and style](#/c/idioms) |

## A closer look: parsing a command

`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by something is a tag, a `!` followed by a known priority sets it, and anything else is appended to the title with `snprintf`, which never overflows the fixed-size title.

```c run
#include <stdio.h>
#include <string.h>

static const char *const PRIORITIES[] = {"high", "normal", "low"};

void split_add(char **words, int n) {
    char title[128] = "";
    const char *priority = "normal";
    printf("tags:");
    for (int i = 0; i < n; i++) {
        const char *w = words[i];
        int known = 0;
        for (int p = 0; p < 3; p++) {
            known |= w[0] == '!' && strcmp(w + 1, PRIORITIES[p]) == 0;
        }
        if (w[0] == '#' && w[1] != '\0') {
            printf(" %s", w + 1);
        } else if (known) {
            priority = w + 1;
        } else {
            size_t used = strlen(title);
            snprintf(title + used, sizeof title - used, "%s%s", used ? " " : "", w);
        }
    }
    printf(" | title: \"%s\" | priority: %s\n", title, priority);
}

int main(void) {
    char *a[] = {"Buy", "rice", "#home", "!high"};
    char *b[] = {"Pay", "100!", "bill", "#"};
    split_add(a, 4);
    split_add(b, 4);
    return 0;
}
```
```output
tags: home | title: "Buy rice" | priority: high
tags: | title: "Pay 100! bill #" | priority: normal
```

The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. `snprintf(title + used, sizeof title - used, …)` appends at the current end and passes the space that is left.

## A closer look: the sort order

`list` shows unfinished tasks first, then high before normal before low, then oldest first. `qsort` takes a comparison function that decides the order of two tasks: each rule only matters when the earlier ones tie.

```c run
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int id, done, priority; /* priority: 0 high, 1 normal, 2 low */
} T;

int by_display_order(const void *a, const void *b) {
    const T *x = a, *y = b;
    if (x->done != y->done) return x->done - y->done;
    if (x->priority != y->priority) return x->priority - y->priority;
    return x->id - y->id;
}

int main(void) {
    T tasks[] = {{1, 1, 0}, {2, 0, 1}, {4, 0, 2}, {5, 0, 0}};
    qsort(tasks, 4, sizeof tasks[0], by_display_order);
    for (int i = 0; i < 4; i++) {
        printf("%d ", tasks[i].id);
    }
    printf("\n");
    return 0;
}
```
```output
5 2 4 1 
```

## Exercises

1. Add a `rename <id> <new title>` command. Reuse `list_index`, and build the new title with `snprintf` the same way `list_add` does.
2. Replace the fixed array of 100 tasks with a heap array that grows with `realloc` (lesson 9), and free it at the end.
3. Save the tasks to `tasks.txt` after each change, one task per line, and load them at start; treat a missing file as an empty list (lesson 15).
4. Move the task list into `tasks.h` and `tasks.c`, keep the helpers `static`, and write a test file with a `CHECK` macro for adding, finishing and removing a missing id (lessons 14 and 19).

The complete program is below. Its input is already filled in; change the commands and run it again.
