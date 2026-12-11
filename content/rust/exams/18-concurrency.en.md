---
title: Exam: Concurrency and async
---

<!-- quiz -->
1. Why can’t an `Rc` be sent to another thread?
   - [x] Its reference count is not atomic, so it is not `Send`
   - [ ] It is too large
   - [ ] It can, freely
   > Use Arc between threads.
2. What does `rx.recv()` return once every sender is dropped and the queue is empty?
   - [ ] It blocks forever
   - [x] `Err(RecvError)`
   - [ ] `None`
   > That is how a `for msg in rx` loop knows to stop.
3. What does `thread::scope` allow that `thread::spawn` does not?
   - [x] Borrowing local variables without `move`
   - [ ] Running faster
   - [ ] Skipping join
   > All scoped threads finish before the scope returns.
<!-- /quiz -->

<!-- task -->
## Worker queue

Simulate workers with a channel. Each input line is a job `<worker> <number>`. For each line, a producer function `fn submit(tx: &Sender<(String, u64)>, …)` sends the job. After all are sent, drop the sender and let the consumer receive every job, computing the number's digit sum. Print `<worker>: <number> -> <digit sum>` per job in arrival order, then `jobs <n>, total <sum of digit sums>`.

```rust starter
use std::io;
use std::sync::mpsc::{self, Sender};

fn submit(tx: &Sender<(String, u64)>, worker: &str, n: u64) {
    // your code here
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let (tx, rx) = mpsc::channel::<(String, u64)>();
    for line in input.lines() {
        let (w, n) = line.split_once(' ').unwrap();
        submit(&tx, w, n.trim().parse().unwrap());
    }
    drop(tx);
    println!("{}", rx.iter().count());
}
```

```rust solution
use std::io;
use std::sync::mpsc::{self, Sender};

fn submit(tx: &Sender<(String, u64)>, worker: &str, n: u64) {
    tx.send((worker.to_string(), n)).unwrap();
}

fn digit_sum(mut n: u64) -> u64 {
    let mut s = 0;
    while n > 0 {
        s += n % 10;
        n /= 10;
    }
    s
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let (tx, rx) = mpsc::channel::<(String, u64)>();
    for line in input.lines() {
        let (w, n) = line.split_once(' ').unwrap();
        submit(&tx, w, n.trim().parse().unwrap());
    }
    drop(tx);
    let (mut jobs, mut total) = (0, 0);
    for (worker, n) in rx {
        let s = digit_sum(n);
        println!("{worker}: {n} -> {s}");
        jobs += 1;
        total += s;
    }
    println!("jobs {jobs}, total {total}");
}
```

```tests
in:
w1 123
w2 99
out:
w1: 123 -> 6
w2: 99 -> 18
jobs 2, total 24
---
in:
solo 0
out:
solo: 0 -> 0
jobs 1, total 0
---
in:
a 1000000007
b 5
a 11
out:
a: 1000000007 -> 8
b: 5 -> 5
a: 11 -> 2
jobs 3, total 15
```

<!-- explain -->
**Theory.** A channel is a queue: `send` moves the value in, and the receiver gets values in the order they were sent. `for (worker, n) in rx` keeps receiving until every `Sender` is gone, so `drop(tx)` is what lets the loop end; forgetting it would make a threaded program wait forever. With real threads each `submit` would run inside `thread::spawn(move || …)` with its own `tx.clone()`.

**Practice.** `send` returns a `Result` because the receiver may already be gone.
<!-- /task -->

<!-- task -->
## Shared counter with a lock

A web server counts visits in `Arc<Mutex<BTreeMap<String, u32>>>`. Each input line is a page path; give every line to a handler function `fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str)` holding its own `Arc` clone. Then print each page with its count (sorted), `distinct <n>` and `busiest <page>` (alphabetically first on ties), or `no visits` for empty input.

```rust starter
use std::collections::BTreeMap;
use std::io;
use std::sync::{Arc, Mutex};

fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str) {
    // your code here
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let stats = Arc::new(Mutex::new(BTreeMap::new()));
    for line in input.lines() {
        visit(&Arc::clone(&stats), line.trim());
    }
    println!("{:?}", stats.lock().unwrap());
}
```

```rust solution
use std::collections::BTreeMap;
use std::io;
use std::sync::{Arc, Mutex};

fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str) {
    let mut map = stats.lock().unwrap();
    *map.entry(page.to_string()).or_insert(0) += 1;
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let stats = Arc::new(Mutex::new(BTreeMap::new()));
    for line in input.lines() {
        visit(&Arc::clone(&stats), line.trim());
    }
    let map = stats.lock().unwrap();
    if map.is_empty() {
        println!("no visits");
        return;
    }
    for (page, n) in map.iter() {
        println!("{page} {n}");
    }
    println!("distinct {}", map.len());
    let best = map.iter().rev().max_by_key(|(_, n)| **n).unwrap();
    println!("busiest {}", best.0);
}
```

```tests
in:
/home
/shop
/home
out:
/home 2
/shop 1
distinct 2
busiest /home
---
in:
/b
/a
out:
/a 1
/b 1
distinct 2
busiest /a
---
in:
out:
no visits
```

<!-- explain -->
**Theory.** `Mutex` lets only one holder change the map at a time, and `Arc` shares the mutex between handlers (threads, in a real server). `lock()` returns a guard; when it goes out of scope at the end of `visit`, the lock is released automatically, so there is no unlock to forget.

**Practice.** The map is already sorted, so iterating it in reverse and taking `max_by_key` (which keeps the last maximum) picks the alphabetically first page among ties.
<!-- /task -->
