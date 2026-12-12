---
title: Coroutines and concurrency
level: advanced
minutes: 30
summary: Coroutines with runBlocking, launch and async, suspend functions and delay, structured concurrency with coroutineScope, Dispatchers, shared state with Mutex and atomics, channels, and Flow.
---

## Coroutines

Kotlin's answer to concurrency is **coroutines** (library `kotlinx.coroutines`): lightweight tasks that can pause without blocking a thread. A `suspend fun` may pause, for example in `delay(ms)` or a network call. `runBlocking { }` starts a coroutine world from `main`, `launch { }` starts a task that returns nothing, and `async { }` one that returns a `Deferred` whose `await()` gives the result. Tens of thousands of coroutines can run on a few threads.

<!-- diagram: event-loop -->

```kotlin run
import kotlinx.coroutines.*

suspend fun fetch(name: String, ms: Long): String {
    delay(ms) // pauses this coroutine, not the thread
    return "$name done"
}

fun main() = runBlocking {
    val start = System.currentTimeMillis()
    val a = async { fetch("prices", 300) }
    val b = async { fetch("stock", 300) }
    println("${a.await()}, ${b.await()}")
    println("both in parallel: ${System.currentTimeMillis() - start < 550}")

    val jobs = List(10_000) { i -> launch { delay(100); if (i == 9_999) println("last of 10000 coroutines") } }
    jobs.joinAll()
}
```
```output
prices done, stock done
both in parallel: true
last of 10000 coroutines
```

The two fetches wait at the same time, so the total is about 300 ms, not 600. `runBlocking` waits for every child coroutine before returning: that is **structured concurrency**. `coroutineScope { }` does the same inside a suspend function, and if one child fails, its siblings are cancelled.

## Shared state

Coroutines on `Dispatchers.Default` really run in parallel on several threads, so shared mutable state needs protection: an `AtomicInteger` for a single counter, a `Mutex` with `withLock { }` for larger updates, or confinement to one coroutine. Plain JVM threads (`thread { }`) and `synchronized` also work in Kotlin.

```kotlin run
import kotlinx.coroutines.*
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import java.util.concurrent.atomic.AtomicInteger

fun main() = runBlocking {
    var unsafe = 0
    val atomic = AtomicInteger()
    var guarded = 0
    val mutex = Mutex()
    coroutineScope {
        repeat(100) {
            launch(Dispatchers.Default) {
                repeat(1_000) {
                    unsafe++
                    atomic.incrementAndGet()
                    mutex.withLock { guarded++ }
                }
            }
        }
    }
    println("atomic ${atomic.get()} guarded $guarded unsafe<=100000 ${unsafe <= 100_000}")
}
```
```output
atomic 100000 guarded 100000 unsafe<=100000 true
```

`unsafe++` is a read, an add and a write; two threads can interleave and lose updates, so its final value is usually below 100,000 and changes from run to run. The atomic and the mutex-protected counters are always exact.

## Channels and Flow

A `Channel` passes values between coroutines, like a queue with suspending `send` and `receive`. A `Flow` is a cold, asynchronous sequence: `flow { emit(x) }` produces values when collected, and operators such as `map`, `filter` and `take` work as on sequences.

```kotlin run
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.flow.*

fun ticks(): Flow<Int> = flow {
    var n = 0
    while (true) {
        delay(10)
        emit(++n)
    }
}

fun main() = runBlocking {
    val jobs = Channel<String>()
    launch {
        for (file in listOf("a.jpg", "b.jpg", "c.jpg")) jobs.send(file)
        jobs.close()
    }
    for (file in jobs) println("resize $file")

    println(ticks().map { it * it }.filter { it % 2 == 1 }.take(3).toList())
}
```
```output
resize a.jpg
resize b.jpg
resize c.jpg
[1, 9, 25]
```

<!-- quiz -->
1. What does `delay(100)` do in a coroutine?
   - [x] Pauses the coroutine without blocking the thread
   - [ ] Blocks the thread
   - [ ] Starts a new thread
   > Thread.sleep would block.
2. What is the difference between `launch` and `async`?
   - [x] async returns a Deferred with a result; launch returns a Job
   - [ ] None
   - [ ] launch runs on another computer
   > await() reads the result.
3. What does structured concurrency guarantee?
   - [x] A scope waits for its child coroutines, and a failure cancels the siblings
   - [ ] Coroutines run in order
   - [ ] Nothing
   > No coroutine is leaked.
4. How do you make `counter++` safe across coroutines on Dispatchers.Default?
   - [x] Use an AtomicInteger or a Mutex
   - [ ] Use var instead of val
   - [ ] It is always safe
   > They run on several threads.
<!-- /quiz -->
