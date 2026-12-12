---
title: Concurrency
level: advanced
minutes: 25
summary: How PHP serves many requests with processes, generators as cooperative tasks, Fibers and event loops (ReactPHP, Amp), and protecting shared files with flock.
---

## Processes, not threads

A classic PHP application runs each web request in its own worker process (PHP-FPM or a web server module). Nothing is shared between requests in memory: shared state lives in a database, a cache such as Redis, or files. Many requests are handled at the same time simply because many workers run side by side, so ordinary PHP code never needs locks for its variables. Long jobs go to a **queue** that background workers process.

## Cooperative tasks with generators

Inside one process, concurrency means **interleaving** work while waiting. A generator pauses at every `yield` and keeps its local variables, so a simple scheduler can advance several generators in turn. This is the idea behind event loops: each task runs until it would wait, then hands control back.

<!-- diagram: event-loop -->

```php run
<?php
function job(string $name, int $steps): Generator
{
    for ($i = 1; $i <= $steps; $i++) {
        yield "$name step $i/$steps"; // pause here
    }
}

$jobs = [job("download", 3), job("resize", 2), job("email", 1)];
$tick = 0;
while ($jobs) {
    $tick++;
    foreach ($jobs as $k => $job) {
        if ($job->valid()) {
            echo "tick $tick: ", $job->current(), "\n";
            $job->next();
        } else {
            unset($jobs[$k]);
        }
    }
}
```
```output
tick 1: download step 1/3
tick 1: resize step 1/2
tick 1: email step 1/1
tick 2: download step 2/3
tick 2: resize step 2/2
tick 3: download step 3/3
```

## Fibers and event loops

PHP 8.1 added **Fibers**: a function that can suspend itself anywhere (not only at `yield`) and be resumed later, with its whole call stack. Libraries such as ReactPHP, Amp and Revolt use Fibers with an event loop to run many network operations at once in a single process, and servers such as Swoole, RoadRunner and FrankenPHP keep the application in memory between requests. Fibers do not run in this browser build of PHP, so this example is for reading.

```php
<?php
$fiber = new Fiber(function (string $url): string {
    $reply = Fiber::suspend("waiting for $url"); // pause, hand a value out
    return "got $reply";
});

echo $fiber->start("api/users"), "\n";   // waiting for api/users
$fiber->resume("200 OK");                // continue where it paused
echo $fiber->getReturn(), "\n";          // got 200 OK

// With Amp, two requests run at the same time in one process:
// [$a, $b] = Amp\Future\await([Amp\async(fn() => $http->request($r1)), Amp\async(fn() => $http->request($r2))]);
```

## Shared files and locks

When several processes write the same file, their writes can interleave or overwrite each other. `flock($handle, LOCK_EX)` takes an exclusive lock: other processes asking for the same lock wait until it is released. Read the current value, change it and write it back **while holding the lock**, then release it with `LOCK_UN`. Databases solve the same problem with transactions and row locks.

```php run
<?php
function incrementCounter(string $path): int
{
    $h = fopen($path, "c+"); // create if missing, do not truncate
    try {
        flock($h, LOCK_EX);  // other processes wait here
        $value = (int) stream_get_contents($h) + 1;
        ftruncate($h, 0);
        rewind($h);
        fwrite($h, (string) $value);
        fflush($h);
        return $value;
    } finally {
        flock($h, LOCK_UN);
        fclose($h);
    }
}

foreach (["/home", "/shop", "/home"] as $page) {
    $total = incrementCounter("visits.txt");
    echo "$page counted, total visits $total\n";
}
```
```output
/home counted, total visits 1
/shop counted, total visits 2
/home counted, total visits 3
```

<!-- quiz -->
1. How does a PHP-FPM server handle many requests at once?
   - [x] Many worker processes, one request each
   - [ ] Threads sharing variables
   - [ ] One request at a time
   > Shared state lives in a database or cache.
2. What does `yield` do inside a function?
   - [x] Hands out a value and pauses until the next one is requested
   - [ ] Ends the function
   - [ ] Starts a thread
   > Locals survive between values.
3. What can a Fiber do that a generator cannot?
   - [x] Suspend from deep inside nested function calls
   - [ ] Run on another CPU core
   - [ ] Nothing
   > Both are cooperative, single-threaded.
4. Why read, change and write a counter file while holding `flock`?
   - [x] So another process cannot update it in between and lose a count
   - [ ] It makes writing faster
   - [ ] PHP requires it
   > Databases use transactions for this.
<!-- /quiz -->
