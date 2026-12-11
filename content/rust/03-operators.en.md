---
title: Operators and expressions
level: beginner
minutes: 15
summary: Arithmetic, integer overflow and the checked and wrapping methods, comparison, boolean logic, if as an expression, and why almost everything in Rust is an expression.
---

## Arithmetic

`+ - * / %` need both sides of the **same type**: `i32 + i64` does not compile. Integer division truncates toward zero; `%` keeps the sign of the left side and `rem_euclid` gives a non-negative result. Floats have methods: `powi`, `sqrt`, `abs`, `round`, `floor`.

```rust run
fn main() {
    let (a, b) = (17, 5);
    println!("{} {} {} {} {}", a + b, a - b, a * b, a / b, a % b);
    println!("{} {} {}", -17 / 5, -17 % 5, (-17_i32).rem_euclid(5));
    println!(
        "{} {} {:.4}",
        2_i32.pow(10),
        2.0_f64.powi(10),
        2.0_f64.sqrt()
    );
    println!("{}", 0.1 + 0.2);
}
```
```output
22 12 85 3 2
-3 -2 3
1024 1024 1.4142
0.30000000000000004
```

`{:.4}` prints four decimals. Writing `2_i32` gives a literal its type directly.

## Overflow

In debug builds (like this page), integer overflow **panics** instead of wrapping silently; release builds wrap. When overflow is possible, say what you want: `checked_add` returns an `Option` (`None` on overflow), `wrapping_add` wraps, `saturating_add` stops at the limit.

```rust run
fn main() {
    let max: u8 = 250;
    println!("{:?} {:?}", max.checked_add(5), max.checked_add(10));
    println!("{} {}", max.wrapping_add(10), max.saturating_add(10));
    let step: u8 = 10;
    println!("{}", max + step);
}
```
```output
[0m[1m[38;5;9merror[0m[0m[1m: this arithmetic operation will overflow[0m
[0m [0m[0m[1m[38;5;12m--> [0m[0m./main.rs:6:20[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;12m6[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0m    println!("{}", max + step);[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                    [0m[0m[1m[38;5;9m^^^^^^^^^^[0m[0m [0m[0m[1m[38;5;9mattempt to compute `250_u8 + 10_u8`, which would overflow[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m  [0m[0m[1m[38;5;12m= [0m[0m[1mnote[0m[0m: `#[deny(arithmetic_overflow)]` on by default[0m
```

## Comparison and logic

`== != < <= > >=` compare values of the same type; strings compare by content. `&&` and `||` short-circuit, `!` negates. Conditions must be `bool`: `if count {}` does not compile for a number.

## Everything is an expression

`if` and blocks produce values: the last expression without a semicolon is the result. So there is no ternary operator; `if` does the job.

```rust run
fn main() {
    let score = 72;
    let passed = score >= 70 && score <= 100;
    println!("{passed} {} {}", score == 72, "apple" < "banana");

    let items = 1;
    let label = if items == 1 { "item" } else { "items" };
    println!("{items} {label}");

    let shipping = {
        let base = 10_000;
        let heavy = true;
        if heavy {
            base * 2
        } else {
            base
        }
    };
    println!("{shipping}");
}
```
```output
true true true
1 item
20000
```

Both branches of an `if` used as a value must have the same type. A semicolon after the last expression turns it into a statement whose value is `()`, the empty "unit" value, a common source of type errors.

## Compound assignment

`+=`, `-=`, `*=`, `/=`, `%=` update a `mut` variable. There is no `++` or `--`: write `x += 1`.

<!-- quiz -->
1. Does `let x: i64 = 5_i32 + 3_i64;` compile?
   - [ ] Yes
   - [x] No, both sides need the same type
   - [ ] Only in release mode
   > Convert with `as` or `i64::from`.
2. What does `250_u8.checked_add(10)` return?
   - [ ] `4`
   - [x] `None`
   - [ ] `255`
   > It is Some only when the result fits.
3. How do you pick between two values in Rust?
   - [ ] `cond ? a : b`
   - [x] `if cond { a } else { b }`
   - [ ] `a or b`
   > if is an expression.
4. How do you increase `x` by one?
   - [ ] `x++`
   - [x] `x += 1`
   - [ ] `++x`
   > Rust has no increment operator.
<!-- /quiz -->
