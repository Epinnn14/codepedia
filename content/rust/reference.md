# Rust reference

One short, complete program per concept. The Reference page shows these side by side with other languages.

## hello
```rust
fn main() {
    println!("hello what can we build now?");
}
```

## comment
```rust
//! A crate-level doc comment.

/// Doc comments (///) document the next item.
fn area(w: u32, h: u32) -> u32 {
    w * h // a comment runs to the end of the line
}

fn main() {
    /* a block comment
    can span lines */
    println!("{}", area(2, 3));
}
```

## variable
```rust
fn main() {
    let count = 3; // immutable by default
    let mut total = count;
    total += 1;
    let name = "Sari";
    let price = 12_500.0; // inferred f64
    println!("{count} {total} {name} {price}");
}
```

## constant
```rust
const MAX_USERS: u32 = 100;
const TAX_RATE: f64 = 0.11;
static APP_NAME: &str = "shop";

fn main() {
    let limit = 5; // a plain let cannot be reassigned either
    println!("{MAX_USERS} {TAX_RATE} {APP_NAME} {limit}");
}
```

## types
```rust
fn main() {
    let age: i32 = 25; // also i8, i16, i64, u8, u32, u64, usize
    let price: f64 = 4.5; // also f32
    let ok: bool = true;
    let initial: char = 'S';
    let name: &str = "Sari"; // borrowed text; String is owned text
    let maybe: Option<i32> = None; // no null: absence is an Option
    println!("{age} {price} {ok} {initial} {name} {maybe:?}");
}
```

## convert
```rust
fn main() {
    let n: i32 = "42".parse().unwrap();
    let x: f64 = "3.5".parse().unwrap();
    let s = 99.to_string();
    let whole = 7.9_f64 as i32; // truncates
    let small = u8::try_from(300).is_err(); // checked conversion
    println!(
        "{} {} {s}! {whole} {} {small}",
        n + 1,
        x * 2.0,
        7.9_f64.round()
    );
}
```

## arithmetic
```rust
fn main() {
    println!("{} {} {}", 7 + 2, 7 - 2, 7 * 2);
    println!("{} {} {} {}", 7 / 2, 7 % 2, 7.0 / 2.0, 2_i32.pow(10));
    println!("{:?} {}", 255_u8.checked_add(1), 255_u8.wrapping_add(1));
}
```

## logic
```rust
fn main() {
    let (a, b) = (5, 9);
    println!("{} {} {}", a < b, a == b, a != b);
    println!("{} {} {}", a > 0 && b > 0, a > 6 || b > 6, !(a > b));
}
```

## format
```rust
fn main() {
    let (name, price, qty) = ("tea", 4.5, 3);
    println!("{name:<6}|{qty:>4}|{:8.2}|{qty:03}", price * qty as f64);
    let text = format!("{name} x{qty}");
    println!("{text} {:?} {:#x}", "quoted", 255);
}
```

## string-ops
```rust
fn main() {
    let s = "  Hello, World  ";
    let t = s.trim();
    println!("{} {} {}", t.to_uppercase(), t.len(), t.contains("World"));
    println!(
        "{} {:?}",
        t.replace("World", "Rust"),
        t.split(", ").collect::<Vec<_>>()
    );
    println!(
        "{} {:?} {}",
        &t[0..5],
        t.find('W'),
        t.chars().rev().collect::<String>()
    );
}
```

## read-line
```rust
use std::io;

fn main() {
    let mut line = String::new();
    io::stdin().read_line(&mut line).unwrap();
    let name = line.trim();
    println!("hello {name}");

    // the rest of the input, all at once
    let rest = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<i32> = rest
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    println!("{nums:?}");
}
```

## if
```rust
fn main() {
    let score = 72;
    if score >= 85 {
        println!("A");
    } else if score >= 70 {
        println!("B");
    } else {
        println!("C");
    }
    let label = if score >= 60 { "pass" } else { "fail" }; // if is an expression
    println!("{label}");
}
```

## match
```rust
fn main() {
    let command = "stop";
    match command {
        "start" | "go" => println!("starting"),
        "stop" => println!("stopping"),
        other => println!("unknown {other}"),
    }
    let size = match 42 {
        0 => "none",
        1..=9 => "small",
        n if n % 2 == 0 => "big and even",
        _ => "big",
    };
    println!("{size}");
}
```

## for-range
```rust
fn main() {
    for i in 0..3 {
        print!("{i} "); // 0 1 2
    }
    for i in (0..=10).step_by(5) {
        print!("{i} "); // 0 5 10
    }
    for i in (1..=3).rev() {
        print!("{i} "); // 3 2 1
    }
    println!();
}
```

