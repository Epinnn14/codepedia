---
title: Exam: Idioms and style
---

<!-- quiz -->
1. Which is more idiomatic for "value or default"?
   - [ ] `match opt { Some(v) => v, None => 0 }`
   - [x] `opt.unwrap_or(0)`
   - [ ] `opt.unwrap()`
   > Same meaning, one call.
2. What does `let Some(x) = opt else { return; };` do?
   - [x] Binds x or leaves the function
   - [ ] Panics on None
   - [ ] Loops
   > The else block must diverge.
3. Why prefer `&str` over `String` in a parameter that only reads text?
   - [x] It accepts both String and literals without taking ownership
   - [ ] It is mutable
   - [ ] No reason
   > Borrow when you do not need to own.
<!-- /quiz -->

<!-- task -->
## Refactor to idioms

The starter works but is written like C. Rewrite `fn summary(lines: &[&str]) -> String` idiomatically (iterators, `filter_map`, `Option` combinators, no index loops). It parses each line as an integer, ignores the ones that fail, and returns `count=<n> sum=<s> max=<m> evens=<e>` where `max` is `-` when there are no numbers. Print the summary of the input lines.

```rust starter
use std::io;

fn summary(lines: &[&str]) -> String {
    let mut count = 0;
    let mut sum = 0;
    let mut max = i64::MIN;
    let mut evens = 0;
    let mut i = 0;
    while i < lines.len() {
        let r = lines[i].trim().parse::<i64>();
        if r.is_ok() {
            let n = r.unwrap();
            count = count + 1;
            sum = sum + n;
            if n > max {
                max = n;
            }
            if n % 2 == 0 {
                evens = evens + 1;
            }
        }
        i = i + 1;
    }
    // your code here
    let max_text = if count == 0 {
        "-".to_string()
    } else {
        max.to_string()
    };
    format!(
        "count={} sum={} max={} evens={}",
        count, sum, max_text, evens
    )
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let lines: Vec<&str> = input.lines().collect();
    println!("{}", summary(&lines));
}
```

```rust solution
use std::io;

fn summary(lines: &[&str]) -> String {
    let nums: Vec<i64> = lines.iter().filter_map(|l| l.trim().parse().ok()).collect();
    let sum: i64 = nums.iter().sum();
    let max = nums.iter().max().map_or("-".to_string(), |m| m.to_string());
    let evens = nums.iter().filter(|&&n| n % 2 == 0).count();
    format!("count={} sum={sum} max={max} evens={evens}", nums.len())
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let lines: Vec<&str> = input.lines().collect();
    println!("{}", summary(&lines));
}
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2
 -4 
3.5
out:
count=2 sum=-6 max=-2 evens=2
```

<!-- explain -->
**Theory.** `filter_map(|l| l.trim().parse().ok())` parses and drops failures in one step: `ok()` turns `Result` into `Option`, and `filter_map` keeps only the `Some` values. `max()` returns an `Option`, so `map_or` handles the empty case without a sentinel like `i64::MIN`. `-4 % 2` is `0` in Rust, so negative even numbers count.

**Practice.** Each statistic becomes one readable line; there is no index to get wrong.
<!-- /task -->

<!-- task -->
## Builder with Default

Define `struct Order { item: String, qty: u32, express: bool, note: Option<String> }` with a `Default` (item `unknown`, qty 1, express false, note None). Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); missing keys use the default, unknown keys are ignored. Start each order from `Order::default()` and print `<qty>x <item><" (express)" if express><" - " + note if present>`.

```rust starter
use std::io;

struct Order {
    item: String,
    qty: u32,
    express: bool,
    note: Option<String>,
}

// your code here

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        println!("{line}");
    }
}
```

```rust solution
use std::io;

struct Order {
    item: String,
    qty: u32,
    express: bool,
    note: Option<String>,
}

impl Default for Order {
    fn default() -> Self {
        Order {
            item: "unknown".into(),
            qty: 1,
            express: false,
            note: None,
        }
    }
}

impl Order {
    fn describe(&self) -> String {
        let mut s = format!("{}x {}", self.qty, self.item);
        if self.express {
            s += " (express)";
        }
        if let Some(note) = &self.note {
            s += &format!(" - {note}");
        }
        s
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let mut order = Order::default();
        for pair in line.split_whitespace() {
            let Some((key, value)) = pair.split_once('=') else {
                continue;
            };
            match key {
                "item" => order.item = value.to_string(),
                "qty" => order.qty = value.parse().unwrap_or(order.qty),
                "express" => order.express = value == "true",
                "note" => order.note = Some(value.to_string()),
                _ => {}
            }
        }
        println!("{}", order.describe());
    }
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Theory.** `Default` gathers sensible starting values in one place, so every order starts complete and parsing only overrides what the line mentions. `let … else { continue }` skips malformed pairs without nesting, and `Option<String>` makes "no note" explicit instead of using an empty string. With fixed values known up front, `Order { qty: 3, ..Default::default() }` would set one field and default the rest.

**Practice.** `unwrap_or(order.qty)` keeps the default when `qty` is not a number.
<!-- /task -->
