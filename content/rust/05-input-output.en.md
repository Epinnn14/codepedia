---
title: Input and output
level: beginner
minutes: 20
summary: Formatting with println! and format specifiers, reading lines from stdin, parsing safely, reading until the input ends, and writing to stderr.
---

## Output

`println!` and `print!` write to standard output, `eprintln!` to standard error. Format specifiers go inside the braces: `{:>10}` right-aligns in 10 characters, `{:<10}` left-aligns, `{:.2}` shows two decimals, `{:?}` uses the Debug form, `{:#?}` pretty-prints it.

```rust run
fn main() {
    let items = [("Coffee", 18000), ("Croissant", 22500), ("Water", 5000)];
    let mut total = 0;
    for (name, price) in items {
        println!("{name:<10}{price:>8}");
        total += price;
    }
    println!("{:<10}{:>8}", "Total", total);
    println!("{:?}", items[0]);
    println!("{:.1}%", 11.0);
}
```
```output
Coffee       18000
Croissant    22500
Water         5000
Total        45500
("Coffee", 18000)
11.0%
```

## Reading a line

`std::io::stdin().read_line(&mut buffer)` appends the next line (including its newline) to a `String` and returns how many bytes it read: `0` means the input has ended. The call returns a `Result`, so it is followed by `.unwrap()` or `?` (lesson 13). Trim the newline before parsing.

```rust run stdin="Sari\n24\n"
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();

    let mut age = String::new();
    io::stdin().read_line(&mut age).unwrap();
    match age.trim().parse::<u32>() {
        Ok(age) => println!("Hi {name}, next year you will be {}", age + 1),
        Err(_) => println!("Hi {name}, '{}' is not an age", age.trim()),
    }
}
```
```output
Hi Sari, next year you will be 25
```

`match` on the `Result` handles both outcomes: a valid number, or an error for anything else. Shadowing (`let name = name.trim();`) keeps one clean name for the trimmed text.

## Reading until the input ends

`io::stdin().lines()` is an iterator over all lines, each a `Result<String>`. The loop ends when the input does. For speed with large inputs, `io::stdin().lock()` avoids re-locking on every line, and `read_to_string` reads everything at once.

```rust run stdin="4 8 15\n16 23\nforty-two 42\n"
use std::io;

fn main() {
    let mut sum = 0;
    let mut count = 0;
    for line in io::stdin().lines() {
        let line = line.unwrap();
        for word in line.split_whitespace() {
            if let Ok(n) = word.parse::<i64>() {
                sum += n;
                count += 1;
            }
        }
    }
    let average = if count > 0 {
        sum as f64 / count as f64
    } else {
        0.0
    };
    println!("{count} numbers, sum {sum}, average {average:.2}");
}
```
```output
6 numbers, sum 108, average 18.00
```

`if let Ok(n) = …` runs the block only when parsing succeeded, a compact way to skip bad words.

## Reporting problems

`eprintln!` writes to standard error, which stays visible when the normal output is redirected to a file. On this page it appears after the normal output.

```rust run stdin="Sari 85 92 78\nBudi 70 x\nCici 100\n"
use std::io::{self, Read};

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    for line in input.lines() {
        let mut parts = line.split_whitespace();
        let Some(name) = parts.next() else { continue };
        let scores: Result<Vec<u32>, _> = parts.map(|p| p.parse::<u32>()).collect();
        match scores {
            Ok(s) if !s.is_empty() => {
                let avg = s.iter().sum::<u32>() as f64 / s.len() as f64;
                println!("{name}: {avg:.1}");
            }
            _ => eprintln!("skipping {name}: not all scores are numbers"),
        }
    }
}
```
```output
Sari: 85.0
Cici: 100.0
skipping Budi: not all scores are numbers
```

Collecting an iterator of `Result`s into `Result<Vec<_>, _>` stops at the first error, so one bad score rejects the whole line. `let … else` (Rust 1.65) binds a value or leaves the loop iteration.

<!-- quiz -->
1. What does `read_line` return at the end of the input?
   - [ ] An error
   - [x] Ok(0)
   - [ ] Ok("")
   > Zero bytes read means end of input.
2. Why trim before parsing a line?
   - [x] read_line keeps the newline
   - [ ] For speed
   - [ ] parse requires uppercase
   > "42\n" does not parse as a number.
3. Which macro writes to standard error?
   - [ ] `println!`
   - [x] `eprintln!`
   - [ ] `panic!`
   > Use it for diagnostics.
4. What does `{:>10}` do?
   - [x] Right-aligns in 10 characters
   - [ ] Shows 10 decimals
   - [ ] Prints 10 times
   > `<` left, `^` centre.
<!-- /quiz -->
