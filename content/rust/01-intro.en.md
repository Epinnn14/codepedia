---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What Rust is for, fn main and println!, macros, how the compiler explains errors, and what a panic is.
---

## What Rust is

Rust is a compiled systems language: it is as fast as C and C++ and has no garbage collector, yet it rules out whole classes of bugs (use after free, data races, null pointer crashes) **at compile time**, through its ownership rules. It is used for browsers (parts of Firefox), operating systems, command-line tools, game engines, web back ends and WebAssembly.

On this page your program is compiled by the real `rustc` built for WebAssembly and run in your browser. The compiler is strict, and its error messages are famously helpful: read them, they usually tell you exactly how to fix the problem.

<!-- diagram: how-code-runs -->

## Your first program

A Rust program starts in `fn main()`. `println!` prints a line; the `!` means it is a **macro**, code that is expanded at compile time, which is how `println!` can check its format string. `{}` in the format string is replaced by the next argument.

```rust run
fn main() {
    println!("hello what can we build now?");
    let year = 2026;
    println!("{} lessons in {}", 20, year);
    println!("{year} is also fine inside the braces");
    print!("no newline, ");
    println!("then one");
}
```
```output
hello what can we build now?
20 lessons in 2026
2026 is also fine inside the braces
no newline, then one
```

Statements end with `;`. `let` creates a variable (lesson 2). Names inside the braces (`{year}`) are captured directly, which keeps long format strings readable.

## Comments

`//` comments run to the end of the line. `///` above an item is a **doc comment**: `cargo doc` turns it into documentation, and code inside it can even be run as a test.

## Compile errors

The compiler checks types, ownership and much more before anything runs. When it refuses, it points at the exact place and often suggests the fix.

```rust run
/// Adds tax to a price in rupiah.
fn with_tax(price: u32) -> u32 {
    price + price * 11 / 100
}

fn main() {
    println!("start");
    let total: u32 = with_tax("12500");
    println!("{total}");
}
```
```output
[0m[1m[38;5;9merror[E0308][0m[0m[1m: mismatched types[0m
[0m [0m[0m[1m[38;5;12m--> [0m[0m./main.rs:8:31[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;12m8[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0m    let total: u32 = with_tax("12500");[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                      [0m[0m[1m[38;5;12m--------[0m[0m [0m[0m[1m[38;5;9m^^^^^^^[0m[0m [0m[0m[1m[38;5;9mexpected `u32`, found `&str`[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                      [0m[0m[1m[38;5;12m|[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                      [0m[0m[1m[38;5;12marguments to this function are incorrect[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;10mnote[0m[0m: function defined here[0m
[0m [0m[0m[1m[38;5;12m--> [0m[0m./main.rs:2:4[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;12m2[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0mfn with_tax(price: u32) -> u32 {[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m    [0m[0m[1m[38;5;10m^^^^^^^^[0m[0m [0m[0m[1m[38;5;12m----------[0m
```

Read the message from the top: the error code (`E0308`, look it up with `rustc --explain E0308`), the line and column, the conflicting types, and the hint. Notice that `start` is not printed: nothing runs until the program compiles.

## Panics

Some problems are found only while running, such as indexing past the end of a vector. Rust then **panics**: it stops and prints a message with the file and line. Output printed before the panic stays.

```rust run
fn main() {
    let scores = vec![90, 85];
    println!("start");
    let third = scores[2];
    println!("{third}");
}
```
```output
start

thread 'main' (1) panicked at ./main.rs:4:23:
index out of bounds: the len is 2 but the index is 2
```

## Running Rust on your computer

Install Rust with **rustup** (rustup.rs). Then `cargo new hello` creates a project, `cargo run` builds and runs it, `cargo build --release` makes an optimised executable, `cargo fmt` formats the code and `cargo clippy` suggests improvements. Cargo is the build tool and package manager in one; libraries ("crates") come from crates.io.

<!-- quiz -->
1. What does the `!` in `println!` mean?
   - [x] It is a macro
   - [ ] It panics
   - [ ] It is unsafe
   > Macros are expanded at compile time.
2. Where does a Rust program start?
   - [x] In `fn main()`
   - [ ] At the first line
   - [ ] In lib.rs
   > Binaries start at main.
3. What happens when code panics?
   - [ ] It is a compile error
   - [x] The program stops with a message; earlier output stays
   - [ ] It is ignored
   > Panics are for bugs and impossible states.
4. Which tool builds, runs and manages dependencies?
   - [ ] rustc
   - [x] cargo
   - [ ] rustfmt
   > cargo calls rustc for you.
<!-- /quiz -->
