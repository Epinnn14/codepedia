---
title: Exam: Functional programming
---

<!-- quiz -->
1. What does `(1..=4).map(|x| x * x).sum::<u32>()` return?
   - [ ] 10
   - [x] 30
   - [ ] 16
   > 1 + 4 + 9 + 16.
2. What does `filter` receive for an iterator over `&i32`?
   - [ ] `i32`
   - [x] `&&i32`
   - [ ] `&mut i32`
   > filter borrows each item, so patterns like `|&&x|` appear.
3. Which closure trait lets a closure be called many times while changing captured state?
   - [ ] `Fn`
   - [x] `FnMut`
   - [ ] `FnOnce`
   > FnOnce can be called only once.
<!-- /quiz -->

<!-- task -->
## Order pipeline

Each line is `customer amount status`. Using iterator methods (no explicit `for` loop over the orders), print: the total of `paid` orders, the number of `cancelled` orders, the largest single paid order as `<customer> <amount>` (first one on ties), and the customers with paid orders, unique and sorted, joined by commas (`none` if there are none). Print each answer on its own line with the labels `paid total`, `cancelled`, `largest` (or `largest none`) and `customers`.

```rust starter
use std::io;

struct Order<'a> {
    customer: &'a str,
    amount: u64,
    status: &'a str,
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let orders: Vec<Order> = input
        .lines()
        .map(|l| {
            let p: Vec<&str> = l.split_whitespace().collect();
            Order {
                customer: p[0],
                amount: p[1].parse().unwrap(),
                status: p[2],
            }
        })
        .collect();
    // your code here
    println!("{}", orders.len());
}
```

```rust solution
use std::collections::BTreeSet;
use std::io;

struct Order<'a> {
    customer: &'a str,
    amount: u64,
    status: &'a str,
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let orders: Vec<Order> = input
        .lines()
        .map(|l| {
            let p: Vec<&str> = l.split_whitespace().collect();
            Order {
                customer: p[0],
                amount: p[1].parse().unwrap(),
                status: p[2],
            }
        })
        .collect();
    let paid: Vec<&Order> = orders.iter().filter(|o| o.status == "paid").collect();
    println!("paid total {}", paid.iter().map(|o| o.amount).sum::<u64>());
    println!(
        "cancelled {}",
        orders.iter().filter(|o| o.status == "cancelled").count()
    );
    let biggest = paid.iter().rev().max_by_key(|o| o.amount);
    match biggest {
        Some(o) => println!("largest {} {}", o.customer, o.amount),
        None => println!("largest none"),
    }
    let names: BTreeSet<&str> = paid.iter().map(|o| o.customer).collect();
    let list: Vec<&str> = names.into_iter().collect();
    println!(
        "customers {}",
        if list.is_empty() {
            "none".to_string()
        } else {
            list.join(",")
        }
    );
}
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Theory.** Each answer is one pipeline: `filter` then `sum`, `filter` then `count`, `map` then `collect` into a `BTreeSet` for unique sorted names. `max_by_key` returns the **last** maximum on ties, so iterating in reverse with `rev()` makes it return the first one.

**Practice.** Collect the paid orders once as references (`Vec<&Order>`) and reuse them instead of filtering three times.
<!-- /task -->

<!-- task -->
## Function composer

The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build a `Vec<Box<dyn Fn(i64) -> i64>>` from the steps, then fold `x` through them, printing `<step> -> <value>` after each. Unknown steps print `skip <step>` and are left out.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let x: i64 = lines.next().unwrap().trim().parse().unwrap();
    let steps: Vec<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    let mut fns: Vec<(&str, Box<dyn Fn(i64) -> i64>)> = Vec::new();
    // your code here
    println!("{x} {}", steps.len());
}
```

```rust solution
use std::io;

fn make(step: &str) -> Option<Box<dyn Fn(i64) -> i64>> {
    let (name, arg) = step.split_once(':').unwrap_or((step, ""));
    let n: Option<i64> = arg.parse().ok();
    match (name, n) {
        ("add", Some(n)) => Some(Box::new(move |v| v + n)),
        ("mul", Some(n)) => Some(Box::new(move |v| v * n)),
        ("neg", None) => Some(Box::new(|v: i64| -v)),
        ("sq", None) => Some(Box::new(|v: i64| v * v)),
        _ => None,
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let x: i64 = lines.next().unwrap().trim().parse().unwrap();
    let steps: Vec<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    let mut fns: Vec<(&str, Box<dyn Fn(i64) -> i64>)> = Vec::new();
    for step in steps {
        match make(step) {
            Some(f) => fns.push((step, f)),
            None => println!("skip {step}"),
        }
    }
    let result = fns.iter().fold(x, |v, (name, f)| {
        let next = f(v);
        println!("{name} -> {next}");
        next
    });
    println!("result {result}");
}
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Theory.** Every closure has its own type, so a list of different closures stores them boxed as `Box<dyn Fn(i64) -> i64>`. `move |v| v + n` copies `n` into the closure, which must outlive `make`. `fold` threads one value through all steps: it starts with `x` and replaces it with each step's result.

**Practice.** Matching the tuple `(name, n)` rejects `add` without a valid number and `neg` with one in a single place.
<!-- /task -->
