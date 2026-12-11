---
title: Errors and exceptions
level: intermediate
minutes: 30
summary: Result and Option instead of exceptions, the ? operator, your own error enum with Display, converting errors with From, Box<dyn Error>, and panics for bugs.
---

## Result instead of exceptions

Rust has no exceptions. A function that can fail returns `Result<T, E>`: either `Ok(value)` or `Err(error)`. A value that may be absent is an `Option<T>`: `Some(value)` or `None`. The compiler will not let you use the `T` inside without handling the other case, so a forgotten error check is a compile error rather than a crash in production.

<!-- diagram: exception-flow -->

```rust run
fn parse_age(text: &str) -> Result<u32, String> {
    let n: u32 = match text.trim().parse() {
        Ok(n) => n,
        Err(e) => return Err(format!("age {text:?}: {e}")),
    };
    if n > 150 {
        return Err(format!("age {n} out of range"));
    }
    Ok(n)
}

fn main() {
    for input in ["42", "abc", "200", "-3"] {
        match parse_age(input) {
            Ok(age) => println!("ok {age}"),
            Err(msg) => println!("error: {msg}"),
        }
    }
    println!("{}", parse_age("x").unwrap_or(0));
    println!("{}", parse_age("7").is_ok());
}
```
```output
ok 42
error: age "abc": invalid digit found in string
error: age 200 out of range
error: age "-3": invalid digit found in string
0
true
```

## The ? operator

Writing `match` around every call gets long. `expr?` means: if `expr` is `Ok(v)` (or `Some(v)`), continue with `v`; otherwise return the error from the current function right now. The function must itself return a `Result` (or `Option`) for `?` to work.

```rust run
use std::num::ParseIntError;

fn sum_line(line: &str) -> Result<i64, ParseIntError> {
    let mut total = 0;
    for part in line.split(',') {
        total += part.trim().parse::<i64>()?;
    }
    Ok(total)
}

fn first_even(values: &[i64]) -> Option<i64> {
    let v = values.iter().find(|v| *v % 2 == 0)?;
    Some(v * 10)
}

fn main() {
    println!("{:?}", sum_line("1, 2, 3"));
    println!("{:?}", sum_line("1, two, 3"));
    println!("{:?} {:?}", first_even(&[3, 4, 5]), first_even(&[1, 3]));
}
```
```output
Ok(6)
Err(ParseIntError { kind: InvalidDigit })
Some(40) None
```

## Your own error type

A `String` error is fine for small programs, but callers cannot tell kinds of failure apart. An `enum` lists each kind, can carry details, and implements `Display` (for the message) and `std::error::Error`. Implementing `From<OtherError>` lets `?` convert library errors into yours automatically.

```rust run
use std::fmt;
use std::num::ParseIntError;

#[derive(Debug)]
enum OrderError {
    BadQuantity(ParseIntError),
    OutOfStock { item: String, left: u32 },
}

impl fmt::Display for OrderError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            OrderError::BadQuantity(e) => write!(f, "bad quantity: {e}"),
            OrderError::OutOfStock { item, left } => write!(f, "only {left} {item} left"),
        }
    }
}

impl std::error::Error for OrderError {}

impl From<ParseIntError> for OrderError {
    fn from(e: ParseIntError) -> Self {
        OrderError::BadQuantity(e)
    }
}

fn order(item: &str, qty_text: &str, stock: u32) -> Result<u32, OrderError> {
    let qty: u32 = qty_text.parse()?;
    if qty > stock {
        return Err(OrderError::OutOfStock {
            item: item.to_string(),
            left: stock,
        });
    }
    Ok(stock - qty)
}

fn main() {
    for (item, qty) in [("rice", "3"), ("rice", "x"), ("salt", "9")] {
        match order(item, qty, 5) {
            Ok(left) => println!("{item}: {left} left"),
            Err(OrderError::OutOfStock { left, .. }) if left == 0 => println!("sold out"),
            Err(e) => println!("{item}: {e}"),
        }
    }
}
```
```output
rice: 2 left
rice: bad quantity: invalid digit found in string
salt: only 5 salt left
```

The `match` can single out one kind of error (with a guard, here) and print the rest through `Display`.

## Box<dyn Error> for applications

When you only need to report an error, not inspect it, return `Result<T, Box<dyn std::error::Error>>`. Any error type converts into it with `?`, and `"text".into()` makes one from a string. `main` may return such a `Result` too; an `Err` is printed to stderr and the program exits with code 1.

```rust run
use std::error::Error;

fn average(text: &str) -> Result<f64, Box<dyn Error>> {
    let mut nums = Vec::new();
    for part in text.split_whitespace() {
        nums.push(part.parse::<f64>()?);
    }
    if nums.is_empty() {
        return Err("no numbers".into());
    }
    Ok(nums.iter().sum::<f64>() / nums.len() as f64)
}

fn main() {
    for text in ["4 8 9", "", "1 x"] {
        match average(text) {
            Ok(avg) => println!("{avg:.2}"),
            Err(e) => println!("error: {e}"),
        }
    }
}
```
```output
7.00
error: no numbers
error: invalid float literal
```

## Panics are for bugs

`panic!` stops the program with a message: use it for situations that mean the code itself is wrong. `unwrap()` and `expect("why")` panic on `Err`/`None`; they are fine in quick scripts and tests, or where failure truly cannot happen, and `expect` documents why. Index out of range, integer overflow in debug builds and division by zero also panic.

```rust run
fn main() {
    let port: u16 = "8080".parse().expect("port is a constant");
    println!("port {port}");
    let scores = vec![90, 75];
    println!("before");
    let third = scores[2];
    println!("never printed {third}");
}
```
```output
port 8080
before

thread 'main' (1) panicked at ./main.rs:6:23:
index out of bounds: the len is 2 but the index is 2
```

The panic message goes to stderr and names the file and line. Prefer `get(2)` or a `Result` when the input comes from outside your program.

<!-- quiz -->
1. What does `value?` do when value is `Err(e)`?
   - [ ] Panics
   - [x] Returns the error from the current function
   - [ ] Ignores it
   > It converts the error with From if needed.
2. Why implement `From<ParseIntError>` for your error enum?
   - [x] So `?` converts parse errors automatically
   - [ ] To print it
   - [ ] It is required for every enum
   > Display handles printing.
3. When is `panic!` the right tool?
   - [ ] For bad user input
   - [x] For a bug, a state the code should never reach
   - [ ] For every error
   > Expected failures return Result.
4. What does `Box<dyn Error>` let a function return?
   - [x] Any error type
   - [ ] Only strings
   - [ ] Only IO errors
   > Good for applications that just report errors.
<!-- /quiz -->
