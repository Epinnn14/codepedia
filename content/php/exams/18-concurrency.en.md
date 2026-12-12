---
title: Exam: Concurrency
---

<!-- quiz -->
1. Do two PHP-FPM requests share PHP variables?
   - [x] No, each runs in its own worker with its own memory
   - [ ] Yes
   - [ ] Only globals
   > Share state through a database, cache or files.
2. What does `$gen->current()` return for a generator that has just been created?
   - [x] The first yielded value (the generator runs up to its first yield)
   - [ ] null always
   - [ ] An error
   > next() moves to the following yield.
3. What does `flock($h, LOCK_EX)` do when another process holds the lock?
   - [x] Waits until it is released
   - [ ] Fails at once
   - [ ] Takes it anyway
   > LOCK_NB makes it fail instead of waiting.
<!-- /quiz -->

<!-- task -->
## Round-robin scheduler

Simulate cooperative tasks with generators. Each input line is `name work`. Write `function job(string $name, int $work): Generator` that, for each slice of at most 3 units, yields `[$ran, $left]`. The scheduler advances every unfinished job once per round, in input order, and prints `<name> ran <units>, <left> left`; when a slice leaves 0, it also prints `<name> finished at round <r>` and drops the job. Finish with `rounds <r>`.

```php starter
<?php
function job(string $name, int $work): Generator
{
    // your code here
    yield [0, 0];
}

$jobs = [];
while (($line = fgets(STDIN)) !== false) {
    [$name, $work] = explode(" ", trim($line));
    $jobs[$name] = job($name, (int) $work);
}
$round = 0;
echo "rounds $round\n";
```

```php solution
<?php
function job(string $name, int $work): Generator
{
    while ($work > 0) {
        $slice = min(3, $work);
        $work -= $slice;
        yield [$slice, $work];
    }
}

$jobs = [];
while (($line = fgets(STDIN)) !== false) {
    [$name, $work] = explode(" ", trim($line));
    $jobs[$name] = job($name, (int) $work);
}
$round = 0;
while ($jobs !== []) {
    $round++;
    foreach ($jobs as $name => $job) {
        [$ran, $left] = $job->current();
        echo "$name ran $ran, $left left\n";
        $job->next();
        if ($left === 0) {
            echo "$name finished at round $round\n";
            unset($jobs[$name]);
        }
    }
}
echo "rounds $round\n";
```

```tests
in:
a 4
b 2
out:
a ran 3, 1 left
b ran 2, 0 left
b finished at round 1
a ran 1, 0 left
a finished at round 2
rounds 2
---
in:
solo 7
out:
solo ran 3, 4 left
solo ran 3, 1 left
solo ran 1, 0 left
solo finished at round 3
rounds 3
---
in:
x 3
y 3
z 1
out:
x ran 3, 0 left
x finished at round 1
y ran 3, 0 left
y finished at round 1
z ran 1, 0 left
z finished at round 1
rounds 1
```

<!-- explain -->
**Theory.** A generator runs until its next `yield` and then pauses with `$work` remembered; `current()` reads the yielded slice and `next()` resumes it. Advancing every job once per round is cooperative multitasking: no threads, and each job decides where it can pause. Yielding `[$ran, $left]` instead of text lets the scheduler see that a job is done in the same round.

**Practice.** `foreach` over `$jobs` works on a copy of the array, so `unset($jobs[$name])` inside the loop is safe.
<!-- /task -->

<!-- task -->
## Locked visit counters

A site counts visits for the pages `/home`, `/shop`, `/cart`, `/help` in `visits.json`, shared by many PHP processes. Write `function hit(string $path, string $page): int` that opens the file with mode `"c+"`, takes an exclusive `flock`, reads the JSON counts (an empty file means no counts), increments the page, writes the JSON back, releases the lock and returns the new count. Each input line is a path: print `<path> #<n>` for known pages or `<path> 404`. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.

```php starter
<?php
const PAGES = ["/home", "/shop", "/cart", "/help"];
const FILE = "visits.json";
file_put_contents(FILE, "");

function hit(string $path, string $page): int
{
    // your code here
    return 0;
}

while (($line = fgets(STDIN)) !== false) {
    $page = trim($line);
}
```

```php solution
<?php
const PAGES = ["/home", "/shop", "/cart", "/help"];
const FILE = "visits.json";
file_put_contents(FILE, "");

function hit(string $path, string $page): int
{
    $h = fopen($path, "c+");
    try {
        flock($h, LOCK_EX);
        $text = stream_get_contents($h);
        $counts = $text === "" ? [] : json_decode($text, true, flags: JSON_THROW_ON_ERROR);
        $counts[$page] = ($counts[$page] ?? 0) + 1;
        ftruncate($h, 0);
        rewind($h);
        fwrite($h, json_encode($counts));
        fflush($h);
        return $counts[$page];
    } finally {
        flock($h, LOCK_UN);
        fclose($h);
    }
}

while (($line = fgets(STDIN)) !== false) {
    $page = trim($line);
    if (!in_array($page, PAGES, true)) {
        echo "$page 404\n";
        continue;
    }
    echo "$page #", hit(FILE, $page), "\n";
}
$counts = json_decode(file_get_contents(FILE) ?: "{}", true);
foreach (PAGES as $page) {
    if (($counts[$page] ?? 0) > 0) {
        echo "$page {$counts[$page]}\n";
    }
}
echo "total ", array_sum($counts), "\n";
```

```tests
in:
/home
/shop
/home
out:
/home #1
/shop #1
/home #2
/home 2
/shop 1
total 3
---
in:
/admin
out:
/admin 404
total 0
---
in:
/help
/cart
/x
/help
out:
/help #1
/cart #1
/x 404
/help #2
/cart 1
/help 2
total 3
```

<!-- explain -->
**Theory.** Reading, incrementing and writing are three steps; without the lock, two processes could both read 1 and both write 2, losing a visit. `flock($h, LOCK_EX)` makes the whole read-modify-write happen for one process at a time. Mode `"c+"` opens for reading and writing, creates the file if needed and does **not** truncate it, so the old counts are still there to read; `ftruncate` and `rewind` replace them afterwards.

**Practice.** Releasing the lock and closing the file in `finally` keeps other processes from waiting forever if something throws.
<!-- /task -->
