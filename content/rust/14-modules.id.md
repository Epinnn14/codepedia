---
title: Modul dan paket
level: intermediate
minutes: 20
summary: Modul dengan mod, privasi dengan pub, path dengan use, self dan super, memecah ke beberapa file, crate dan Cargo.toml, serta dependensi dari crates.io.
---

## Modul

Blok `mod nama { … }` mengelompokkan kode yang berkaitan dan membuat namespace. Item di dalamnya **privat** secara bawaan: hanya modul itu dan anak-anaknya yang bisa melihatnya. Tandai item dengan `pub` untuk mengekspornya. `pub struct` dengan field privat hanya bisa dibuat lewat fungsi publiknya, dan dengan cara itulah Rust menjaga invarian.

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

## Path dan use

Item dinamai dengan path: `crate::shop::Cart` dari akar crate, `self::` dari modul saat ini, `super::` dari induknya. `use` membawa sebuah path ke dalam cakupan sehingga kamu bisa menulis nama pendeknya; `use std::collections::{HashMap, HashSet};` mengimpor beberapa sekaligus, dan `as` mengganti nama.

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

## File, crate, dan Cargo

Di proyek nyata setiap modul biasanya berada di file-nya sendiri. `mod shop;` di `main.rs` memberi tahu compiler untuk membaca `src/shop.rs` (atau `src/shop/mod.rs`). **Crate** adalah satu unit kompilasi, berupa biner (`src/main.rs`) atau pustaka (`src/lib.rs`); **package** adalah folder dengan `Cargo.toml` yang membangun satu crate atau lebih.

```text
my_shop/
├── Cargo.toml
└── src/
    ├── main.rs      // mod shop;  use shop::Cart;
    ├── shop.rs      // pub mod money;  pub struct Cart …
    └── shop/
        └── money.rs // pub fn rupiah(…)
```

Dependensi dari [crates.io](https://crates.io) ditulis di `Cargo.toml`, dan `cargo add serde` menuliskan barisnya untukmu. `cargo build`, `cargo run`, dan `cargo test` mengunduh, mengompilasi, dan menjalankan semuanya. Runner di browser ini mengompilasi satu `main.rs` tanpa crate eksternal, jadi contohnya hanya memakai pustaka standar.

```toml
[package]
name = "my_shop"
version = "0.1.0"
edition = "2021"

[dependencies]
serde = { version = "1", features = ["derive"] }
```

<!-- quiz -->
1. Apa visibilitas bawaan sebuah item di dalam `mod`?
   - [ ] Publik
   - [x] Privat bagi modul itu dan anak-anaknya
   - [ ] Terlihat oleh seluruh crate
   > Pakai `pub` untuk mengekspor.
2. Apa yang dirujuk `super::letter`?
   - [x] `letter` di modul induk
   - [ ] Method superclass
   - [ ] Akar crate
   > `crate::` dimulai dari akar.
3. Di mana `mod shop;` di main.rs mencari kode?
   - [x] `src/shop.rs` atau `src/shop/mod.rs`
   - [ ] crates.io
   - [ ] Cargo.toml
   > Mendeklarasikan modul menarik file-nya.
4. Mengapa field struct dibuat privat di balik `pub fn`?
   - [ ] Kecepatan
   - [x] Agar kode luar tidak bisa merusak invarian tipe itu
   - [ ] Wajib
   > Hanya fungsi modul itu yang bisa mengubahnya.
<!-- /quiz -->
