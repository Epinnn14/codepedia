---
title: Exam: Concurrency
---

<!-- quiz -->
1. Why can two threads doing `count++` lose an update?
   - [x] `count++` is read, add, write, and the steps can interleave
   - [ ] ints are too small
   - [ ] Threads cannot write fields
   > Use synchronized or AtomicInteger.
2. What does an ExecutorService give you?
   - [x] A pool of threads that runs submitted tasks
   - [ ] A database
   - [ ] A faster CPU
   > submit returns a Future.
3. Which Java 21 feature makes one thread per task cheap?
   - [x] Virtual threads
   - [ ] Records
   - [ ] Text blocks
   > Executors.newVirtualThreadPerTaskExecutor().
<!-- /quiz -->

<!-- task -->
## Schedule a worker pool

Model a thread pool on paper. The first line is the number of workers `k`; each further line is `name ms`. Jobs are taken in input order by whichever worker becomes free first (lowest worker number on ties). Print `worker <w> runs <name> from <start> to <end>` for each job, then `all done at <time>`.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int k = in.nextInt();
        int[] freeAt = new int[k];
        while (in.hasNext()) {
            String name = in.next();
            int ms = in.nextInt();
            // your code here
        }
        System.out.println("all done at 0");
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int k = in.nextInt();
        int[] freeAt = new int[k];
        while (in.hasNext()) {
            String name = in.next();
            int ms = in.nextInt();
            int w = 0;
            for (int i = 1; i < k; i++) {
                if (freeAt[i] < freeAt[w]) w = i;
            }
            int start = freeAt[w];
            freeAt[w] = start + ms;
            System.out.println("worker " + (w + 1) + " runs " + name + " from " + start + " to " + freeAt[w]);
        }
        int end = 0;
        for (int t : freeAt) end = Math.max(end, t);
        System.out.println("all done at " + end);
    }
}
```

```tests
in:
2
a 100
b 40
c 40
d 10
out:
worker 1 runs a from 0 to 100
worker 2 runs b from 0 to 40
worker 2 runs c from 40 to 80
worker 2 runs d from 80 to 90
all done at 100
---
in:
1
x 20
y 30
out:
worker 1 runs x from 0 to 20
worker 1 runs y from 20 to 50
all done at 50
---
in:
3
p 5
out:
worker 1 runs p from 0 to 5
all done at 5
```

<!-- explain -->
**Theory.** A fixed pool of `k` threads limits how many jobs run at once; a job waits until a worker is free. Total time is set by the busiest worker, not the sum of all jobs, which is why pools speed up independent work.

**Practice.** Keep the time each worker becomes free; pick the minimum with strict `<` so the lowest number wins ties. This is the same bookkeeping an `ExecutorService` does for you with real threads.
<!-- /task -->

<!-- task -->
## Thread-safe counters

Implement `class Stats` safe for many threads: `synchronized void record(String key)` counts per key in a `HashMap`, an `AtomicInteger total` counts all calls, and `synchronized Map<String, Integer> snapshot()` returns a sorted copy. Read words from the input, record each, then print the snapshot and `total <n>`.

```java starter
import java.util.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    static class Stats {
        // your code here
        void record(String key) {}
        Map<String, Integer> snapshot() { return Map.of(); }
        int total() { return 0; }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Stats stats = new Stats();
        while (in.hasNext()) stats.record(in.next());
        System.out.println(stats.snapshot());
        System.out.println("total " + stats.total());
    }
}
```

```java solution
import java.util.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    static class Stats {
        private final Map<String, Integer> counts = new HashMap<>();
        private final AtomicInteger total = new AtomicInteger();

        synchronized void record(String key) {
            counts.merge(key, 1, Integer::sum);
            total.incrementAndGet();
        }

        synchronized Map<String, Integer> snapshot() { return new TreeMap<>(counts); }

        int total() { return total.get(); }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Stats stats = new Stats();
        while (in.hasNext()) stats.record(in.next());
        System.out.println(stats.snapshot());
        System.out.println("total " + stats.total());
    }
}
```

```tests
in:
get post get
out:
{get=2, post=1}
total 3
---
in:
a
out:
{a=1}
total 1
---
in:
x y x y x
out:
{x=3, y=2}
total 5
```

<!-- explain -->
**Theory.** `synchronized` methods hold the object's lock, so a `merge` on the non-thread-safe `HashMap` never runs in two threads at once. `AtomicInteger` updates one number safely without a lock. Returning a copy means callers never read the map while another thread changes it.

**Practice.** The program here runs on one thread, but the class would behave the same under an `ExecutorService` with many threads calling `record`. A `TreeMap` copy also gives sorted output.
<!-- /task -->
