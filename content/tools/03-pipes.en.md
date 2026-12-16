---
title: Pipes and text tools
minutes: 30
summary: Standard input, output and error, redirecting with > and >>, joining small programs with pipes, and the text tools grep, sort, uniq, wc and cut for answering questions about data and logs.
---

## Three streams

Every program gets three **streams**: it reads **standard input** (stdin, the keyboard by default), writes results to **standard output** (stdout) and writes problems to **standard error** (stderr). Both outputs go to the screen unless you send them elsewhere.

<!-- diagram: shell-pipe -->

## Redirecting output to a file

```bash
grep ERROR server.log > errors.txt     # > : write stdout into a file (replacing it)
grep WARN server.log >> errors.txt     # >> : add to the end instead
python3 app.py 2> problems.txt         # 2> : stderr into a file
python3 app.py > out.txt 2>&1          # both into one file
```

`>` silently replaces the file's content, so use `>>` when you mean to add.

## Pipes: one program's output is the next one's input

The **pipe** `|` connects the stdout of one command to the stdin of the next. Small tools that each do one thing well combine into answers:

```bash
cat sales.csv | grep Jakarta | wc -l
```

This reads the file, keeps the lines that mention Jakarta, and counts them. The tools you will use most:

| Tool | Does |
| --- | --- |
| `grep word` | keeps lines that contain word (`-i` ignore case, `-v` the other lines, `-c` count) |
| `sort` | sorts lines (`-n` as numbers, `-r` reversed) |
| `uniq` | merges repeated neighbouring lines (`-c` with a count); sort first |
| `wc -l` | counts lines |
| `cut -d, -f2` | keeps field 2 of each line, fields split by `,` |
| `head`, `tail` | the first or last lines |

## Questions about data

How many sales per city? Take the city column, sort so equal cities are neighbours, then count them:

```bash
cut -d, -f2 sales.csv | sort | uniq -c
```

Which errors happen most in the log? `grep ERROR server.log | sort | uniq -c | sort -rn | head` is a pattern you will use for years. Try these in the practice terminal; the files are in `project/data`:

<!-- diagram: shell-sim-pipes -->

## The same in Python

A pipe is "read lines, transform, write lines", and Python can do the same when a task grows beyond one line. Here the sales are a string instead of a file:

```python run
sales = """date,city,product,qty
2025-07-01,Bandung,coffee,3
2025-07-01,Jakarta,tea,5
2025-07-02,Jakarta,coffee,2
2025-07-02,Surabaya,chips,7"""

from collections import Counter
cities = [line.split(",")[1] for line in sales.splitlines()[1:]]
for city, n in sorted(Counter(cities).items()):
    print(f"{n:7} {city}")
```
```output
      1 Bandung
      2 Jakarta
      1 Surabaya
```

Use the shell for quick questions and one-off clean-ups; write a script when you will run it again or it needs real logic.

<!-- quiz -->
1. What does `|` do in `grep ERROR server.log | wc -l`?
   - [x] Sends the output of grep as the input of wc
   - [ ] Runs both commands at the same time on the file
   - [ ] Saves the output to a file
   > The pipe connects stdout of the left command to stdin of the right one.
2. What is the difference between `>` and `>>`?
   - [ ] None
   - [x] `>` replaces the file's content; `>>` adds to the end
   - [ ] `>>` writes errors
   > Mixing them up is a classic way to lose a file's content.
3. Why is `sort` used before `uniq -c`?
   - [x] uniq only merges repeated lines that are next to each other
   - [ ] uniq needs numbers
   - [ ] sort removes duplicates
   > Sorting puts equal lines together, so uniq can count them.
4. Where do error messages go by default?
   - [ ] Into stdout
   - [x] Into stderr, which is shown on the screen even when stdout is redirected
   - [ ] Into a log file
   > That is why `> out.txt` still shows errors; `2>` redirects them.
<!-- /quiz -->
