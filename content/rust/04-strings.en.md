---
title: Strings and text
level: beginner
minutes: 20
summary: String and &str, UTF-8 and chars, common string methods, building text with format! and push_str, and why you cannot index a string by position.
---

## String and &str

Rust has two main text types. `&str` is a **string slice**: a borrowed view of UTF-8 text owned by someone else (string literals are `&'static str`). `String` is an **owned**, growable buffer. Functions usually take `&str` (any text can be borrowed as one) and return `String` when they create new text.

```rust run
fn shout(text: &str) -> String {
    format!("{}!", text.to_uppercase())
}

fn main() {
    let literal: &str = "hai";
    let mut owned = String::from("Sari");
    owned.push_str(" Dewi");
    owned.push('!');
    println!("{} {} {}", shout(literal), shout(&owned), owned.len());
}
```
```output
HAI! SARI DEWI!! 10
```

`&owned` borrows the `String` as a `&str`. `format!` works like `println!` but returns a `String`.

## UTF-8, bytes and chars

Strings are UTF-8: `len()` counts **bytes**, and a character can take one to four bytes. That is why `text[0]` does not compile: a byte position may fall inside a character. Use `chars()` to walk characters, `chars().count()` to count them, and slices like `&text[0..3]` only at known character boundaries.

```rust run
fn main() {
    let word = "kopi☕";
    println!("{} {}", word.len(), word.chars().count());
    for (i, c) in "héllo".char_indices() {
        print!("{i}:{c} ");
    }
    println!();
    let first: char = word.chars().next().unwrap();
    let last = word.chars().last().unwrap();
    println!("{first} {last} {}", &word[0..4]);
    let reversed: String = "stressed".chars().rev().collect();
    println!("{reversed}");
}
```
```output
7 5
0:h 1:é 3:l 4:l 5:o 
k ☕ kopi
desserts
```

## Useful methods

| Method | What it does |
| --- | --- |
| `trim()`, `trim_start()`, `trim_end()` | removes surrounding whitespace |
| `to_uppercase()`, `to_lowercase()` | changes case (returns a `String`) |
| `contains`, `starts_with`, `ends_with` | tests for text |
| `find(pat)` | byte position as `Option<usize>` |
| `split(pat)`, `split_whitespace()`, `lines()` | iterators over pieces |
| `replace(a, b)`, `repeat(n)` | new strings |
| `parse::<T>()` | text to a number or other type |

```rust run
fn main() {
    let raw = "  Nasi Goreng, Mie Ayam, Sate  ";
    let menu: Vec<&str> = raw.trim().split(", ").collect();
    println!("{menu:?} {}", menu.len());
    println!("{}", menu.join(" | "));
    println!(
        "{} {:?} {:?}",
        raw.contains("Sate"),
        raw.find("Mie"),
        raw.find("Soto")
    );
    let words: Vec<&str> = "  a   b c ".split_whitespace().collect();
    println!("{words:?} {} {}", "a-b-c".replace('-', "/"), "ab".repeat(3));
}
```
```output
["Nasi Goreng", "Mie Ayam", "Sate"] 3
Nasi Goreng | Mie Ayam | Sate
true Some(15) None
["a", "b", "c"] a/b/c ababab
```

`collect()` gathers an iterator into a collection; the type annotation `Vec<&str>` tells it which. The pieces are `&str` slices that **borrow** from `raw`, so no text is copied.

## Building strings

`format!` builds a `String` from pieces; `push_str` and `push` append to a `mut String`; `+` joins a `String` with a `&str` (consuming the left side). Format specifiers control width and alignment: `{:<8}` left, `{:>8}` right, `{:^8}` centred, `{:08.2}` zero-padded with two decimals.

```rust run
fn main() {
    let mut out = String::new();
    for i in 1..=3 {
        out.push_str(&format!("row {i};"));
    }
    out += " done";
    println!("{out}");

    let name = "tea";
    let price = 4500.5;
    println!("[{name:<8}] [{price:>10.2}] [{:^7}] [{:05}]", "mid", 42);
    let greeting = String::from("Hello, ") + name + "!";
    println!("{greeting}");
}
```
```output
row 1;row 2;row 3; done
[tea     ] [   4500.50] [  mid  ] [00042]
Hello, tea!
```

<!-- quiz -->
1. Which type should a function usually take for text it only reads?
   - [ ] `String`
   - [x] `&str`
   - [ ] `Vec<char>`
   > Both String and literals can be borrowed as &str.
2. Why does `"héllo"[1]` not compile?
   - [ ] Strings are immutable
   - [x] A byte position may fall inside a UTF-8 character
   - [ ] Indexes start at 1
   > Use chars() or char_indices().
3. What does `"kopi☕".len()` count?
   - [ ] Characters
   - [x] Bytes
   - [ ] Words
   > chars().count() counts characters.
4. What does `format!` return?
   - [ ] Nothing; it prints
   - [x] A `String`
   - [ ] A `&str`
   > It is println! without printing.
<!-- /quiz -->
