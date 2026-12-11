---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. Which function signature allows `?` on a `ParseIntError` inside it?
   - [ ] `fn f() -> i32`
   - [x] `fn f() -> Result<i32, ParseIntError>`
   - [ ] `fn f()`
   > The function must return a compatible Result.
2. What is `unwrap_or(0)` on `Err(e)`?
   - [ ] A panic
   - [x] `0`
   - [ ] `e`
   > It supplies a fallback.
3. What does `map_err` change?
   - [ ] The Ok value
   - [x] The Err value
   - [ ] Both
   > Use it to turn a library error into your own message or type.
<!-- /quiz -->

<!-- task -->
## Config validator

Each line is `key=value`. Parse it with `fn parse_line(line: &str) -> Result<(String, u16), ConfigError>` where `ConfigError` is an enum with `MissingEquals`, `EmptyKey` and `BadNumber(String)`, implementing `Display` as `missing '='`, `empty key` and `bad number '<value>'`. Values must fit in `u16`. Print `<key> = <value>` or `line <n>: <error>`, numbering lines from 1.

```rust starter
use std::fmt;
use std::io;

enum ConfigError {
    MissingEquals,
    EmptyKey,
    BadNumber(String),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        // your code here
        write!(f, "error")
    }
}

fn parse_line(line: &str) -> Result<(String, u16), ConfigError> {
    Err(ConfigError::MissingEquals)
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for (i, line) in input.lines().enumerate() {
        if let Err(e) = parse_line(line) {
            println!("line {}: {e}", i + 1);
        }
    }
}
```

```rust solution
use std::fmt;
use std::io;

enum ConfigError {
    MissingEquals,
    EmptyKey,
    BadNumber(String),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            ConfigError::MissingEquals => write!(f, "missing '='"),
            ConfigError::EmptyKey => write!(f, "empty key"),
            ConfigError::BadNumber(v) => write!(f, "bad number '{v}'"),
        }
    }
}

fn parse_line(line: &str) -> Result<(String, u16), ConfigError> {
    let (key, value) = line.split_once('=').ok_or(ConfigError::MissingEquals)?;
    let key = key.trim();
    if key.is_empty() {
        return Err(ConfigError::EmptyKey);
    }
    let value = value.trim();
    let n = value
        .parse::<u16>()
        .map_err(|_| ConfigError::BadNumber(value.to_string()))?;
    Ok((key.to_string(), n))
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for (i, line) in input.lines().enumerate() {
        match parse_line(line) {
            Ok((key, value)) => println!("{key} = {value}"),
            Err(e) => println!("line {}: {e}", i + 1),
        }
    }
}
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number '70000'
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number 'x'
line 3: bad number '-1'
```

<!-- explain -->
**Theory.** An error enum names every way the function can fail, and `Display` turns each into a message. `ok_or` converts the `Option` from `split_once` into a `Result`, and `map_err` replaces the library's `ParseIntError` with our variant, so `?` works on both. 70000 does not fit in `u16` (max 65535), so parsing fails.

**Practice.** Keep `parse_line` free of printing; `main` decides how to report.
<!-- /task -->

<!-- task -->
## Safe division chain

Each line is a start number followed by divisors, all integers. Divide the start by each divisor in turn with integer division. Use `checked_div` and `?` inside `fn chain(nums: &[i64]) -> Option<i64>`; print the result or `undefined` if any divisor is zero. A line with a word that is not a number prints `invalid`.

```rust starter
use std::io;

fn chain(nums: &[i64]) -> Option<i64> {
    // your code here
    nums.first().copied()
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let nums: Vec<i64> = line
            .split_whitespace()
            .map(|w| w.parse().unwrap())
            .collect();
        println!("{:?}", chain(&nums));
    }
}
```

```rust solution
use std::io;

fn chain(nums: &[i64]) -> Option<i64> {
    let (first, rest) = nums.split_first()?;
    let mut acc = *first;
    for d in rest {
        acc = acc.checked_div(*d)?;
    }
    Some(acc)
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parsed: Result<Vec<i64>, _> =
            line.split_whitespace().map(|w| w.parse::<i64>()).collect();
        match parsed {
            Err(_) => println!("invalid"),
            Ok(nums) => match chain(&nums) {
                Some(v) => println!("{v}"),
                None => println!("undefined"),
            },
        }
    }
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Theory.** `checked_div` returns `None` instead of panicking when the divisor is zero; `?` on an `Option` stops the chain right there. Collecting `Result`s into `Result<Vec<_>, _>` rejects the whole line at the first bad word. Integer division truncates toward zero, so -9 / 2 is -4.

**Practice.** `split_first` separates the start number from the divisors and returns `None` for an empty slice.
<!-- /task -->