## for-each
```rust
fn main() {
    let fruits = ["apple", "banana", "cherry"];
    for fruit in &fruits {
        println!("{fruit}");
    }
    for (i, fruit) in fruits.iter().enumerate() {
        println!("{i}: {fruit}");
    }
}
```

## while
```rust
fn main() {
    let mut n = 3;
    while n > 0 {
        println!("{n}");
        n -= 1;
    }
    let mut tries = 0;
    let found = loop {
        tries += 1;
        if tries * tries > 20 {
            break tries; // loop can return a value
        }
    };
    println!("{found}");
}
```

## function
```rust
fn greet(name: &str, greeting: &str) -> String {
    format!("{greeting}, {name}!") // last expression is returned
}

fn min_max(values: &[i32]) -> (i32, i32) {
    (*values.iter().min().unwrap(), *values.iter().max().unwrap())
}

fn main() {
    println!("{}", greet("Sari", "Hi"));
    let (lo, hi) = min_max(&[3, 9, 4]);
    println!("{lo} {hi}");
}
```

## lambda
```rust
fn main() {
    let square = |x: i32| x * x;
    let offset = 10;
    let shift = move |x: i32| x + offset; // captures offset
    let mut nums = vec![3, 1, 2];
    nums.sort_by(|a, b| b.cmp(a));
    println!("{} {} {nums:?}", square(5), shift(1));
}
```

## list
```rust
fn main() {
    let mut nums = vec![3, 1, 4];
    nums.push(1);
    println!("{} {} {:?}", nums[0], nums.len(), nums.last());
    println!("{:?} {:?}", nums.get(10), &nums[1..3]);
    nums.remove(0);
    println!("{nums:?}");
}
```

## list-ops
```rust
fn main() {
    let mut nums = vec![5, 2, 8, 2];
    nums.sort();
    nums.dedup();
    println!(
        "{nums:?} {} {:?}",
        nums.contains(&8),
        nums.iter().position(|&n| n == 5)
    );
    let doubled: Vec<i32> = nums.iter().map(|n| n * 2).collect();
    let total: i32 = nums.iter().sum();
    println!("{doubled:?} {total} {:?}", nums.iter().max());
}
```

## map
```rust
use std::collections::BTreeMap;

fn main() {
    let mut ages = BTreeMap::new(); // sorted keys; HashMap is unordered
    ages.insert("Sari", 25);
    ages.insert("Budi", 30);
    *ages.entry("Sari").or_insert(0) += 1;
    println!(
        "{:?} {:?} {}",
        ages.get("Sari"),
        ages.get("Ana"),
        ages.contains_key("Budi")
    );
    for (name, age) in &ages {
        println!("{name} {age}");
    }
}
```

## set
```rust
use std::collections::BTreeSet;

fn main() {
    let a: BTreeSet<i32> = [1, 2, 3].into_iter().collect();
    let b: BTreeSet<i32> = [2, 3, 4].into_iter().collect();
    println!("{:?}", a.intersection(&b).collect::<Vec<_>>());
    println!("{:?}", a.union(&b).collect::<Vec<_>>());
    println!(
        "{:?} {}",
        a.difference(&b).collect::<Vec<_>>(),
        a.contains(&1)
    );
}
```

## class
```rust
#[derive(Debug)]
struct Account {
    owner: String,
    balance: u64,
}

impl Account {
    fn new(owner: &str) -> Self {
        Account {
            owner: owner.to_string(),
            balance: 0,
        }
    }

    fn deposit(&mut self, amount: u64) {
        self.balance += amount;
    }
}

fn main() {
    let mut acc = Account::new("Sari");
    acc.deposit(50_000);
    println!("{} {} {acc:?}", acc.owner, acc.balance);
}
```

## interface
```rust
trait Shape {
    fn area(&self) -> f64;
    fn describe(&self) -> String {
        format!("area {:.2}", self.area()) // default method
    }
}

struct Circle(f64);
struct Square(f64);

impl Shape for Circle {
    fn area(&self) -> f64 {
        3.14159 * self.0 * self.0
    }
}

impl Shape for Square {
    fn area(&self) -> f64 {
        self.0 * self.0
    }
}

fn main() {
    let shapes: Vec<Box<dyn Shape>> = vec![Box::new(Circle(1.0)), Box::new(Square(2.0))];
    for s in &shapes {
        println!("{}", s.describe());
    }
}
```

