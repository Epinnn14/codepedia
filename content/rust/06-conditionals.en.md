---
title: Making decisions
level: beginner
minutes: 25
summary: if and else as expressions, match with literals, ranges, guards and bindings, exhaustive matching, Option, and if let and let else.
---

## if and else

Conditions need no parentheses but braces are required, and the condition must be a `bool`. `if` is an expression, so it can produce a value directly.

```rust run
fn grade(score: u32) -> &'static str {
    if score >= 85 {
        "A"
    } else if score >= 70 {
        "B"
    } else if score >= 55 {
        "C"
    } else {
        "D"
    }
}

fn main() {
    for s in [92, 70, 54] {
        println!("{s} {}", grade(s));
    }
}
```
```output
92 A
70 B
54 D
```

## match

`match` compares a value against **patterns** from top to bottom and runs the first arm that fits. Patterns can be literals, alternatives (`|`), ranges (`1..=9`), and bindings with a guard (`n if n < 0`). The compiler requires matches to be **exhaustive**: every possible value must be covered, often by a final `_` arm.

```rust run
fn describe(n: i32) -> String {
    match n {
        0 => "zero".to_string(),
        1 | 2 | 3 => "a few".to_string(),
        4..=9 => "several".to_string(),
        x if x < 0 => format!("negative ({x})"),
        _ => "many".to_string(),
    }
}

fn main() {
    for n in [0, 2, 7, -4, 100] {
        println!("{n}: {}", describe(n));
    }
    let day = "Sunday";
    let kind = match day {
        "Saturday" | "Sunday" => "weekend",
        _ => "weekday",
    };
    println!("{day} is a {kind}");
}
```
```output
0: zero
2: a few
7: several
-4: negative (-4)
100: many
Sunday is a weekend
```

Remove the `_` arm from `describe` and the compiler reports exactly which values are not covered (`i32::MIN..=-1` and `10..=i32::MAX`, adjusted for the guard). Exhaustiveness is what makes `match` safe to refactor.

## Option: a value or nothing

Rust has no `null`. A value that may be missing has type `Option<T>`: either `Some(value)` or `None`. You must handle `None` before using the value, usually with `match`, `if let`, or methods such as `unwrap_or`.

```rust run
fn find_price(item: &str) -> Option<u32> {
    match item {
        "tea" => Some(5000),
        "cake" => Some(18000),
        _ => None,
    }
}

fn main() {
    for item in ["tea", "soup"] {
        match find_price(item) {
            Some(p) => println!("{item} costs {p}"),
            None => println!("no {item} today"),
        }
    }
    if let Some(p) = find_price("cake") {
        println!("cake with tax: {}", p * 111 / 100);
    }
    println!("{}", find_price("soup").unwrap_or(0));
}
```
```output
tea costs 5000
no soup today
cake with tax: 19980
0
```

## let else and early returns

`let Some(x) = value else { return … };` binds the value or leaves the function. It keeps the normal path unindented, like guard clauses in other languages.

```rust run
fn shipping(zone: &str, kg: f64) -> Result<u32, String> {
    let base = match zone {
        "local" => 10_000,
        "island" => 25_000,
        other => return Err(format!("unknown zone {other}")),
    };
    if kg <= 0.0 {
        return Err("weight must be positive".to_string());
    }
    Ok(if kg > 5.0 { base + 15_000 } else { base })
}

fn first_word_len(text: &str) -> usize {
    let Some(word) = text.split_whitespace().next() else {
        return 0;
    };
    word.chars().count()
}

fn main() {
    println!(
        "{:?} {:?} {:?}",
        shipping("local", 2.0),
        shipping("island", 8.0),
        shipping("moon", 1.0)
    );
    println!(
        "{} {}",
        first_word_len("hello world"),
        first_word_len("   ")
    );
}
```
```output
Ok(10000) Ok(40000) Err("unknown zone moon")
5 0
```

<!-- quiz -->
1. What must a `match` cover?
   - [ ] At least one case
   - [x] Every possible value
   - [ ] Only the true cases
   > `_` catches everything else.
2. What replaces null in Rust?
   - [x] `Option<T>`
   - [ ] `0`
   - [ ] `void`
   > Some(value) or None.
3. What does `n if n < 0 =>` in a match do?
   - [x] Binds the value to n and matches only negatives
   - [ ] Creates a loop
   - [ ] Is invalid
   > This is a guard.
4. What does `let Some(w) = x else { return 0; };` do when x is None?
   - [ ] Panics
   - [x] Runs the else block, which must leave
   - [ ] Sets w to 0
   > The else block must diverge (return, break, continue, panic).
<!-- /quiz -->
