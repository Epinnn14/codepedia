---
title: Exam: Concurrency and async
---

<!-- quiz -->
1. What does `std::lock_guard lock(m);` guarantee?
   - [x] m is unlocked when lock goes out of scope
   - [ ] m is never locked
   - [ ] Threads run faster
   > RAII for mutexes.
2. What does `std::atomic<int>::fetch_add(1)` return?
   - [x] The old value
   - [ ] The new value
   - [ ] void
   > Add 1 for the new value.
3. What does `co_yield` do in a coroutine?
   - [x] Hands out a value and suspends until resumed
   - [ ] Ends the program
   - [ ] Starts a thread
   > Locals survive until it resumes.
<!-- /quiz -->

<!-- task -->
## Round-robin scheduler

Simulate cooperative tasks. Each input line is `name work`. The scheduler gives each unfinished task, in input order, a slice of at most 3 units per round. Print `<name> ran <units>, <left> left` for every slice, and `<name> finished at round <r>` when a task's work reaches 0. Finish with `rounds <r>`.

```cpp starter
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Task {
    std::string name;
    int left;
};

int main() {
    std::vector<Task> tasks;
    Task t;
    while (std::cin >> t.name >> t.left) {
        tasks.push_back(t);
    }
    // your code here
    std::cout << "rounds 0\n";
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Task {
    std::string name;
    int left;
};

int main() {
    std::vector<Task> tasks;
    Task t;
    while (std::cin >> t.name >> t.left) {
        tasks.push_back(t);
    }
    int round = 0;
    while (std::ranges::any_of(tasks, [](const Task &x) { return x.left > 0; })) {
        ++round;
        for (auto &task : tasks) {
            if (task.left == 0) {
                continue;
            }
            int slice = std::min(task.left, 3);
            task.left -= slice;
            std::cout << task.name << " ran " << slice << ", " << task.left << " left\n";
            if (task.left == 0) {
                std::cout << task.name << " finished at round " << round << '\n';
            }
        }
    }
    std::cout << "rounds " << round << '\n';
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
**Theory.** Cooperative multitasking gives each task a turn and trusts it to stop after a small slice; each task's progress lives in its own struct, so it resumes exactly where it stopped, which is what a coroutine's saved state does automatically. Only one task runs at a time, so no locks are needed.

**Practice.** `std::ranges::any_of` states the loop condition directly: keep going while any task has work left.
<!-- /task -->

<!-- task -->
## Atomic counters

A server counts visits with one `std::atomic<int>` per page in a fixed list: `/home`, `/shop`, `/cart`, `/help`. Each input line is a path; increment its counter with `fetch_add` and print `<path> #<n>` with the page's new count, or `<path> 404` for unknown paths. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.

```cpp starter
#include <array>
#include <atomic>
#include <iostream>
#include <string>
#include <string_view>

constexpr std::array<std::string_view, 4> PAGES = {"/home", "/shop", "/cart", "/help"};
std::array<std::atomic<int>, 4> counts{};

int main() {
    std::string path;
    while (std::cin >> path) {
        // your code here
        std::cout << path << '\n';
    }
}
```

```cpp solution
#include <array>
#include <atomic>
#include <iostream>
#include <string>
#include <string_view>

constexpr std::array<std::string_view, 4> PAGES = {"/home", "/shop", "/cart", "/help"};
std::array<std::atomic<int>, 4> counts{};

int find_page(std::string_view path) {
    for (std::size_t i = 0; i < PAGES.size(); ++i) {
        if (PAGES[i] == path) {
            return static_cast<int>(i);
        }
    }
    return -1;
}

int main() {
    std::string path;
    while (std::cin >> path) {
        int i = find_page(path);
        if (i < 0) {
            std::cout << path << " 404\n";
            continue;
        }
        std::cout << path << " #" << counts[i].fetch_add(1) + 1 << '\n';
    }
    int total = 0;
    for (std::size_t i = 0; i < PAGES.size(); ++i) {
        int c = counts[i].load();
        if (c > 0) {
            std::cout << PAGES[i] << ' ' << c << '\n';
        }
        total += c;
    }
    std::cout << "total " << total << '\n';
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
**Theory.** `fetch_add` performs read, add and write as one indivisible step and returns the **old** value, so adding 1 gives this visit's number. With several request threads, a plain `int` counter could lose updates; the atomic cannot. `load` reads a consistent value for the summary.

**Practice.** `std::array<std::atomic<int>, 4> counts{}` value-initialises every counter to zero.
<!-- /task -->