## generic
```rust
fn largest<T: PartialOrd + Copy>(items: &[T]) -> T {
    let mut best = items[0];
    for &item in items {
        if item > best {
            best = item;
        }
    }
    best
}

struct Pair<T> {
    first: T,
    second: T,
}

fn main() {
    println!("{} {}", largest(&[3, 9, 4]), largest(&['a', 'z', 'm']));
    let p = Pair {
        first: "x",
        second: "y",
    };
    println!("{} {}", p.first, p.second);
}
```

## error
```rust
use std::num::ParseIntError;

fn double(text: &str) -> Result<i32, ParseIntError> {
    let n: i32 = text.trim().parse()?; // ? returns the error early
    Ok(n * 2)
}

fn main() {
    match double("21") {
        Ok(v) => println!("ok {v}"),
        Err(e) => println!("error: {e}"),
    }
    match double("abc") {
        Ok(v) => println!("ok {v}"),
        Err(e) => println!("error: {e}"),
    }
}
```

## raise
```rust
fn withdraw(balance: u64, amount: u64) -> Result<u64, String> {
    if amount > balance {
        return Err(format!("only {balance} available"));
    }
    Ok(balance - amount)
}

fn main() {
    println!("{:?}", withdraw(100, 30));
    println!("{:?}", withdraw(100, 300));
    // panic!("bug") stops the program: reserve it for impossible states
}
```

## import
```rust
use std::collections::HashMap;
use std::fmt::Write as _;

mod geometry {
    pub fn area(w: f64, h: f64) -> f64 {
        w * h
    }
}

use geometry::area;

fn main() {
    let mut counts = HashMap::new();
    counts.insert("a", 1);
    let mut out = String::new();
    write!(out, "{} {}", area(2.0, 3.0), counts["a"]).unwrap();
    println!("{out}");
}
```

## file
```rust
use std::fs;
use std::io::{BufRead, BufReader};

fn main() -> std::io::Result<()> {
    fs::write("notes.txt", "first\nsecond\n")?;
    let text = fs::read_to_string("notes.txt")?;
    print!("{text}");
    for line in BufReader::new(fs::File::open("notes.txt")?).lines() {
        println!("line: {}", line?);
    }
    Ok(())
}
```

## json
```rust
// Cargo.toml: serde = { version = "1", features = ["derive"] }, serde_json = "1"
use serde::{Deserialize, Serialize};

#[derive(Serialize, Deserialize, Debug)]
struct Profile {
    name: String,
    tags: Vec<String>,
    active: bool,
}

fn main() {
    let p = Profile { name: "Sari".into(), tags: vec!["a".into(), "b".into()], active: true };
    let text = serde_json::to_string(&p).unwrap();
    println!("{text}");
    let back: Profile = serde_json::from_str(&text).unwrap();
    println!("{:?}", back.tags);
}
```

## map-filter
```rust
fn main() {
    let nums = [1, 2, 3, 4, 5, 6];
    let squares: Vec<i32> = nums.iter().map(|n| n * n).collect();
    let evens: Vec<i32> = nums.iter().copied().filter(|n| n % 2 == 0).collect();
    let total = nums.iter().fold(0, |acc, n| acc + n);
    println!("{squares:?} {evens:?} {total}");
}
```

## reference
```rust
fn main() {
    let a = vec![1, 2, 3];
    let b = a.clone(); // deep copy: both own their data
    let c = &a; // borrow: c points at a
    println!("{b:?} {c:?}");
    let d = a; // move: a can no longer be used
    println!("{d:?}");
    let mut e = vec![1];
    let f = &mut e; // one mutable borrow at a time
    f.push(2);
    println!("{e:?}");
}
```

## concurrent
```rust
use std::sync::{mpsc, Arc, Mutex};
use std::thread;

fn main() {
    let counter = Arc::new(Mutex::new(0));
    let (tx, rx) = mpsc::channel();
    let mut handles = Vec::new();
    for id in 0..3 {
        let counter = Arc::clone(&counter);
        let tx = tx.clone();
        handles.push(thread::spawn(move || {
            *counter.lock().unwrap() += 1;
            tx.send(id * 10).unwrap();
        }));
    }
    drop(tx);
    for h in handles {
        h.join().unwrap();
    }
    let mut got: Vec<i32> = rx.iter().collect();
    got.sort();
    println!("{} {got:?}", *counter.lock().unwrap());
}
```

## assert
```rust
fn add(a: i32, b: i32) -> i32 {
    a + b
}

fn main() {
    assert_eq!(add(2, 3), 5, "2 + 3 should be 5");
    assert!(add(-1, 1) == 0);
    println!("all checks pass");
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn adds() {
        assert_eq!(add(1, 1), 2); // run with `cargo test`
    }
}
```
