---
title: Exam: Coroutines and concurrency
---

<!-- quiz -->
1. What does `delay` do inside a coroutine?
   - [x] Suspends the coroutine without blocking its thread
   - [ ] Blocks the thread
   - [ ] Ends the coroutine
   > Thread.sleep blocks.
2. What does `sequence { yield(x) }` build?
   - [x] A lazy sequence produced by a coroutine that pauses at each yield
   - [ ] A thread
   - [ ] A list
   > Values are computed on demand.
3. What does `AtomicInteger.incrementAndGet()` return?
   - [x] The new value
   - [ ] The old value
   - [ ] Unit
   > getAndIncrement returns the old one.
<!-- /quiz -->

<!-- task -->
## Round-robin scheduler

Simulate cooperative tasks with sequences. Each input line is `name work`. Write `fun job(work: Int): Iterator<Pair<Int, Int>>` using `iterator { yield(…) }` that, for each slice of at most 3 units, yields `ran to left`. The scheduler advances every unfinished job once per round, in input order, and prints `<name> ran <units>, <left> left`; when a slice leaves 0, it also prints `<name> finished at round <r>` and drops the job. Finish with `rounds <r>`.

```kotlin starter
fun job(work: Int): Iterator<Pair<Int, Int>> = iterator {
    // your code here
}

fun main() {
    val jobs = generateSequence(::readlnOrNull).map { line ->
        val (name, work) = line.split(" ")
        name to job(work.toInt())
    }.toMutableList()
    var round = 0
    println("rounds $round")
}
```

```kotlin solution
fun job(work: Int): Iterator<Pair<Int, Int>> = iterator {
    var left = work
    while (left > 0) {
        val slice = minOf(3, left)
        left -= slice
        yield(slice to left)
    }
}

fun main() {
    val jobs = generateSequence(::readlnOrNull).map { line ->
        val (name, work) = line.split(" ")
        name to job(work.toInt())
    }.toMutableList()
    var round = 0
    while (jobs.isNotEmpty()) {
        round++
        jobs.removeAll { (name, steps) ->
            val (ran, left) = steps.next()
            println("$name ran $ran, $left left")
            if (left == 0) println("$name finished at round $round")
            left == 0
        }
    }
    println("rounds $round")
}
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
**Theory.** `iterator { … }` runs its block as a coroutine: `yield` hands out one slice and suspends with `left` remembered, and the next call to `next()` resumes right after it. Advancing every job once per round is cooperative multitasking on one thread, the same idea that coroutines use for real work.

**Practice.** `removeAll { … }` visits the jobs in order and drops those whose lambda returns `true`, so printing and removing happen in one pass.
<!-- /task -->

<!-- task -->
## Atomic counters

A server counts visits for the pages `/home`, `/shop`, `/cart`, `/help` with one `AtomicInteger` per page, so many threads may update them. Each input line is a path: increment its counter with `incrementAndGet()` and print `<path> #<n>` with the new count, or `<path> 404` for unknown paths. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.

```kotlin starter
import java.util.concurrent.atomic.AtomicInteger

val PAGES = listOf("/home", "/shop", "/cart", "/help")

fun main() {
    val visits = PAGES.associateWith { AtomicInteger() }
    for (path in generateSequence(::readlnOrNull)) {
        // your code here
    }
}
```

```kotlin solution
import java.util.concurrent.atomic.AtomicInteger

val PAGES = listOf("/home", "/shop", "/cart", "/help")

fun main() {
    val visits = PAGES.associateWith { AtomicInteger() }
    for (path in generateSequence(::readlnOrNull)) {
        val counter = visits[path]
        println(if (counter == null) "$path 404" else "$path #${counter.incrementAndGet()}")
    }
    for ((page, count) in visits) {
        if (count.get() > 0) println("$page ${count.get()}")
    }
    println("total ${visits.values.sumOf { it.get() }}")
}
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
**Theory.** `incrementAndGet()` adds one as a single atomic step and returns the **new** value, so two threads can never both read 1 and write 2. Using that returned value, instead of reading the counter again, gives each request its own number under contention. The map itself is never changed after it is built, so it is safe to share.

**Practice.** `associateWith` builds the map in the order of `PAGES`, which is also the report order.
<!-- /task -->
