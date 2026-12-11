---
title: Exam: Interfaces and generics
---

<!-- quiz -->
1. What is a trait?
   - [x] A set of methods that types can implement
   - [ ] A kind of struct
   - [ ] A module
   > Like an interface, plus default methods.
2. What does `fn total(items: &[impl Priced])` require?
   - [x] All items are the same type that implements Priced
   - [ ] Items may be different types
   - [ ] Nothing
   > Mixed types need `&[Box<dyn Priced>]`.
3. What happens if a type implements a trait but not one of its default methods?
   - [ ] Compile error
   - [x] The default body is used
   - [ ] The method panics
   > Override only what differs.
<!-- /quiz -->

<!-- task -->
## Priced items

Define `trait Priced { fn price(&self) -> u64; fn label(&self) -> String; fn line(&self) -> String { … } }` where the default `line` returns `<label>: <price>`. Implement it for `Food { name, price }` (label is the name) and `Ticket { event, seats, each }` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Print each item's line, then `total <sum>`.

```rust starter
use std::io;

trait Priced {
    fn price(&self) -> u64;
    fn label(&self) -> String;
    fn line(&self) -> String {
        // your code here
        self.label()
    }
}

struct Food {
    name: String,
    price: u64,
}

struct Ticket {
    event: String,
    seats: u64,
    each: u64,
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let items: Vec<Box<dyn Priced>> = Vec::new();
    println!("{} {}", input.lines().count(), items.len());
}
```

```rust solution
use std::io;

trait Priced {
    fn price(&self) -> u64;
    fn label(&self) -> String;
    fn line(&self) -> String {
        format!("{}: {}", self.label(), self.price())
    }
}

struct Food {
    name: String,
    price: u64,
}

struct Ticket {
    event: String,
    seats: u64,
    each: u64,
}

impl Priced for Food {
    fn price(&self) -> u64 {
        self.price
    }
    fn label(&self) -> String {
        self.name.clone()
    }
}

impl Priced for Ticket {
    fn price(&self) -> u64 {
        self.seats * self.each
    }
    fn label(&self) -> String {
        format!("{} x{}", self.event, self.seats)
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut items: Vec<Box<dyn Priced>> = Vec::new();
    for line in input.lines() {
        let p: Vec<&str> = line.split_whitespace().collect();
        if p[0] == "food" {
            items.push(Box::new(Food {
                name: p[1].to_string(),
                price: p[2].parse().unwrap(),
            }));
        } else {
            items.push(Box::new(Ticket {
                event: p[1].to_string(),
                seats: p[2].parse().unwrap(),
                each: p[3].parse().unwrap(),
            }));
        }
    }
    for item in &items {
        println!("{}", item.line());
    }
    println!("total {}", items.iter().map(|i| i.price()).sum::<u64>());
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Theory.** The default `line` is written once in the trait and works for every implementer because it only calls the required methods. `Vec<Box<dyn Priced>>` stores different types side by side; each call is dispatched at run time to the right implementation.

**Practice.** `sum::<u64>()` needs the type because `sum` can produce several numeric types.
<!-- /task -->

<!-- task -->
## Generic largest

Write `fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T>`. The first input line is integers, the second decimals, the third words (any may be empty). For each print `largest: <value>` or `largest: none`.

```rust starter
use std::io;

fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T> {
    // your code here
    items.first().copied()
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let lines: Vec<&str> = input.lines().collect();
    let ints: Vec<i64> = lines[0]
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    println!("{:?}", largest(&ints));
}
```

```rust solution
use std::fmt::Display;
use std::io;

fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T> {
    let mut best = *items.first()?;
    for &item in items {
        if item > best {
            best = item;
        }
    }
    Some(best)
}

fn report<T: Display>(value: Option<T>) {
    match value {
        Some(v) => println!("largest: {v}"),
        None => println!("largest: none"),
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let lines: Vec<&str> = input.lines().collect();
    let line = |i: usize| lines.get(i).copied().unwrap_or("");
    let ints: Vec<i64> = line(0)
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    let floats: Vec<f64> = line(1)
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    let words: Vec<&str> = line(2).split_whitespace().collect();
    report(largest(&ints));
    report(largest(&floats));
    report(largest(&words));
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Theory.** The bound `T: PartialOrd + Copy` asks for exactly what the body uses: `>` to compare and copying values out of the slice. `&str` satisfies both, so the same function finds the alphabetically last word (lower case letters sort after upper case). A second generic function with `T: Display` prints any of the results.

**Practice.** `*items.first()?` returns `None` early for an empty slice.
<!-- /task -->
