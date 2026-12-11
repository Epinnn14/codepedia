---
title: Concurrency and async
level: advanced
minutes: 30
summary: Threads with pthreads or C11 threads, mutexes and data races, atomics, and cooperative multitasking with a hand-written event loop, the model behind async I/O.
---

## Threads in C

Standard C (since C11) has `<threads.h>` and `<stdatomic.h>`, and POSIX systems have the more widely used **pthreads** (`<pthread.h>`). A thread runs a function alongside `main`; threads share all global and heap memory. When two threads touch the same data and at least one writes, you have a **data race**, which is undefined behaviour; protect shared data with a **mutex** or use atomic operations.

This page runs C as WebAssembly with **one thread**, so `pthread_create` fails here. The thread examples are code to read and run with `cc -pthread` on a desktop; the runnable ones show atomics and a single-threaded event loop.

```c
#include <pthread.h>
#include <stdio.h>

static long counter = 0;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

void *work(void *arg) {
    int times = *(int *)arg;
    for (int i = 0; i < times; i++) {
        pthread_mutex_lock(&lock); // only one thread at a time past this line
        counter++;
        pthread_mutex_unlock(&lock);
    }
    return NULL;
}

int main(void) {
    pthread_t threads[4];
    int times = 100000;
    for (int i = 0; i < 4; i++) {
        pthread_create(&threads[i], NULL, work, &times);
    }
    for (int i = 0; i < 4; i++) {
        pthread_join(threads[i], NULL); // wait for each one
    }
    printf("%ld\n", counter); // always 400000; without the mutex, often less
    return 0;
}
```

`counter++` is really read, add, write. Without the mutex two threads can read the same old value and one increment is lost. `pthread_join` waits for a thread to finish, like awaiting a task.

## Atomics

For a single counter or flag, an **atomic** variable is simpler and faster than a mutex: `atomic_fetch_add` does the read, add and write as one indivisible step. Atomics work on one thread too, so this example runs here.

```c run
#include <stdatomic.h>
#include <stdbool.h>
#include <stdio.h>

static atomic_int visits = 0;
static atomic_bool shutting_down = false;

void handle_request(const char *path) {
    if (atomic_load(&shutting_down)) {
        printf("%s: refused, shutting down\n", path);
        return;
    }
    int n = atomic_fetch_add(&visits, 1) + 1; // returns the old value
    printf("%s: visit #%d\n", path, n);
}

int main(void) {
    handle_request("/home");
    handle_request("/shop");
    atomic_store(&shutting_down, true);
    handle_request("/cart");
    printf("total %d\n", atomic_load(&visits));
    return 0;
}
```
```output
/home: visit #1
/shop: visit #2
/cart: refused, shutting down
total 2
```

## Cooperative tasks and event loops

Many programs wait more than they compute: for the network, the disk or the user. Instead of one thread per job, an **event loop** keeps a list of tasks and lets each one run a small step, then moves to the next. Each task remembers where it was in its own struct (a **state machine**). Node.js, Python's asyncio and servers like nginx work this way, with the operating system telling the loop which tasks can make progress.

<!-- diagram: event-loop -->

```c run
#include <stdbool.h>
#include <stdio.h>

typedef struct {
    const char *name;
    int step;  // where this task is
    int steps; // how many steps it needs
    int wait;  // ticks to wait before the next step (pretend I/O)
    int delay;
} Task;

bool task_poll(Task *t, int tick) { // runs one step if ready; returns true when finished
    if (t->wait > 0) {
        t->wait--;
        return false;
    }
    t->step++;
    printf("tick %d: %s step %d/%d\n", tick, t->name, t->step, t->steps);
    t->wait = t->delay;
    return t->step == t->steps;
}

int main(void) {
    Task tasks[] = {{"download", 0, 3, 0, 1}, {"resize", 0, 2, 0, 0}, {"email", 0, 1, 2, 0}};
    int n = 3, done = 0;
    bool finished[3] = {false};
    for (int tick = 1; done < n; tick++) {
        for (int i = 0; i < n; i++) {
            if (!finished[i] && task_poll(&tasks[i], tick)) {
                finished[i] = true;
                done++;
                printf("        %s done\n", tasks[i].name);
            }
        }
    }
    return 0;
}
```
```output
tick 1: download step 1/3
tick 1: resize step 1/2
tick 2: resize step 2/2
        resize done
tick 3: download step 2/3
tick 3: email step 1/1
        email done
tick 5: download step 3/3
        download done
```

The three tasks interleave on one thread: while `download` "waits", the others run. Nothing ever needs a lock, because only one task runs at a time and each step finishes before the next begins. The trade-off: a task that computes for a long time without returning blocks all the others.

<!-- quiz -->
1. What is a data race?
   - [x] Two threads accessing the same data, at least one writing, without synchronisation
   - [ ] A fast algorithm
   - [ ] A compile error
   > It is undefined behaviour in C.
2. Why can `counter++` lose updates between threads?
   - [x] It is a read, an add and a write that can interleave
   - [ ] Integers are slow
   - [ ] It never does
   > A mutex or an atomic fixes it.
3. What does `pthread_join` do?
   - [x] Waits for a thread to finish
   - [ ] Starts a thread
   - [ ] Merges two threads
   > Like awaiting a task.
4. Why does the event loop need no locks?
   - [x] Only one task runs at a time, each step finishes before the next
   - [ ] Locks are slow
   - [ ] It uses atomics
   > Cooperative, not preemptive.
<!-- /quiz -->
