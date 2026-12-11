---
title: Exam: Concurrency and async
---

<!-- quiz -->
1. What protects shared data between pthreads?
   - [x] A mutex (pthread_mutex_lock / unlock)
   - [ ] A comment
   - [ ] const
   > Or atomic operations for simple values.
2. What does `atomic_fetch_add(&n, 1)` return?
   - [ ] The new value
   - [x] The old value
   - [ ] Nothing
   > Add 1 to get the new value.
3. In a cooperative event loop, what happens if one task computes for a long time?
   - [x] Other tasks are blocked until it returns
   - [ ] It is moved to another core
   - [ ] Nothing
   > Tasks must yield often.
<!-- /quiz -->

<!-- task -->
## Round-robin scheduler

Simulate cooperative tasks. Each input line is `name work` (name up to 15 letters, work 1 to 1000, at most 20 tasks). The scheduler gives each unfinished task, in input order, a slice of at most 3 units per round. Print `<name> ran <units>, <left> left` for every slice, and `<name> finished at round <r>` when a task's work reaches 0. Finish with `rounds <r>`.

```c starter
#include <stdio.h>

typedef struct {
    char name[16];
    int left;
} Task;

int main(void) {
    Task tasks[20];
    int n = 0;
    while (n < 20 && scanf("%15s %d", tasks[n].name, &tasks[n].left) == 2) {
        n++;
    }
    // your code here
    printf("rounds 0\n");
    return 0;
}
```

```c solution
#include <stdio.h>

typedef struct {
    char name[16];
    int left;
} Task;

int main(void) {
    Task tasks[20];
    int n = 0;
    while (n < 20 && scanf("%15s %d", tasks[n].name, &tasks[n].left) == 2) {
        n++;
    }
    int remaining = n, round = 0;
    while (remaining > 0) {
        round++;
        for (int i = 0; i < n; i++) {
            Task *t = &tasks[i];
            if (t->left == 0) {
                continue;
            }
            int slice = t->left < 3 ? t->left : 3;
            t->left -= slice;
            printf("%s ran %d, %d left\n", t->name, slice, t->left);
            if (t->left == 0) {
                printf("%s finished at round %d\n", t->name, round);
                remaining--;
            }
        }
    }
    printf("rounds %d\n", round);
    return 0;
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
**Theory.** Cooperative multitasking gives each task a turn and trusts it to stop after a small slice; the scheduler keeps each task's progress in its struct, so a task resumes exactly where it left off. Because only one task runs at a time, no locks are needed. Operating-system schedulers do the same with time slices, but can also interrupt a task (preemption).

**Practice.** A `remaining` counter ends the loop without rescanning all tasks.
<!-- /task -->

<!-- task -->
## Atomic counters

A server records visits with `atomic_int` counters, one per page in a fixed list: `/home`, `/shop`, `/cart`, `/help`. Each input line is a path; increment its counter with `atomic_fetch_add` and print `<path> #<n>` with the page's new count, or `<path> 404` for unknown paths. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.

```c starter
#include <stdatomic.h>
#include <stdio.h>
#include <string.h>

static const char *PAGES[] = {"/home", "/shop", "/cart", "/help"};
static atomic_int counts[4];

int main(void) {
    char path[64];
    while (scanf("%63s", path) == 1) {
        // your code here
        printf("%s\n", path);
    }
    return 0;
}
```

```c solution
#include <stdatomic.h>
#include <stdio.h>
#include <string.h>

static const char *PAGES[] = {"/home", "/shop", "/cart", "/help"};
static atomic_int counts[4];

int find_page(const char *path) {
    for (int i = 0; i < 4; i++) {
        if (strcmp(PAGES[i], path) == 0) {
            return i;
        }
    }
    return -1;
}

int main(void) {
    char path[64];
    while (scanf("%63s", path) == 1) {
        int i = find_page(path);
        if (i < 0) {
            printf("%s 404\n", path);
            continue;
        }
        int now = atomic_fetch_add(&counts[i], 1) + 1;
        printf("%s #%d\n", path, now);
    }
    int total = 0;
    for (int i = 0; i < 4; i++) {
        int c = atomic_load(&counts[i]);
        if (c > 0) {
            printf("%s %d\n", PAGES[i], c);
        }
        total += c;
    }
    printf("total %d\n", total);
    return 0;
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
**Theory.** `atomic_fetch_add` performs read, add and write as one indivisible step and returns the **old** value, so adding 1 gives this visit's number. With several threads handling requests, plain `counts[i]++` could lose updates; the atomic version cannot. Static atomics start at zero like other static variables.

**Practice.** `atomic_load` reads a consistent value for the summary.
<!-- /task -->
