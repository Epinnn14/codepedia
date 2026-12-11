---
title: Concurrency and async
level: advanced
minutes: 30
summary: Threads with spawn and join, moving data into threads, channels, Arc and Mutex, scoped threads, Send and Sync, and where async fits.
---

## Fearless concurrency

The ownership and borrowing rules from the previous lesson also apply across threads, so a data race is a compile error rather than a rare bug in production. Two marker traits carry this: a type is `Send` if it can move to another thread, and `Sync` if references to it can be shared between threads. `Rc` and `RefCell` are neither; `Arc` and `Mutex` are.

This page runs Rust as WebAssembly in the browser, which has **one thread**: `thread::spawn` cannot run here. The examples marked as code to read work with `cargo run`; the runnable ones show channels and locks, which behave the same on one thread.

<!-- diagram: event-loop -->

```rust
use std::thread;

fn main() {
    let words = vec!["alpha", "beta", "gamma"];
    let mut handles = Vec::new();
    for (i, w) in words.into_iter().enumerate() {
        // `move` gives each thread its own data
        handles.push(thread::spawn(move || format!("worker {i}: {}", w.len())));
    }
    for h in handles {
        println!("{}", h.join().unwrap()); // join waits and returns the closure's value
    }
}
```

Threads finish in any order, but joining the handles in a fixed order makes the output predictable. Without `move`, the closure would borrow `i` and `w`, and the compiler would reject it because the thread could outlive them.

## Channels

A channel passes values from producers to a consumer: `mpsc::channel()` returns a `Sender` (clone it for more producers) and a `Receiver`. Sending moves the value, so the sender cannot touch it afterwards. When every `Sender` is dropped, the receiver's loop ends.

```rust run
use std::sync::mpsc;

fn producer(id: u32, tx: mpsc::Sender<String>) {
    for n in 1..=2 {
        tx.send(format!("job {id}.{n}")).unwrap();
    }
} // tx dropped here

fn main() {
    let (tx, rx) = mpsc::channel();
    producer(1, tx.clone());
    producer(2, tx);
    for msg in rx {
        println!("{msg}");
    }
    println!("all senders gone");

    let (tx, rx) = mpsc::channel::<i32>();
    drop(tx);
    println!("{:?}", rx.recv());
}
```
```output
job 1.1
job 1.2
job 2.1
job 2.2
all senders gone
Err(RecvError)
```

With real threads, each `producer` call would be inside `thread::spawn(move || producer(1, tx1))`, and the messages from the two producers could interleave.

## Shared state: Arc and Mutex

When several threads must update the same value, wrap it in `Mutex<T>` (one holder at a time) and share the mutex with `Arc<T>` (an atomically counted `Rc`). `lock()` returns a guard; the lock is released when the guard is dropped, so you cannot forget to unlock.

```rust run
use std::collections::BTreeMap;
use std::sync::{Arc, Mutex};

fn record(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str) {
    let mut map = stats.lock().unwrap();
    *map.entry(page.to_string()).or_insert(0) += 1;
} // guard dropped: lock released

fn main() {
    let stats = Arc::new(Mutex::new(BTreeMap::new()));
    let worker = Arc::clone(&stats);
    for page in ["/home", "/shop", "/home"] {
        record(&worker, page);
    }
    println!(
        "{:?} refs={}",
        stats.lock().unwrap(),
        Arc::strong_count(&stats)
    );
    let guard = stats.lock().unwrap();
    println!("{:?}", stats.try_lock().is_err());
    drop(guard);
    println!("{:?}", stats.try_lock().is_ok());
}
```
```output
{"/home": 2, "/shop": 1} refs=2
true
true
```

`try_lock` fails while the guard is alive, which shows the lock is held. In threaded code, calling `lock()` twice on the same thread would block forever (a deadlock), so keep guards short-lived.

## Scoped threads and async

`thread::scope` lets threads borrow local data, because the scope guarantees they all finish before it returns. For thousands of waiting network tasks, **async** is the better fit: `async fn` returns a future, and a runtime such as Tokio drives many futures on a few threads. Async needs an external crate, so it is shown here only as code to read.

```rust
use std::thread;

fn main() {
    let data = vec![1, 2, 3, 4, 5, 6];
    let (left, right) = data.split_at(3);
    let (a, b) = thread::scope(|s| {
        let ha = s.spawn(|| left.iter().sum::<i32>()); // borrows `left`, no move needed
        let hb = s.spawn(|| right.iter().sum::<i32>());
        (ha.join().unwrap(), hb.join().unwrap())
    });
    println!("{a} + {b} = {}", a + b); // 6 + 15 = 21
}
```

```rust
// Cargo.toml: tokio = { version = "1", features = ["full"] }
#[tokio::main]
async fn main() {
    let (a, b) = tokio::join!(fetch("a"), fetch("b")); // both wait at the same time
    println!("{a} {b}");
}

async fn fetch(name: &str) -> String {
    tokio::time::sleep(std::time::Duration::from_millis(100)).await;
    format!("{name} done")
}
```

<!-- quiz -->
1. Why does `thread::spawn` usually need a `move` closure?
   - [x] The thread may outlive the local variables
   - [ ] For speed
   - [ ] It does not
   > thread::scope is the exception.
2. When does `for msg in rx` stop?
   - [ ] After one message
   - [x] When every Sender has been dropped
   - [ ] Never
   > Dropping senders closes the channel.
3. Why use `Arc` instead of `Rc` between threads?
   - [x] Arc counts atomically, so it is Send and Sync
   - [ ] Arc is faster
   - [ ] Rc cannot hold vectors
   > The compiler rejects Rc in spawn.
4. When is a Mutex lock released?
   - [ ] When you call unlock()
   - [x] When the guard returned by lock() is dropped
   - [ ] At program exit
   > There is no unlock method.
<!-- /quiz -->
