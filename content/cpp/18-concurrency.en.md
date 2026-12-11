---
title: Concurrency and async
level: advanced
minutes: 30
summary: std::thread and join, std::mutex and lock_guard, std::atomic, std::async and futures, coroutines as resumable functions, and why data races are undefined behaviour.
---

## Threads, mutexes and atomics

`std::thread t(f);` runs `f` alongside the current thread; `t.join()` waits for it (C++20's `std::jthread` joins automatically). Threads share memory, and two threads touching the same data with at least one writer is a **data race**, which is undefined behaviour. Protect shared data with a `std::mutex`, locked through `std::lock_guard` or `std::scoped_lock` so it unlocks on every path (RAII again), or use `std::atomic<T>` for single values.

This page runs C++ as WebAssembly with **one thread**, so creating a `std::thread` fails here. The thread examples are code to read; the runnable ones show atomics, futures and coroutines, which work on one thread.

```cpp
#include <iostream>
#include <mutex>
#include <thread>
#include <vector>

int main() {
    long counter = 0;
    std::mutex m;
    std::vector<std::jthread> workers;
    for (int i = 0; i < 4; ++i) {
        workers.emplace_back([&] {
            for (int k = 0; k < 100000; ++k) {
                std::lock_guard lock(m); // unlocked when lock goes out of scope
                ++counter;
            }
        });
    }
    workers.clear();              // jthread joins in its destructor
    std::cout << counter << '\n'; // always 400000
}
```

Without the mutex, `++counter` (read, add, write) from four threads would lose updates, and the program would have undefined behaviour.

## Atomics and futures

`std::atomic<int>` makes each operation indivisible; `fetch_add` returns the old value. `std::async` runs a function and gives back a `std::future`, whose `get()` waits for and returns the result. With `std::launch::deferred` the function runs lazily on the thread that calls `get()`, which also works here.

```cpp run
#include <atomic>
#include <future>
#include <iostream>
#include <numeric>
#include <vector>

std::atomic<int> visits{0};

void handle(const char *path) {
    int n = visits.fetch_add(1) + 1;
    std::cout << path << " visit #" << n << '\n';
}

long sum_range(const std::vector<int> &v, std::size_t from, std::size_t to) {
    return std::accumulate(v.begin() + from, v.begin() + to, 0L);
}

int main() {
    handle("/home");
    handle("/shop");
    std::cout << "total " << visits.load() << '\n';

    std::vector<int> data(100);
    std::iota(data.begin(), data.end(), 1); // 1..100
    auto left = std::async(std::launch::deferred, sum_range, std::cref(data), 0, 50);
    auto right = std::async(std::launch::deferred, sum_range, std::cref(data), 50, 100);
    std::cout << left.get() << " + " << right.get() << " = " << 5050 << '\n';
}
```
```output
/home visit #1
/shop visit #2
total 2
1275 + 3775 = 5050
```

On a desktop, `std::launch::async` would run each half on its own thread; the code that uses the futures stays the same.

## Coroutines

A C++20 **coroutine** is a function that can suspend itself (`co_yield`, `co_await`) and be resumed later, keeping its local variables. It is the building block for generators and for async I/O, where an event loop resumes each task when its data is ready, all on one thread. The standard library in C++20 provides only the machinery, so the small `Generator` type below is written by hand; libraries (and C++23's `std::generator`) provide ready-made ones.

<!-- diagram: event-loop -->

```cpp run
#include <coroutine>
#include <iostream>
#include <string>
#include <vector>

struct Task {
    struct promise_type {
        std::string step;
        Task get_return_object() {
            return Task{std::coroutine_handle<promise_type>::from_promise(*this)};
        }
        std::suspend_always initial_suspend() {
            return {};
        }
        std::suspend_always final_suspend() noexcept {
            return {};
        }
        std::suspend_always yield_value(std::string s) {
            step = std::move(s);
            return {};
        }
        void return_void() {}
        void unhandled_exception() {}
    };
    std::coroutine_handle<promise_type> handle;
};

Task job(std::string name, int steps) {
    for (int i = 1; i <= steps; ++i) {
        co_yield name + " step " + std::to_string(i) + "/" + std::to_string(steps);
    }
}

int main() {
    std::vector<Task> tasks = {job("download", 3), job("resize", 2), job("email", 1)};
    bool any_running = true;
    for (int tick = 1; any_running; ++tick) { // a tiny event loop
        any_running = false;
        for (auto &t : tasks) {
            if (!t.handle.done()) {
                t.handle.resume(); // run until the next co_yield or the end
                if (!t.handle.done()) {
                    std::cout << "tick " << tick << ": " << t.handle.promise().step << '\n';
                    any_running = true;
                }
            }
        }
    }
    for (auto &t : tasks) {
        t.handle.destroy();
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

Each `job` remembers its loop counter between resumes, so three jobs interleave on one thread without any locks. Real async frameworks (Boost.Asio, cppcoro) resume tasks when a socket or timer is ready instead of in a fixed rotation.

<!-- quiz -->
1. Why use `std::lock_guard` instead of calling lock and unlock?
   - [x] It unlocks automatically on every path out of the scope
   - [ ] It is faster
   - [ ] unlock does not exist
   > RAII applied to locks.
2. What does `fetch_add(1)` on a `std::atomic<int>` return?
   - [x] The old value
   - [ ] The new value
   - [ ] Nothing
   > Add 1 for the new value.
3. What does `future.get()` do?
   - [x] Waits for the result and returns it
   - [ ] Starts a thread
   - [ ] Cancels the task
   > get can be called once.
4. What makes a function a coroutine?
   - [x] Using co_yield, co_await or co_return in its body
   - [ ] The async keyword
   - [ ] Running in a thread
   > Its state survives between resumes.
<!-- /quiz -->
