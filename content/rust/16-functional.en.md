---
title: Functional programming
level: advanced
minutes: 30
summary: Closures and what they capture, the Fn, FnMut and FnOnce traits, iterator adapters like map, filter and fold, laziness, collect, and returning closures.
---

## Closures

A closure `|x| x * 2` is an anonymous function that can **capture** variables from where it is written. Rust picks the least powerful capture that works: borrow, mutable borrow, or move. Each closure implements one of three traits:

- `Fn`: only reads what it captured, callable many times.
- `FnMut`: changes captured state, so the caller must hold it mutably.
- `FnOnce`: consumes what it captured, callable once.

`move |…|` forces the closure to take ownership, which is needed when it outlives the current function.

```rust run
fn apply_twice(f: impl Fn(i32) -> i32, x: i32) -> i32 {
    f(f(x))
}

fn make_adder(n: i32) -> impl Fn(i32) -> i32 {
    move |x| x + n
}

fn make_counter() -> impl FnMut() -> u32 {
    let mut count = 0;
    move || {
        count += 1;
        count
    }
}

fn main() {
    let tax = 11;
    let with_tax = |price: i32| price + price * tax / 100;
    println!("{}", with_tax(10_000));
    println!("{}", apply_twice(|x| x * 3, 2));
    let add5 = make_adder(5);
    println!("{}", apply_twice(&add5, 1));

    let mut next = make_counter();
    println!("{} {} {}", next(), next(), next());

    let name = String::from("Rina");
    let greet = move || format!("hi {name}");
    println!("{}", greet());
}
```
```output
11100
18
11
1 2 3
hi Rina
```

## Iterator pipelines

`iter()` borrows each element, `into_iter()` takes ownership, `iter_mut()` lends each element mutably. Adapters such as `map`, `filter`, `enumerate`, `zip`, `take`, `skip`, `chain` build a pipeline; **nothing runs** until a consumer such as `collect`, `sum`, `count`, `fold`, `for` or `any` pulls items through. The compiler turns the pipeline into a loop as fast as a hand-written one.

<!-- diagram: pipeline -->

```rust run
fn main() {
    let prices = [12_000, 5_000, 18_000, 7_500, 30_000];
    let cheap: Vec<i32> = prices.iter().copied().filter(|&p| p < 15_000).collect();
    let total: i32 = prices.iter().sum();
    let doubled: Vec<i32> = prices.iter().map(|p| p * 2).take(2).collect();
    println!("{cheap:?} {total} {doubled:?}");

    let max_pos = prices
        .iter()
        .enumerate()
        .max_by_key(|(_, p)| **p)
        .map(|(i, _)| i);
    println!(
        "{max_pos:?} {} {}",
        prices.iter().any(|&p| p > 25_000),
        prices.iter().all(|&p| p > 0)
    );

    let names = ["Ana", "Budi", "Cici"];
    let ages = [21, 34, 28];
    let joined: Vec<String> = names
        .iter()
        .zip(ages)
        .map(|(n, a)| format!("{n}:{a}"))
        .collect();
    println!("{}", joined.join(", "));

    let product = (1..=5).fold(1u64, |acc, n| acc * n);
    let evens: Vec<u32> = (1..).filter(|n| n % 2 == 0).take(4).collect();
    println!("{product} {evens:?}");
}
```
```output
[12000, 5000, 7500] 72500 [24000, 10000]
Some(4) true true
Ana:21, Budi:34, Cici:28
120 [2, 4, 6, 8]
```

`(1..)` is infinite, which is fine because `take(4)` stops pulling after four items. `max_by_key` returns the **last** maximum when there are ties; `min_by_key` returns the first minimum.

## Collect into anything

`collect()` builds whichever collection the type annotation asks for: `Vec`, `String`, `HashMap`, `BTreeMap`, `HashSet`. Collecting an iterator of `Result`s into `Result<Vec<_>, _>` stops at the first error, which is a neat way to parse a whole list.

```rust run
use std::collections::BTreeMap;

fn main() {
    let words = ["apple", "avocado", "banana", "blueberry", "cherry"];
    let by_letter: BTreeMap<char, usize> = words.iter().fold(BTreeMap::new(), |mut m, w| {
        *m.entry(w.chars().next().unwrap()).or_insert(0) += 1;
        m
    });
    println!("{by_letter:?}");

    let initials: String = words
        .iter()
        .map(|w| w.chars().next().unwrap().to_ascii_uppercase())
        .collect();
    println!("{initials}");

    let good: Result<Vec<i32>, _> = "3 1 4".split(' ').map(str::parse::<i32>).collect();
    let bad: Result<Vec<i32>, _> = "3 x 4".split(' ').map(str::parse::<i32>).collect();
    println!("{good:?} {}", bad.is_err());

    let mut scores = vec![70, 85, 90];
    scores.iter_mut().for_each(|s| *s += 5);
    let (pass, fail): (Vec<i32>, Vec<i32>) = scores.into_iter().partition(|&s| s >= 80);
    println!("{pass:?} {fail:?}");
}
```
```output
{'a': 2, 'b': 2, 'c': 1}
AABBC
Ok([3, 1, 4]) true
[90, 95] [75]
```

## Storing closures

Every closure has its own unnamed type, so a collection of different closures stores them as `Box<dyn Fn(…) -> …>`. Plain functions coerce to the same type.

```rust run
fn shout(s: &str) -> String {
    s.to_uppercase()
}

fn main() {
    let suffix = String::from("!");
    let steps: Vec<(&str, Box<dyn Fn(&str) -> String>)> = vec![
        ("trim", Box::new(|s| s.trim().to_string())),
        ("shout", Box::new(shout)),
        ("excite", Box::new(move |s| format!("{s}{suffix}"))),
    ];
    let mut text = String::from("  hello rust ");
    for (name, step) in &steps {
        text = step(&text);
        println!("{name:<6} -> {text:?}");
    }
}
```
```output
trim   -> "hello rust"
shout  -> "HELLO RUST"
excite -> "HELLO RUST!"
```

<!-- quiz -->
1. Which trait does a closure that changes a captured counter implement?
   - [ ] `Fn`
   - [x] `FnMut`
   - [ ] None
   > Fn only reads.
2. When does `prices.iter().map(f)` call `f`?
   - [ ] Immediately for every item
   - [x] Only when a consumer like collect or sum pulls items
   - [ ] Never
   > Iterators are lazy.
3. What does collecting `Iterator<Item = Result<i32, E>>` into `Result<Vec<i32>, E>` do on an error?
   - [ ] Skips it
   - [x] Stops and returns that Err
   - [ ] Panics
   > All-or-nothing parsing.
4. Why does `make_adder` use `move |x| x + n`?
   - [x] The closure outlives the function, so it must own n
   - [ ] For speed
   - [ ] Style
   > Borrowing a local that is gone would not compile.
<!-- /quiz -->
