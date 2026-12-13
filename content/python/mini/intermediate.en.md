---
title: Mini project: a gradebook
---

A complete program that uses what the Intermediate chapters teach: lists, maps, classes or structs, and errors. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Gradebook

Keep the scores of a class and answer commands, one per line (empty lines are ignored).

**Commands.**

- `add <name> <score>` adds a score from 0 to 100 to a student, creating the student the first time. It prints nothing.
- `remove <name>` removes a student and prints `removed <name>`.
- `top <k>` prints `top: ` and the names of the first k students in the ranking, joined by `, `.
- `report` prints one line per student, in ranking order: `<name> avg <average> best <highest score> n <number of scores>`.

After the last command print `students <how many>`.

**Ranking.** Highest average first; equal averages in alphabetical order of name.

**Average.** One decimal, rounded half up, with whole numbers only: compute `a10 = (sum * 10 + n / 2) / n` with integer division, then print `a10 / 10`, a dot and `a10 % 10`. Scores 1, 2 and 2 give `1.7`.

**Errors** print one line, and the program carries on with the next command:

- `error: bad score <x>` when the score is not a whole number from 0 to 100,
- `error: no student <name>` when `remove` names an unknown student,
- `error: bad number <k>` when k is not a whole number of at least 1,
- `error: usage: add <name> <score>` (or `usage: remove <name>`, `usage: top <k>`) when a command has the wrong number of words,
- `error: unknown command <word>` for anything else.

`top` and `report` print `(no students)` when the gradebook is empty.

Build it from three parts: a student type (name, scores, average, report line), a gradebook type that keeps the students in a map, and a `run` function that carries out one command and returns the lines to print. Report problems as errors (exceptions, or error values in Go, Rust, C and C++) and print them in one place, the main loop.

```python starter
import sys


class GradeError(Exception):
    """A problem with a command, printed as an "error:" line."""


class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def average10(self):
        """Ten times the average, rounded half up: 85.5 is 855."""
        # your code here
        return 0

    def line(self):
        # your code here
        return self.name


class Gradebook:
    def __init__(self):
        self.students = {}

    def add(self, name, text):
        # your code here
        pass

    def remove(self, name):
        # your code here
        pass

    def ranking(self):
        # your code here
        return []


def run(book, words):
    """Carries out one command and returns the lines to print."""
    # your code here
    return []


def main():
    book = Gradebook()
    for raw in sys.stdin.read().splitlines():
        words = raw.split()
        if not words:
            continue
        try:
            for out in run(book, words):
                print(out)
        except GradeError as e:
            print(f"error: {e}")
    print(f"students {len(book.students)}")


main()
```

```python solution
import sys


class GradeError(Exception):
    """A problem with a command, printed as an "error:" line."""


class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def average10(self):
        """Ten times the average, rounded half up: 85.5 is 855."""
        n = len(self.scores)
        return (sum(self.scores) * 10 + n // 2) // n

    def line(self):
        a = self.average10()
        return f"{self.name} avg {a // 10}.{a % 10} best {max(self.scores)} n {len(self.scores)}"


class Gradebook:
    def __init__(self):
        self.students = {}

    def add(self, name, text):
        if not text.isdigit() or int(text) > 100:
            raise GradeError(f"bad score {text}")
        self.students.setdefault(name, Student(name)).scores.append(int(text))

    def remove(self, name):
        if name not in self.students:
            raise GradeError(f"no student {name}")
        del self.students[name]

    def ranking(self):
        return sorted(self.students.values(), key=lambda s: (-s.average10(), s.name))


def run(book, words):
    """Carries out one command and returns the lines to print."""
    command, args = words[0], words[1:]
    if command == "add":
        if len(args) != 2:
            raise GradeError("usage: add <name> <score>")
        book.add(*args)
        return []
    if command == "remove":
        if len(args) != 1:
            raise GradeError("usage: remove <name>")
        book.remove(args[0])
        return [f"removed {args[0]}"]
    if command == "top":
        if len(args) != 1:
            raise GradeError("usage: top <k>")
        if not args[0].isdigit() or int(args[0]) < 1:
            raise GradeError(f"bad number {args[0]}")
        names = [s.name for s in book.ranking()[: int(args[0])]]
        return [f"top: {', '.join(names)}"] if names else ["(no students)"]
    if command == "report":
        return [s.line() for s in book.ranking()] or ["(no students)"]
    raise GradeError(f"unknown command {command}")


def main():
    book = Gradebook()
    for raw in sys.stdin.read().splitlines():
        words = raw.split()
        if not words:
            continue
        try:
            for out in run(book, words):
                print(out)
        except GradeError as e:
            print(f"error: {e}")
    print(f"students {len(book.students)}")


main()
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Theory.** Each part has one job. A student knows its own scores and how to describe itself, so the rounding rule for the average lives in exactly one method. The gradebook owns the map from name to student: adding finds or creates the student, removing checks the name exists, and the ranking is a sort with two keys (average descending, then name ascending). `run` is the only part that knows the command words, and it never prints errors itself: it reports them, and the main loop turns every one into an `error:` line. That is why one bad command never stops the program.

**Practice.** Check the number of words before using them, and check that a score contains only digits before converting it, so `abc` or `-5` become a clean error instead of a crash. Keep the average as the whole number `a10` until the moment you print it; dividing with decimals and formatting afterwards rounds differently in different languages. For the ranking, sort by the negative average (or compare the averages the other way round) and then by name.
<!-- /task -->
