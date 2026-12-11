---
title: Interfaces and generics
level: intermediate
minutes: 30
summary: Traits as interfaces, default methods, generic functions with trait bounds, impl Trait, trait objects with dyn, and deriving common traits.
---

## Traits

A **trait** describes behaviour that types can implement: `trait Shape { fn area(&self) -> f64; }`. A type opts in with `impl Shape for Circle { … }`. Traits may provide **default methods** built on the required ones. Most of Rust's standard behaviour is traits: `Display`, `Clone`, `PartialEq`, `Iterator`, `From`.

```rust run
trait Shape {
    fn area(&self) -> f64;
    fn name(&self) -> String;
    fn describe(&self) -> String {
        format!("{} with area {:.2}", self.name(), self.area())
    }
}

struct Circle {
    r: f64,
}
struct Rect {
    w: f64,
    h: f64,
}

impl Shape for Circle {
    fn area(&self) -> f64 {
        std::f64::consts::PI * self.r * self.r
    }
    fn name(&self) -> String {
        "circle".into()
    }
}

impl Shape for Rect {
    fn area(&self) -> f64 {
        self.w * self.h
    }
    fn name(&self) -> String {
        "rect".into()
    }
    fn describe(&self) -> String {
        format!("{}x{} rect", self.w, self.h)
    }
}

fn main() {
    println!("{}", Circle { r: 1.0 }.describe());
    println!("{}", Rect { w: 2.0, h: 3.0 }.describe());
}
```
```output
circle with area 3.14
2x3 rect
```

## Generics with trait bounds

A generic function `fn largest<T: PartialOrd>(items: &[T]) -> &T` works for any `T` that satisfies the **bound**. The compiler generates a specialised copy for each type used (**monomorphisation**), so generics cost nothing at run time. `impl Trait` in argument position is a shorter way to write the same thing; `where` clauses keep long bounds readable.

```rust run
use std::fmt::Display;

fn largest<T: PartialOrd>(items: &[T]) -> Option<&T> {
    let mut best = items.first()?;
    for item in items {
        if item > best {
            best = item;
        }
    }
    Some(best)
}

fn show_all(items: &[impl Display]) -> String {
    items.iter().map(|i| format!("[{i}]")).collect()
}

fn pair_up<A, B>(a: A, b: B) -> (A, B)
where
    A: Clone,
    B: Clone,
{
    (a, b)
}

fn main() {
    println!(
        "{:?} {:?} {:?}",
        largest(&[3, 9, 4]),
        largest(&["kiwi", "apple"]),
        largest::<f64>(&[])
    );
    println!("{}", show_all(&[1, 2, 3]));
    println!("{:?}", pair_up("age", 30));
}
```
```output
Some(9) Some("kiwi") None
[1][2][3]
("age", 30)
```

## Generic types

Structs and enums take type parameters too. `Option<T>` and `Result<T, E>` are generic enums from the standard library. An `impl<T> Stack<T>` block provides methods for every `T`.

```rust run
#[derive(Debug, Default)]
struct Stack<T> {
    items: Vec<T>,
}

impl<T> Stack<T> {
    fn push(&mut self, item: T) {
        self.items.push(item);
    }
    fn pop(&mut self) -> Option<T> {
        self.items.pop()
    }
    fn peek(&self) -> Option<&T> {
        self.items.last()
    }
    fn len(&self) -> usize {
        self.items.len()
    }
}

fn main() {
    let mut s: Stack<&str> = Stack::default();
    s.push("a");
    s.push("b");
    println!("{:?} {}", s.peek(), s.len());
    println!("{:?} {}", s.pop(), s.len());
    println!("{:?} {:?}", s.pop(), s.pop());
}
```
```output
Some("b") 2
Some("b") 1
Some("a") None
```

## Trait objects

Generics need the concrete type at compile time. To keep **different** types in one collection, use a **trait object**: `Box<dyn Shape>` or `&dyn Shape`. Calls then go through a table of function pointers chosen at run time (**dynamic dispatch**).

```rust run
trait Payment {
    fn amount(&self) -> u64;
    fn fee(&self) -> u64 {
        0
    }
    fn label(&self) -> String;
}

struct Cash(u64);
struct Card {
    amount: u64,
    last4: String,
}

impl Payment for Cash {
    fn amount(&self) -> u64 {
        self.0
    }
    fn label(&self) -> String {
        "cash".into()
    }
}

impl Payment for Card {
    fn amount(&self) -> u64 {
        self.amount
    }
    fn fee(&self) -> u64 {
        self.amount * 2 / 100
    }
    fn label(&self) -> String {
        format!("card ****{}", self.last4)
    }
}

fn main() {
    let payments: Vec<Box<dyn Payment>> = vec![
        Box::new(Cash(50_000)),
        Box::new(Card {
            amount: 120_000,
            last4: "4242".into(),
        }),
    ];
    let mut fees = 0;
    for p in &payments {
        println!("{} {} fee {}", p.label(), p.amount(), p.fee());
        fees += p.fee();
    }
    println!("fees {fees}");
}
```
```output
cash 50000 fee 0
card ****4242 120000 fee 2400
fees 2400
```

When the set of variants is fixed and known, an `enum` with `match` (lesson 11) is often simpler and faster than trait objects; when others must be able to add new types, traits are the tool.

## Deriving traits

`#[derive(Debug, Clone, PartialEq, Eq, Hash, PartialOrd, Ord, Default)]` asks the compiler to implement these traits field by field. Derive what your type genuinely supports; for example `Copy` only for small plain-data types.

<!-- quiz -->
1. How does a type implement a trait?
   - [x] `impl Trait for Type { … }`
   - [ ] `class Type implements Trait`
   - [ ] Automatically
   > Implementations are explicit in Rust.
2. What does `T: PartialOrd` in `fn largest<T: PartialOrd>` allow?
   - [x] Comparing T values with `>`
   - [ ] Printing T
   - [ ] Cloning T
   > The bound unlocks the operation.
3. When do you need `Box<dyn Trait>`?
   - [x] To store different types behind one trait in one collection
   - [ ] For every generic function
   - [ ] Never
   > Generics need one concrete type per use.
4. What is monomorphisation?
   - [ ] Run-time type checks
   - [x] Generating a specialised copy of generic code per type
   - [ ] A memory leak
   > It is why generics have no run-time cost.
<!-- /quiz -->
