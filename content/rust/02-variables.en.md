---
title: Variables, values and types
level: beginner
minutes: 20
summary: let and mut, shadowing, the scalar types, const, explicit conversions with as and From, and parsing text into numbers.
---

## let and mut

Variables are **immutable by default**: `let x = 5;` cannot be changed. Add `mut` to allow changes. This makes it obvious which values move and which stay fixed. Types are inferred from the value, or written after a colon.

```rust run
fn main() {
    let city = "Bandung";
    let mut count = 3;
    count += 1;
    let price: f64 = 12_500.0;
    println!("{city} {count} {price}");
    count = "four";
}
```
```output
[0m[1m[38;5;9merror[E0308][0m[0m[1m: mismatched types[0m
[0m [0m[0m[1m[38;5;12m--> [0m[0m./main.rs:7:13[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;12m3[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0m    let mut count = 3;[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                     [0m[0m[1m[38;5;12m-[0m[0m [0m[0m[1m[38;5;12mexpected due to this value[0m
[0m[1m[38;5;12m...[0m
[0m[1m[38;5;12m7[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0m    count = "four";[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m             [0m[0m[1m[38;5;9m^^^^^^[0m[0m [0m[0m[1m[38;5;9mexpected integer, found `&str`[0m
```

A type never changes after it is set, so assigning text to an integer variable is an error. **Shadowing** is different: a new `let` with the same name creates a new variable, which may have a new type. It is handy for transforming a value step by step.

```rust run
fn main() {
    let input = "  42  ";
    let input = input.trim();
    let input: i32 = input.parse().unwrap();
    println!("{}", input * 2);

    let (x, y) = (3, 4);
    let _unused = 0; // a leading underscore silences the "unused" warning
    println!("{x} {y}");
}
```
```output
84
3 4
```

## Scalar types

| Type | Holds |
| --- | --- |
| `i8` `i16` `i32` `i64` `i128` | signed integers (`i32` is the default) |
| `u8` `u16` `u32` `u64` `usize` | unsigned integers (`usize` for indexes and lengths) |
| `f64`, `f32` | floating-point numbers (`f64` is the default) |
| `bool` | `true` or `false` |
| `char` | one Unicode scalar value, in single quotes (4 bytes) |

Text is `&str` (a borrowed string slice) or `String` (an owned, growable string), covered in lesson 4.

```rust run
fn main() {
    let small: u8 = 255;
    let big: i64 = 10_000_000_000;
    let ratio = 7.0 / 2.0;
    let ok = big > 0;
    let letter = 'é';
    println!("{small} {big} {ratio} {ok} {letter}");
    println!("{} {} {}", i32::MAX, u8::MAX, f64::EPSILON);
}
```
```output
255 10000000000 3.5 true é
2147483647 255 0.0000000000000002220446049250313
```

## Constants

`const NAME: Type = value;` declares a constant known at compile time; the type is required and the name is `UPPER_SNAKE_CASE`. Constants can be declared outside functions.

## Conversions

Rust never converts numbers silently. `as` converts between number types (truncating floats, wrapping integers that do not fit). `From`/`into` convert only when no information can be lost, and `try_from` returns a `Result` when it might fail.

```rust run
const TAX_RATE: f64 = 0.11;
const MAX_ITEMS: usize = 50;

fn main() {
    let items: u32 = 3;
    let price: f64 = 12_500.0;
    let total = price * items as f64;
    println!("{} {}", total * (1.0 + TAX_RATE), MAX_ITEMS);

    println!("{} {} {}", 7.9_f64 as i32, -1_i32 as u8, 300_i32 as u8);
    let wide: i64 = i64::from(items);
    let narrow = u8::try_from(300_i32);
    println!("{wide} {narrow:?}");
}
```
```output
41625.00000000001 50
7 255 44
3 Err(TryFromIntError(()))
```

`{narrow:?}` uses the **Debug** format, which prints types such as `Result` and `Option` with their contents.

## Parsing text

`"42".parse::<i32>()` returns a `Result`: `Ok(42)` or `Err(…)` for text that is not a number. `unwrap()` takes the value out and panics on an error, fine for quick experiments; lesson 13 shows how to handle errors properly.

```rust run
fn main() {
    let good = "42".parse::<i32>();
    let bad = "4x2".parse::<i32>();
    let float: f64 = "3.5".parse().unwrap();
    println!("{good:?} {bad:?} {}", float * 2.0);
    println!("{}", good.unwrap() + 1);
    println!("{}", "12px".parse::<i32>().unwrap_or(0));
}
```
```output
Ok(42) Err(ParseIntError { kind: InvalidDigit }) 7
43
0
```

<!-- quiz -->
1. How do you make a variable changeable?
   - [ ] `let var x`
   - [x] `let mut x`
   - [ ] Variables are always changeable
   > Immutable is the default.
2. What is shadowing?
   - [ ] Changing a variable’s type in place
   - [x] Declaring a new variable with the same name using let
   - [ ] Hiding a function
   > The new variable may have a different type.
3. What does `"4x2".parse::<i32>()` return?
   - [ ] 0
   - [x] An `Err` inside a Result
   - [ ] A panic
   > unwrap() on it would panic.
4. What does `300_i32 as u8` give?
   - [ ] 255
   - [x] 44 (it wraps)
   - [ ] An error
   > Use try_from to detect the overflow.
<!-- /quiz -->
