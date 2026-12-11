---
title: Modules and packages
level: intermediate
minutes: 20
summary: Modules with mod, privacy with pub, paths with use, self and super, splitting into files, crates and Cargo.toml, and dependencies from crates.io.
---

## Modules

A `mod name { … }` block groups related code and creates a namespace. Items inside are **private** by default: only the module and its children can see them. Mark items `pub` to export them. A `pub struct` with private fields can only be built through its public functions, which is how Rust enforces invariants.

```rust run
mod shop {
    pub mod money {
        pub fn rupiah(n: u64) -> String {
            let digits = n.to_string();
            let mut out = String::new();
            for (i, ch) in digits.chars().enumerate() {
                if i > 0 && (digits.len() - i) % 3 == 0 {
                    out.push('.');
                }
                out.push(ch);
            }
            format!("Rp{out}")
        }
    }

    pub struct Cart {
        items: Vec<(String, u64)>,
    }

    impl Cart {
        pub fn new() -> Self {
            Cart { items: Vec::new() }
        }
        pub fn add(&mut self, name: &str, price: u64) {
            self.items.push((name.to_string(), price));
        }
        pub fn total(&self) -> u64 {
            self.items.iter().map(|(_, p)| p).sum()
        }
        pub fn summary(&self) -> String {
            format!(
                "{} items, {}",
                self.items.len(),
                money::rupiah(self.total())
            )
        }
    }
}

use shop::money::rupiah;
use shop::Cart;

fn main() {
    let mut cart = Cart::new();
    cart.add("rice", 65_000);
    cart.add("oil", 38_500);
    println!("{}", cart.summary());
    println!("{}", rupiah(1_250_000));
    // cart.items.clear(); // error: field `items` is private
}
```
```output
2 items, Rp103.500
Rp1.250.000
```

## Paths and use

Items are named by paths: `crate::shop::Cart` from the crate root, `self::` from the current module, `super::` from the parent. `use` brings a path into scope so you can write the short name; `use std::collections::{HashMap, HashSet};` imports several at once, and `as` renames.

```rust run
use std::collections::BTreeMap as Sorted;
use std::fmt::Write;

mod grading {
    const PASS: u32 = 70;

    pub fn letter(score: u32) -> char {
        match score {
            90.. => 'A',
            80..=89 => 'B',
            s if s >= PASS => 'C',
            _ => 'D',
        }
    }

    pub mod report {
        pub fn line(name: &str, score: u32) -> String {
            format!("{name}: {} ({})", score, super::letter(score))
        }
    }
}

fn main() {
    let mut scores = Sorted::new();
    scores.insert("Budi", 68);
    scores.insert("Ana", 91);
    let mut out = String::new();
    for (name, score) in &scores {
        writeln!(out, "{}", grading::report::line(name, *score)).unwrap();
    }
    print!("{out}");
}
```
```output
Ana: 91 (A)
Budi: 68 (D)
```

## Files, crates and Cargo

In a real project each module usually lives in its own file. `mod shop;` in `main.rs` tells the compiler to read `src/shop.rs` (or `src/shop/mod.rs`). A **crate** is one compilation unit, a binary (`src/main.rs`) or a library (`src/lib.rs`); a **package** is a folder with a `Cargo.toml` that builds one or more crates.

```text
my_shop/
├── Cargo.toml
└── src/
    ├── main.rs      // mod shop;  use shop::Cart;
    ├── shop.rs      // pub mod money;  pub struct Cart …
    └── shop/
        └── money.rs // pub fn rupiah(…)
```

Dependencies from [crates.io](https://crates.io) go in `Cargo.toml`, and `cargo add serde` writes the line for you. `cargo build`, `cargo run` and `cargo test` download, compile and run everything. The browser runner here compiles a single `main.rs` without external crates, so the examples use only the standard library.

```toml
[package]
name = "my_shop"
version = "0.1.0"
edition = "2021"

[dependencies]
serde = { version = "1", features = ["derive"] }
```

<!-- quiz -->
1. What is the default visibility of an item inside `mod`?
   - [ ] Public
   - [x] Private to the module and its children
   - [ ] Visible to the whole crate
   > Use `pub` to export.
2. What does `super::letter` refer to?
   - [x] `letter` in the parent module
   - [ ] A superclass method
   - [ ] The crate root
   > `crate::` starts at the root.
3. Where does `mod shop;` in main.rs look for code?
   - [x] `src/shop.rs` or `src/shop/mod.rs`
   - [ ] crates.io
   - [ ] Cargo.toml
   > Declaring the module pulls in the file.
4. Why keep struct fields private behind `pub fn`s?
   - [ ] Speed
   - [x] So outside code cannot break the type’s invariants
   - [ ] It is required
   > Only the module’s functions can change them.
<!-- /quiz -->
