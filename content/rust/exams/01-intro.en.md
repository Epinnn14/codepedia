---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. Where does a Rust program start running?
   - [x] At `fn main()`
   - [ ] At the first line of the file
   - [ ] At `mod main`
   > Every binary crate has a main function.
2. Why does `println!` end with `!`?
   - [x] It is a macro
   - [ ] It may fail
   - [ ] It is unsafe
   > Macros check the format string at compile time.
3. What happens when code indexes past the end of a vector?
   - [ ] It reads garbage memory
   - [x] It panics with an index-out-of-bounds message
   - [ ] It returns 0
   > Output printed before the panic stays.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line and print exactly three lines: `Hello, <name>!`, `Welcome to Rust.` and `<name> has <n> letters.` where `n` counts characters, not bytes.

```rust starter
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();
    // your code here
    println!("{name}");
}
```

```rust solution
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();
    println!("Hello, {name}!");
    println!("Welcome to Rust.");
    println!("{name} has {} letters.", name.chars().count());
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Rust.
Sari has 4 letters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Rust.
Budi Santoso has 12 letters.
---
in:
Zoë
out:
Hello, Zoë!
Welcome to Rust.
Zoë has 3 letters.
```

<!-- explain -->
**Theory.** `read_line` appends the line including its newline to a `String`; `trim()` removes it and returns a `&str`. `len()` counts UTF-8 bytes, so `ë` would count twice; `chars().count()` counts characters.

**Practice.** Named arguments like `{name}` read a variable in scope; expressions such as `name.chars().count()` need a positional `{}`.
<!-- /task -->

<!-- task -->
## Name in a box

Read a name and print it inside a box: a line of `+`, then `-` repeated (characters + 2) times, then `+`; the line `| <name> |`; and the first line again.

```rust starter
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();
    // your code here
    println!("| {name} |");
}
```

```rust solution
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();
    let edge = format!("+{}+", "-".repeat(name.chars().count() + 2));
    println!("{edge}");
    println!("| {name} |");
    println!("{edge}");
}
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
Rust
out:
+------+
| Rust |
+------+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Theory.** `"-".repeat(n)` builds a new `String` with the piece repeated `n` times. Counting characters keeps the box straight for names with accents.

**Practice.** Build the edge once with `format!` and print it twice instead of repeating the expression.
<!-- /task -->
