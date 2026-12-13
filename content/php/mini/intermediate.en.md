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

```php starter
<?php
declare(strict_types=1);

final class GradeError extends RuntimeException {}

final class Student
{
    /** @var list<int> */
    public array $scores = [];

    public function __construct(public readonly string $name) {}

    /** Ten times the average, rounded half up: 85.5 is 855. */
    public function average10(): int
    {
        // your code here
        return 0;
    }

    public function line(): string
    {
        // your code here
        return $this->name;
    }
}

final class Gradebook
{
    /** @var array<string, Student> */
    public array $students = [];

    public function add(string $name, string $text): void
    {
        // your code here
    }

    public function remove(string $name): void
    {
        // your code here
    }

    /** @return list<Student> */
    public function ranking(): array
    {
        // your code here
        return [];
    }
}

/** Carries out one command and returns the lines to print. */
function run(Gradebook $book, array $words): array
{
    // your code here
    return [];
}

$book = new Gradebook();
while (($raw = fgets(STDIN)) !== false) {
    $words = preg_split('/\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if ($words === []) {
        continue;
    }
    try {
        foreach (run($book, $words) as $line) {
            echo $line, "\n";
        }
    } catch (GradeError $e) {
        echo 'error: ', $e->getMessage(), "\n";
    }
}
echo 'students ', count($book->students), "\n";
```

```php solution
<?php
declare(strict_types=1);

final class GradeError extends RuntimeException {}

final class Student
{
    /** @var list<int> */
    public array $scores = [];

    public function __construct(public readonly string $name) {}

    /** Ten times the average, rounded half up: 85.5 is 855. */
    public function average10(): int
    {
        $n = count($this->scores);
        return intdiv(array_sum($this->scores) * 10 + intdiv($n, 2), $n);
    }

    public function line(): string
    {
        $a = $this->average10();
        return sprintf('%s avg %d.%d best %d n %d', $this->name, intdiv($a, 10), $a % 10, max($this->scores), count($this->scores));
    }
}

/** The value of a short run of digits, or null. */
function whole(string $text): ?int
{
    return strlen($text) <= 6 && ctype_digit($text) ? (int) $text : null;
}

final class Gradebook
{
    /** @var array<string, Student> */
    public array $students = [];

    public function add(string $name, string $text): void
    {
        $score = whole($text);
        if ($score === null || $score > 100) {
            throw new GradeError("bad score $text");
        }
        $this->students[$name] ??= new Student($name);
        $this->students[$name]->scores[] = $score;
    }

    public function remove(string $name): void
    {
        if (!isset($this->students[$name])) {
            throw new GradeError("no student $name");
        }
        unset($this->students[$name]);
    }

    /** @return list<Student> */
    public function ranking(): array
    {
        $all = array_values($this->students);
        usort($all, fn(Student $a, Student $b) => [$b->average10(), $a->name] <=> [$a->average10(), $b->name]);
        return $all;
    }
}

/** Carries out one command and returns the lines to print. */
function run(Gradebook $book, array $words): array
{
    [$command, $args] = [$words[0], array_slice($words, 1)];
    switch ($command) {
        case 'add':
            if (count($args) !== 2) {
                throw new GradeError('usage: add <name> <score>');
            }
            $book->add($args[0], $args[1]);
            return [];
        case 'remove':
            if (count($args) !== 1) {
                throw new GradeError('usage: remove <name>');
            }
            $book->remove($args[0]);
            return ["removed {$args[0]}"];
        case 'top':
            if (count($args) !== 1) {
                throw new GradeError('usage: top <k>');
            }
            $k = whole($args[0]);
            if ($k === null || $k < 1) {
                throw new GradeError("bad number {$args[0]}");
            }
            $names = array_map(fn(Student $s) => $s->name, array_slice($book->ranking(), 0, $k));
            return $names === [] ? ['(no students)'] : ['top: ' . implode(', ', $names)];
        case 'report':
            $lines = array_map(fn(Student $s) => $s->line(), $book->ranking());
            return $lines === [] ? ['(no students)'] : $lines;
        default:
            throw new GradeError("unknown command $command");
    }
}

$book = new Gradebook();
while (($raw = fgets(STDIN)) !== false) {
    $words = preg_split('/\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if ($words === []) {
        continue;
    }
    try {
        foreach (run($book, $words) as $line) {
            echo $line, "\n";
        }
    } catch (GradeError $e) {
        echo 'error: ', $e->getMessage(), "\n";
    }
}
echo 'students ', count($book->students), "\n";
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
