---
title: Exam: Classes, structs and objects
---

<!-- quiz -->
1. Where do methods for a struct go?
   - [ ] Inside the struct definition
   - [x] In an `impl` block
   - [ ] In a class
   > Data and behaviour are written separately.
2. What does `Self` mean inside `impl Account`?
   - [ ] The current instance
   - [x] The type `Account`
   - [ ] The parent class
   > `self` (lower case) is the instance.
3. Why use an enum with data instead of several structs?
   - [x] One type covers every case and match checks all are handled
   - [ ] Enums are faster to type
   - [ ] Structs cannot hold data
   > Adding a variant makes the compiler point at every match to update.
<!-- /quiz -->

<!-- task -->
## Bank account

Implement `struct Account { owner: String, balance: u64 }` with `new`, `deposit(&mut self, n)` and `withdraw(&mut self, n) -> Result<(), String>`. The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.

```rust starter
use std::io;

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
    // your code here
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let acc = Account::new(lines.next().unwrap().trim());
    println!("{}: {}", acc.owner, acc.balance);
}
```

```rust solution
use std::io;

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

    fn deposit(&mut self, n: u64) {
        self.balance += n;
    }

    fn withdraw(&mut self, n: u64) -> Result<(), String> {
        if n > self.balance {
            return Err(format!("insufficient funds ({})", self.balance));
        }
        self.balance -= n;
        Ok(())
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let mut acc = Account::new(lines.next().unwrap().trim());
    for line in lines {
        let (cmd, n) = line.split_once(' ').unwrap();
        let n: u64 = n.trim().parse().unwrap();
        let result = match cmd {
            "deposit" => {
                acc.deposit(n);
                Ok(())
            }
            _ => acc.withdraw(n),
        };
        match result {
            Ok(()) => println!("ok {}", acc.balance),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("{}: {}", acc.owner, acc.balance);
}
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Theory.** Methods that change the account take `&mut self`, so the caller's variable must be `let mut`. Returning `Result` from `withdraw` makes the failure part of the type: the caller cannot ignore it silently, and the balance stays unchanged on error. Using `u64` means a negative balance cannot even be represented.

**Practice.** Both arms of the first `match` produce a `Result`, so one second `match` prints every outcome.
<!-- /task -->

<!-- task -->
## Shapes with an enum

Define `enum Shape { Circle(f64), Rect(f64, f64), Triangle(f64, f64, f64) }` with methods `area` and `perimeter`. Each line is `circle r`, `rect w h` or `triangle a b c`; print `<kind> area=<a> perimeter=<p>` with two decimals. Triangle area uses Heron's formula.

```rust starter
use std::io;

enum Shape {
    Circle(f64),
    Rect(f64, f64),
    Triangle(f64, f64, f64),
}

// your code here

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let n: Vec<f64> = parts[1..].iter().map(|p| p.parse().unwrap()).collect();
        println!("{} {:?}", parts[0], n);
    }
}
```

```rust solution
use std::f64::consts::PI;
use std::io;

enum Shape {
    Circle(f64),
    Rect(f64, f64),
    Triangle(f64, f64, f64),
}

impl Shape {
    fn area(&self) -> f64 {
        match *self {
            Shape::Circle(r) => PI * r * r,
            Shape::Rect(w, h) => w * h,
            Shape::Triangle(a, b, c) => {
                let s = (a + b + c) / 2.0;
                (s * (s - a) * (s - b) * (s - c)).sqrt()
            }
        }
    }

    fn perimeter(&self) -> f64 {
        match *self {
            Shape::Circle(r) => 2.0 * PI * r,
            Shape::Rect(w, h) => 2.0 * (w + h),
            Shape::Triangle(a, b, c) => a + b + c,
        }
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let n: Vec<f64> = parts[1..].iter().map(|p| p.parse().unwrap()).collect();
        let shape = match parts[0] {
            "circle" => Shape::Circle(n[0]),
            "rect" => Shape::Rect(n[0], n[1]),
            _ => Shape::Triangle(n[0], n[1], n[2]),
        };
        println!(
            "{} area={:.2} perimeter={:.2}",
            parts[0],
            shape.area(),
            shape.perimeter()
        );
    }
}
```

```tests
in:
circle 1
out:
circle area=3.14 perimeter=6.28
---
in:
rect 2 3.5
triangle 3 4 5
out:
rect area=7.00 perimeter=11.00
triangle area=6.00 perimeter=12.00
---
in:
circle 2.5
triangle 2 2 2
out:
circle area=19.63 perimeter=15.71
triangle area=1.73 perimeter=6.00
```

<!-- explain -->
**Theory.** Each enum variant carries exactly the data it needs. `match *self` copies the `f64` fields out (they are `Copy`), and because `match` is exhaustive, adding a fourth shape would make the compiler flag both methods until they handle it. Heron's formula: with `s` the half perimeter, area = √(s(s−a)(s−b)(s−c)).

**Practice.** Parse the line into the enum once, then call methods on it.
<!-- /task -->
