---
title: Classes, structs and objects
level: intermediate
minutes: 30
summary: Structs and impl blocks, methods with &self and &mut self, associated functions like new, privacy with pub, enums that carry data, and deriving Debug and Display.
---

## Structs and impl

Rust has no classes. A `struct` holds named fields; behaviour goes in an `impl` block. Methods take `&self` to read, `&mut self` to change, or `self` to consume the value. **Associated functions** without `self`, by convention `new`, act as constructors and are called with `Type::new(…)`.

<!-- diagram: class-instances -->

```rust run
#[derive(Debug)]
struct Account {
    owner: String,
    balance: u64,
}

impl Account {
    fn new(owner: &str) -> Self {
        Account {
            owner: owner.to_string(),
            balance: 0,
        }
    }

    fn deposit(&mut self, amount: u64) {
        self.balance += amount;
    }

    fn withdraw(&mut self, amount: u64) -> Result<(), String> {
        if amount > self.balance {
            return Err(format!("only {} available", self.balance));
        }
        self.balance -= amount;
        Ok(())
    }

    fn balance(&self) -> u64 {
        self.balance
    }
}

fn main() {
    let mut a = Account::new("Nina");
    a.deposit(75_000);
    println!("{:?}", a.withdraw(100_000));
    println!("{:?} {}", a.withdraw(25_000), a.balance());
    println!("{} {a:?}", a.owner);
}
```
```output
Err("only 75000 available")
Ok(()) 50000
Nina Account { owner: "Nina", balance: 50000 }
```

`#[derive(Debug)]` generates the code to print the struct with `{:?}`. `Self` inside an `impl` means the type being implemented.

## Privacy

Everything is private to its **module** unless marked `pub`. Within one file (as here) all fields are visible, but in a library you make the struct `pub` and keep fields private, so `deposit` and `withdraw` are the only way to change the balance.

## Enums carry data

Rust's `enum` lists alternatives, and each variant can hold its own data. With `match` this models "one of several shapes" precisely, where other languages would use a class hierarchy.

```rust run
enum Shape {
    Circle { r: f64 },
    Rect { w: f64, h: f64 },
    Square(f64),
}

impl Shape {
    fn area(&self) -> f64 {
        match self {
            Shape::Circle { r } => std::f64::consts::PI * r * r,
            Shape::Rect { w, h } => w * h,
            Shape::Square(s) => s * s,
        }
    }

    fn name(&self) -> &'static str {
        match self {
            Shape::Circle { .. } => "circle",
            Shape::Rect { .. } => "rect",
            Shape::Square(_) => "square",
        }
    }
}

fn main() {
    let shapes = [
        Shape::Circle { r: 1.0 },
        Shape::Rect { w: 2.0, h: 3.0 },
        Shape::Square(4.0),
    ];
    for s in &shapes {
        println!("{} {:.2}", s.name(), s.area());
    }
}
```
```output
circle 3.14
rect 6.00
square 16.00
```

## Display: printing for people

`Debug` (`{:?}`) is for developers. To print a value nicely with `{}`, implement the `Display` trait (traits are the next lesson). Its `fmt` method writes to a formatter with `write!`.

```rust run
use std::fmt;

#[derive(Debug, Clone, Copy, PartialEq)]
struct Temperature {
    celsius: f64,
}

impl Temperature {
    fn from_fahrenheit(f: f64) -> Self {
        Temperature {
            celsius: (f - 32.0) * 5.0 / 9.0,
        }
    }
}

impl fmt::Display for Temperature {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{:.1}°C", self.celsius)
    }
}

fn main() {
    let a = Temperature { celsius: 30.0 };
    let b = Temperature::from_fahrenheit(98.6);
    println!("{a} and {b}");
    println!("{a:?} {}", a == Temperature { celsius: 30.0 });
    let copy = a; // Copy: `a` is still usable
    println!("{copy} {a}");
}
```
```output
30.0°C and 37.0°C
Temperature { celsius: 30.0 } true
30.0°C 30.0°C
```

`#[derive(Clone, Copy, PartialEq)]` adds copying and `==` for a small plain-data struct. Types without `Copy` are **moved** when assigned, as lesson 17 explains.

<!-- quiz -->
1. Which receiver does a method that changes the struct need?
   - [ ] `&self`
   - [x] `&mut self`
   - [ ] None
   > `&self` is read-only.
2. How is a constructor usually written in Rust?
   - [x] `fn new(…) -> Self` in an impl block
   - [ ] `constructor()`
   - [ ] `new Type()`
   > It is an ordinary associated function.
3. What can an enum variant hold?
   - [ ] Nothing
   - [x] Its own data, like fields or a tuple
   - [ ] Only integers
   > match then extracts the data.
4. What is needed to print a value with `{}`?
   - [ ] `#[derive(Debug)]`
   - [x] An implementation of `Display`
   - [ ] Nothing
   > Debug is for `{:?}`.
<!-- /quiz -->
