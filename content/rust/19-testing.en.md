---
title: Testing and debugging
level: advanced
minutes: 25
summary: Unit tests with #[test] and cargo test, assert!, assert_eq! and assert_ne!, tests that return Result, should_panic, debugging with dbg! and {:#?}, and reading compiler errors.
---

## Tests live next to the code

Rust's test runner is built into Cargo. A test is a function marked `#[test]`, usually inside a `#[cfg(test)] mod tests` block at the bottom of the same file; `cfg(test)` means the block is compiled only for `cargo test`. Because the module is a child, tests can reach private functions with `use super::*;`.

```rust
pub fn discount(price: u64, percent: u64) -> u64 {
    price - price * percent / 100
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn ten_percent() {
        assert_eq!(discount(50_000, 10), 45_000);
    }

    #[test]
    fn zero_percent_keeps_price() {
        assert_eq!(discount(1_000, 0), 1_000, "no discount should change nothing");
    }

    #[test]
    #[should_panic(expected = "subtract with overflow")]
    fn over_one_hundred_panics() {
        discount(100, 150);
    }
}
```

```text
$ cargo test
running 3 tests
test tests::ten_percent ... ok
test tests::zero_percent_keeps_price ... ok
test tests::over_one_hundred_panics - should panic ... ok

test result: ok. 3 passed; 0 failed; 0 ignored
```

`assert_eq!(left, right)` prints both values when they differ, which is why it beats `assert!(a == b)`. An optional extra argument adds a message. `cargo test discount` runs only tests whose name contains "discount".

## Tests that return Result

A test may return `Result<(), E>`; returning `Err` fails it. Then `?` works inside the test, which keeps parsing-heavy tests short. The browser runner has no `cargo test`, so the runnable example calls the test functions from `main` and reports the same way.

```rust run
fn parse_rgb(hex: &str) -> Result<(u8, u8, u8), String> {
    let h = hex.strip_prefix('#').ok_or("missing #")?;
    if h.len() != 6 {
        return Err(format!("expected 6 digits, got {}", h.len()));
    }
    let part = |i: usize| u8::from_str_radix(&h[i..i + 2], 16).map_err(|e| e.to_string());
    Ok((part(0)?, part(2)?, part(4)?))
}

fn parses_white() -> Result<(), String> {
    let rgb = parse_rgb("#ffffff")?;
    if rgb != (255, 255, 255) {
        return Err(format!("got {rgb:?}"));
    }
    Ok(())
}

fn rejects_short() -> Result<(), String> {
    match parse_rgb("#fff") {
        Err(e) if e.contains("6 digits") => Ok(()),
        other => Err(format!("expected a length error, got {other:?}")),
    }
}

fn parses_teal() -> Result<(), String> {
    let rgb = parse_rgb("#008080")?;
    if rgb != (0, 128, 129) {
        return Err(format!("left: {rgb:?}, right: (0, 128, 129)"));
    }
    Ok(())
}

fn main() {
    let tests: [(&str, fn() -> Result<(), String>); 3] = [
        ("parses_white", parses_white),
        ("rejects_short", rejects_short),
        ("parses_teal", parses_teal),
    ];
    let mut failed = 0;
    for (name, test) in tests {
        match test() {
            Ok(()) => println!("test {name} ... ok"),
            Err(e) => {
                failed += 1;
                println!("test {name} ... FAILED: {e}");
            }
        }
    }
    println!("{} passed; {failed} failed", tests.len() - failed);
}
```
```output
test parses_white ... ok
test rejects_short ... ok
test parses_teal ... FAILED: left: (0, 128, 128), right: (0, 128, 129)
2 passed; 1 failed
```

`parses_teal` fails on purpose: the expected value has a typo (129 instead of 128). A failing test means either the code or the test is wrong, and reading the two values side by side tells you which.

## Debugging

- `dbg!(expr)` prints the file, line, expression and value to stderr, then returns the value, so it can wrap any sub-expression.
- `{:#?}` pretty-prints a Debug value over several lines.
- Compiler errors have codes such as `E0382`; `rustc --explain E0382` prints a full explanation with examples.

```rust run
#[derive(Debug)]
struct Order {
    id: u32,
    items: Vec<&'static str>,
}

fn main() {
    let qty = 3;
    let total = dbg!(qty * 12_000) + 2_000;
    println!("total {total}");
    let order = Order {
        id: 7,
        items: vec!["tea", "cake"],
    };
    println!("{order:#?}");
}
```
```output
total 38000
Order {
    id: 7,
    items: [
        "tea",
        "cake",
    ],
}
[./main.rs:9:17] qty * 12_000 = 36000
```

`dbg!` output goes to stderr, so it appears after the normal output here; remove it before committing, just like a stray print.

<!-- quiz -->
1. What does `#[cfg(test)]` on the tests module do?
   - [x] Compiles it only for `cargo test`
   - [ ] Runs it at startup
   - [ ] Hides it from Git
   > Release builds do not include tests.
2. Why prefer `assert_eq!(a, b)` over `assert!(a == b)`?
   - [x] It prints both values when they differ
   - [ ] It is faster
   - [ ] It never fails
   > You see the actual value immediately.
3. What lets you use `?` inside a test?
   - [x] Returning `Result<(), E>` from the test
   - [ ] #[should_panic]
   - [ ] Nothing, it is not allowed
   > An Err fails the test.
4. Where does `dbg!` print?
   - [ ] stdout
   - [x] stderr, with file and line
   - [ ] A log file
   > And it returns the value.
<!-- /quiz -->
