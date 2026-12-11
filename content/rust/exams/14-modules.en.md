---
title: Exam: Modules and packages
---

<!-- quiz -->
1. Can code outside `mod shop` read a field declared without `pub`?
   - [ ] Yes
   - [x] No
   - [ ] Only in tests
   > Fields are private by default even when the struct is pub.
2. What does `use std::collections::BTreeMap;` do?
   - [ ] Copies the code
   - [x] Lets you write `BTreeMap` instead of the full path
   - [ ] Downloads a crate
   > It is only a name shortcut.
3. Which file declares a package’s dependencies?
   - [ ] main.rs
   - [x] Cargo.toml
   - [ ] lib.rs
   > `cargo add` edits it for you.
<!-- /quiz -->

<!-- task -->
## Temperature module

Create `mod convert` with public functions `c_to_f`, `f_to_c` and `c_to_k` (all `f64 -> f64`), and a private helper `round1` used by all three to round to one decimal. Each input line is a number and a unit (`C`, `F` or `K` target conversion written as `20 C>F`, `68 F>C`, `0 C>K`); print the converted value with one decimal, or `unsupported`.

```rust starter
use std::io;

mod convert {
    // your code here
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let (value, unit) = line.split_once(' ').unwrap();
        let value: f64 = value.parse().unwrap();
        println!("{value} {unit}");
    }
}
```

```rust solution
use std::io;

mod convert {
    fn round1(x: f64) -> f64 {
        (x * 10.0).round() / 10.0
    }

    pub fn c_to_f(c: f64) -> f64 {
        round1(c * 9.0 / 5.0 + 32.0)
    }

    pub fn f_to_c(f: f64) -> f64 {
        round1((f - 32.0) * 5.0 / 9.0)
    }

    pub fn c_to_k(c: f64) -> f64 {
        round1(c + 273.15)
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let (value, unit) = line.split_once(' ').unwrap();
        let value: f64 = value.parse().unwrap();
        let result = match unit.trim() {
            "C>F" => Some(convert::c_to_f(value)),
            "F>C" => Some(convert::f_to_c(value)),
            "C>K" => Some(convert::c_to_k(value)),
            _ => None,
        };
        match result {
            Some(v) => println!("{v:.1}"),
            None => println!("unsupported"),
        }
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Theory.** Items in a module are private unless marked `pub`, so `main` can call `convert::c_to_f` but not `convert::round1`; the helper can change later without breaking callers. Paths name items from the current module: `convert::c_to_f`.

**Practice.** `round1` multiplies by 10, rounds and divides back; 273.15 rounds to 273.2.
<!-- /task -->

<!-- task -->
## Inventory with private fields

In `mod store`, define `pub struct Inventory` with a **private** `BTreeMap<String, u32>` and public methods `new`, `add(&mut self, item, qty)`, `take(&mut self, item, qty) -> bool` (false and no change if not enough) and `report(&self) -> String` (`item:qty` pairs joined by spaces, sorted, items with zero removed). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report (or `empty`).

```rust starter
use std::io;

mod store {
    use std::collections::BTreeMap;

    pub struct Inventory {
        items: BTreeMap<String, u32>,
    }

    impl Inventory {
        pub fn new() -> Self {
            Inventory {
                items: BTreeMap::new(),
            }
        }
        // your code here
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let inv = store::Inventory::new();
    println!("{}", input.lines().count());
}
```

```rust solution
use std::io;

mod store {
    use std::collections::BTreeMap;

    pub struct Inventory {
        items: BTreeMap<String, u32>,
    }

    impl Inventory {
        pub fn new() -> Self {
            Inventory {
                items: BTreeMap::new(),
            }
        }

        pub fn add(&mut self, item: &str, qty: u32) {
            *self.items.entry(item.to_string()).or_insert(0) += qty;
        }

        pub fn take(&mut self, item: &str, qty: u32) -> bool {
            match self.items.get_mut(item) {
                Some(have) if *have >= qty => {
                    *have -= qty;
                    if *have == 0 {
                        self.items.remove(item);
                    }
                    true
                }
                _ => false,
            }
        }

        pub fn report(&self) -> String {
            let parts: Vec<String> = self.items.iter().map(|(k, v)| format!("{k}:{v}")).collect();
            if parts.is_empty() {
                "empty".to_string()
            } else {
                parts.join(" ")
            }
        }
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut inv = store::Inventory::new();
    for line in input.lines() {
        let p: Vec<&str> = line.split_whitespace().collect();
        let qty: u32 = p[2].parse().unwrap();
        if p[0] == "add" {
            inv.add(p[1], qty);
        } else if !inv.take(p[1], qty) {
            println!("no");
        }
    }
    println!("{}", inv.report());
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Theory.** Keeping the map private means the only way to change stock is through `add` and `take`, so the rules (never below zero, remove empty items) cannot be bypassed. A match guard `Some(have) if *have >= qty` combines "exists" and "enough" in one arm.

**Practice.** The `BTreeMap` keeps the report sorted without an extra step.
<!-- /task -->
