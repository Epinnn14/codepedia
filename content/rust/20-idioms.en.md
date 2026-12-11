---
title: Idioms and style
level: advanced
minutes: 25
summary: Option and Result combinators, if let and let-else, matches!, struct update syntax with Default, From and Into, newtypes, iterators instead of index loops, rustfmt and clippy.
---

## Option and Result combinators

Instead of nesting `match`, chain small methods: `map` transforms the inside value, `and_then` chains another fallible step, `unwrap_or` / `unwrap_or_else` give a fallback, `ok_or` turns an `Option` into a `Result`, and `filter` keeps a value only if it passes a test. `if let` handles one case; `let … else` handles the other case and leaves early.

```rust run
use std::collections::HashMap;

fn discount_for(code: &str) -> Option<u32> {
    let codes = HashMap::from([("HEMAT10", 10), ("MERDEKA", 17)]);
    codes.get(code.trim().to_uppercase().as_str()).copied()
}

fn final_price(price: u32, code: Option<&str>) -> u32 {
    let pct = code.and_then(discount_for).unwrap_or(0);
    price - price * pct / 100
}

fn first_word_len(text: &str) -> Result<usize, String> {
    let Some(word) = text.split_whitespace().next() else {
        return Err("empty text".to_string());
    };
    Ok(word.len())
}

fn main() {
    println!(
        "{} {} {}",
        final_price(100_000, Some(" hemat10")),
        final_price(100_000, Some("X")),
        final_price(100_000, None)
    );
    println!(
        "{:?} {:?}",
        first_word_len("  sate ayam"),
        first_word_len("   ")
    );
    let age = "17".parse::<u32>().ok().filter(|a| *a >= 18).map(|a| a * 2);
    println!("{age:?}");
    if let Some(p) = discount_for("merdeka") {
        println!("{p}%");
    }
    let ch = 'x';
    println!("{}", matches!(ch, 'a'..='z' | '_'));
}
```
```output
90000 100000 100000
Ok(4) Err("empty text")
None
17%
true
```

`code.and_then(discount_for)` passes a function by name where a closure is expected: if the code is present, look it up; either step may produce `None`.

## Constructing values

Implement or derive `Default` for sensible defaults, then use **struct update syntax** `..Default::default()` to set only what differs. Implement `From<X> for Y` and you get `x.into()` for free. A **newtype** (`struct Rupiah(u64);`) gives a plain number its own type, so you cannot pass a quantity where a price is expected.

```rust run
use std::fmt;

#[derive(Debug, Clone, Copy, PartialEq, PartialOrd)]
struct Rupiah(u64);

impl From<u64> for Rupiah {
    fn from(n: u64) -> Self {
        Rupiah(n)
    }
}

impl fmt::Display for Rupiah {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "Rp{}", self.0)
    }
}

#[derive(Debug)]
struct Config {
    host: String,
    port: u16,
    retries: u8,
    verbose: bool,
}

impl Default for Config {
    fn default() -> Self {
        Config {
            host: "localhost".into(),
            port: 8080,
            retries: 3,
            verbose: false,
        }
    }
}

fn charge(amount: Rupiah) -> String {
    format!("charged {amount}")
}

fn main() {
    let c = Config {
        verbose: true,
        port: 9000,
        ..Default::default()
    };
    println!("{c:?}");
    let price: Rupiah = 25_000.into();
    println!("{} {}", charge(price), price > Rupiah(20_000));
    // charge(3); // error: expected `Rupiah`, found integer
}
```
```output
Config { host: "localhost", port: 9000, retries: 3, verbose: true }
charged Rp25000 true
```

## Iterators over index loops

`for i in 0..v.len() { v[i] … }` checks bounds on every access and hides intent. Iterate directly (`for x in &v`), use `enumerate` when you need the position, `windows(2)` for neighbours, `chunks(n)` for groups, and `zip` to walk two lists together.

```rust run
fn main() {
    let temps = [29, 31, 30, 33, 35, 34];
    let rises = temps.windows(2).filter(|w| w[1] > w[0]).count();
    println!("rises: {rises}");
    for (day, pair) in temps.chunks(2).enumerate() {
        println!("day {}: {:?}", day + 1, pair);
    }
    let hottest = temps
        .iter()
        .enumerate()
        .max_by_key(|&(_, t)| t)
        .map(|(i, _)| i + 1);
    println!("hottest reading #{}", hottest.unwrap());

    let label = if temps.iter().all(|&t| t < 36) {
        "no heat alert"
    } else {
        "heat alert"
    };
    println!("{label}");
    let s: String = ["a", "b", "c"].join("-");
    println!("{s}");
}
```
```output
rises: 3
day 1: [29, 31]
day 2: [30, 33]
day 3: [35, 34]
hottest reading #5
no heat alert
a-b-c
```

## Tooling sets the style

- `cargo fmt` (rustfmt) formats everything the same way, so style is never a code-review topic.
- `cargo clippy` adds hundreds of lints that catch non-idiomatic code: needless `clone`, `len() == 0` instead of `is_empty()`, manual loops that could be iterators.
- Names: `snake_case` for functions and variables, `CamelCase` for types and traits, `SCREAMING_SNAKE_CASE` for constants.
- Return `Result` for expected failures, keep `unwrap` for tests and impossible cases, and prefer borrowing (`&str`, `&[T]`) in parameters.

<!-- quiz -->
1. What does `opt.and_then(f)` do when opt is `Some(x)`?
   - [x] Returns f(x), which is itself an Option
   - [ ] Always returns Some
   - [ ] Panics
   > map would wrap the result again.
2. What does `..Default::default()` in a struct literal do?
   - [x] Fills every field not written with its default
   - [ ] Resets the struct
   - [ ] Nothing
   > Struct update syntax.
3. Why wrap a price in `struct Rupiah(u64)`?
   - [ ] To make it faster
   - [x] So the type system stops mixing prices with other numbers
   - [ ] Required by Display
   > The newtype costs nothing at run time.
4. Which tool points out non-idiomatic Rust?
   - [ ] cargo fmt
   - [x] cargo clippy
   - [ ] cargo doc
   > fmt only formats.
<!-- /quiz -->
