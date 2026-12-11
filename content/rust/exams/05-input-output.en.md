---
title: Exam: Input and output
---

<!-- quiz -->
1. What does `read_line` leave at the end of the string?
   - [ ] Nothing
   - [x] The newline character
   - [ ] A space
   > Call trim() before parsing.
2. What does `{:>8.2}` do to 3.14159?
   - [x] Right-aligns `3.14` in 8 columns
   - [ ] Prints 8 decimals
   - [ ] Left-aligns it
   > Width, then precision after the dot.
3. Where does `eprintln!` write?
   - [ ] stdout
   - [x] stderr
   - [ ] A file
   > Keep diagnostics out of the real output.
<!-- /quiz -->

<!-- task -->
## Receipt table

Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut grand = 0;
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let qty: u64 = parts[1].parse().unwrap();
        let price: u64 = parts[2].parse().unwrap();
        grand += qty * price;
        // your code here
    }
    println!("{grand}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut grand = 0;
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let qty: u64 = parts[1].parse().unwrap();
        let price: u64 = parts[2].parse().unwrap();
        grand += qty * price;
        println!("{:<8}{:>3} {:>8}", parts[0], qty, qty * price);
    }
    println!("{}", "-".repeat(20));
    println!("{:<12}{:>8}", "TOTAL", grand);
}
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Theory.** In a format spec `<` aligns left, `>` aligns right, and the number is the minimum width; longer values are never cut. Columns line up because every row uses the same widths: 8 + 3 + 1 + 8 = 20, matching the separator.

**Practice.** `"-".repeat(20)` avoids typing the line by hand.
<!-- /task -->

<!-- task -->
## Average of numbers

The input holds numbers separated by spaces and newlines (possibly with blank lines). Print `count <n>`, `sum <s>` with two decimals, and `avg <a>` with two decimals. If there are no numbers, print `no data`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<f64> = input
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    // your code here
    println!("{}", nums.len());
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<f64> = input
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    if nums.is_empty() {
        println!("no data");
        return;
    }
    let sum: f64 = nums.iter().sum();
    println!("count {}", nums.len());
    println!("sum {sum:.2}");
    println!("avg {:.2}", sum / nums.len() as f64);
}
```

```tests
in:
1 2 3
4
out:
count 4
sum 10.00
avg 2.50
---
in:
2.5

7.25 -1
out:
count 3
sum 8.75
avg 2.92
---
in:
out:
no data
```

<!-- explain -->
**Theory.** Reading all of stdin with `io::read_to_string` and splitting on whitespace handles any mix of spaces, newlines and blank lines. Dividing by `nums.len()` needs `as f64` because Rust never converts numbers implicitly.

**Practice.** Check for empty input first: an average of nothing would be `NaN`.
<!-- /task -->
