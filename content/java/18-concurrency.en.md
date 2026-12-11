---
title: Concurrency
level: advanced
minutes: 30
summary: Threads and the problems of shared state, race conditions, synchronized and atomic variables, executors and futures, CompletableFuture, and virtual threads.
---

## Threads

A JVM program can run many **threads** at once, truly in parallel on several CPU cores, all sharing the same heap. That makes Java strong for servers and heavy computation, and it is also where the hardest bugs come from: two threads changing the same object at the same time.

This page runs Java in the browser through TeaVM, which has **one thread**: `Thread`, executors and `CompletableFuture` cannot run here. The examples marked as code to read work on any JDK; the runnable ones show the ideas that do not need a second thread.

```java
public class Main {
    public static void main(String[] args) throws InterruptedException {
        Thread worker = new Thread(() -> System.out.println("hello from " + Thread.currentThread().getName()));
        worker.start();   // runs concurrently with main
        worker.join();    // wait for it to finish
        Thread.ofVirtual().start(() -> System.out.println("a virtual thread")).join();
    }
}
```

## Race conditions

`count++` looks like one step but is three: read, add, write. If two threads interleave those steps, one update is lost. The program below replays such an interleaving step by step, so you can see it without real threads.

```java run
public class Main {
    static int count = 0;

    public static void main(String[] args) {
        // thread A and thread B both run "count++"
        int a = count;     // A reads 0
        int b = count;     // B reads 0 (before A wrote)
        a = a + 1;         // A computes 1
        b = b + 1;         // B computes 1
        count = a;         // A writes 1
        count = b;         // B writes 1: A's update is lost
        System.out.println("two increments, count = " + count);
    }
}
```
```output
two increments, count = 1
```

## synchronized and atomics

`synchronized` methods or blocks let only one thread at a time hold an object's **lock**, so read, add and write happen together. `AtomicInteger` and friends in `java.util.concurrent.atomic` do the same for single variables without a lock. Immutable objects need no protection at all.

```java run
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    static class Counter {
        private int value;
        synchronized void increment() { value++; }
        synchronized int get() { return value; }
    }

    public static void main(String[] args) {
        Counter c = new Counter();
        AtomicInteger hits = new AtomicInteger();
        for (int i = 0; i < 1000; i++) {
            c.increment();
            hits.incrementAndGet();
        }
        System.out.println(c.get() + " " + hits.get() + " " + hits.addAndGet(5) + " " + hits.compareAndSet(1005, 0) + " " + hits.get());
    }
}
```
```output
1000 1000 1005 true 0
```

The code runs on one thread here, but with many threads calling `increment` it would still count correctly, which is the point of these tools.

## Executors and futures

Creating threads by hand is rarely right. An **ExecutorService** keeps a pool of threads and runs tasks you submit; each `submit` returns a `Future` whose `get()` waits for the result. **CompletableFuture** chains asynchronous steps (`thenApply`, `thenCombine`) and **virtual threads** (Java 21) make it cheap to give every task its own thread.

```java
import java.util.List;
import java.util.concurrent.*;

public class Main {
    static String fetch(String name, long ms) throws InterruptedException {
        Thread.sleep(ms);
        return name + " done";
    }

    public static void main(String[] args) throws Exception {
        try (ExecutorService pool = Executors.newVirtualThreadPerTaskExecutor()) {
            List<Future<String>> futures = List.of(
                pool.submit(() -> fetch("a", 200)),
                pool.submit(() -> fetch("b", 100)));
            for (Future<String> f : futures) System.out.println(f.get()); // about 200 ms in total
        }

        CompletableFuture<Integer> price = CompletableFuture.supplyAsync(() -> 12_500);
        CompletableFuture<Integer> qty = CompletableFuture.supplyAsync(() -> 3);
        System.out.println(price.thenCombine(qty, (p, q) -> p * q).orTimeout(1, TimeUnit.SECONDS).join());
    }
}
```

## Thread-safe collections

`ConcurrentHashMap`, `CopyOnWriteArrayList` and the `BlockingQueue` implementations can be used from several threads at once. A `BlockingQueue` is the classic way to hand work from producers to consumers. The single-threaded model of a work queue below shows the shape of that pattern: producers put jobs in, a fixed number of workers take them out in order.

```java run
import java.util.*;

public class Main {
    record Job(String name, int ms) {}

    public static void main(String[] args) {
        Deque<Job> queue = new ArrayDeque<>(List.of(new Job("a", 100), new Job("b", 40), new Job("c", 40), new Job("d", 10)));
        int workers = 2;
        int[] freeAt = new int[workers];
        while (!queue.isEmpty()) {
            Job job = queue.poll();
            int w = freeAt[0] <= freeAt[1] ? 0 : 1; // the worker that is free first
            int start = freeAt[w];
            freeAt[w] = start + job.ms();
            System.out.printf("worker %d runs %s from %d to %d ms%n", w + 1, job.name(), start, freeAt[w]);
        }
        System.out.println("all done at " + Math.max(freeAt[0], freeAt[1]) + " ms");
    }
}
```
```output
worker 1 runs a from 0 to 100 ms
worker 2 runs b from 0 to 40 ms
worker 2 runs c from 40 to 80 ms
worker 2 runs d from 80 to 90 ms
all done at 100 ms
```

<!-- quiz -->
1. Why can `count++` lose updates with several threads?
   - [x] It is not atomic: read, add and write can interleave
   - [ ] Integers overflow
   - [ ] Threads cannot read fields
   > Use synchronized or AtomicInteger.
2. What does `synchronized` guarantee?
   - [ ] Faster code
   - [x] Only one thread at a time runs the guarded code for that lock
   - [ ] No exceptions
   > It also makes changes visible to other threads.
3. What does `future.get()` do?
   - [ ] Starts the task
   - [x] Waits for the task’s result
   - [ ] Cancels it
   > Submit first, get later, so tasks overlap.
4. Which objects need no locking when shared?
   - [x] Immutable ones
   - [ ] ArrayLists
   - [ ] Any object
   > Nothing can change, so nothing can race.
<!-- /quiz -->
