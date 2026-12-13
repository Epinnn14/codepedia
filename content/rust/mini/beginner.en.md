---
title: Mini project: a shopping receipt
---

A complete little program that uses what the Beginner chapters teach: reading input, text, whole numbers, decisions, loops and functions. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Shopping receipt

Read a shopping list and print a receipt.

**Input.** The first line is the name of the shop. Every line after it is one item written as `name quantity price`, for example `rice 2 12500`. Empty lines are ignored.

**Rules.**

- Print the shop's name in capital letters first.
- A line is valid when it has exactly three words, the quantity and the price are written with digits only, and the quantity is at least 1. Print any other line as `skipped: <the line>` and leave it out of everything else.
- For a valid line print `<name> x<quantity> @ <price> = <quantity times price>`.
- After the last line print a line of ten dashes, `----------`, then `items <valid lines>, units <sum of the quantities>`, `subtotal <sum of the line totals>`, `discount <d>`, `total <subtotal minus d>`, and `biggest <name> <total>` for the line with the largest total (the first one if two are equal), or `biggest -` when no line was valid.
- The discount is 10% of the subtotal, rounded down, when the subtotal is at least 100000, and 0 otherwise.

Use two helper functions, one that checks and splits a line and one that works out the discount (named in your language's style), so the main loop stays short.

```text
Warung Sari          WARUNG SARI
rice 2 12500         rice x2 @ 12500 = 25000
tea two 5000         skipped: tea two 5000
egg 10 2000          egg x10 @ 2000 = 20000
                     ----------
                     items 2, units 12
                     subtotal 45000
                     discount 0
                     total 45000
                     biggest rice 25000
```

```rust starter
use std::io::{self, BufRead};

/// One valid line of the receipt.
struct Line {
    item: String,
    qty: u64,
    price: u64,
}

/// The parsed line, or None when it is not a valid item.
fn parse_line(line: &str) -> Option<Line> {
    // your code here
    None
}

fn discount(subtotal: u64) -> u64 {
    // your code here
    0
}

fn main() {
    let mut lines = io::stdin().lock().lines().map(|l| l.unwrap());
    let store = lines.next().unwrap_or_default();
    println!("{}", store.trim().to_uppercase());
    for raw in lines {
        let line = raw.trim();
        // your code here
    }
    println!("----------");
}
```

```rust solution
use std::io::{self, BufRead};

/// One valid line of the receipt.
struct Line {
    item: String,
    qty: u64,
    price: u64,
}

/// The parsed line, or None when it is not a valid item.
fn parse_line(line: &str) -> Option<Line> {
    let parts: Vec<&str> = line.split_whitespace().collect();
    if parts.len() != 3 || !digits(parts[1]) || !digits(parts[2]) {
        return None;
    }
    let qty: u64 = parts[1].parse().ok()?;
    let price: u64 = parts[2].parse().ok()?;
    if qty < 1 {
        return None;
    }
    Some(Line { item: parts[0].to_string(), qty, price })
}

fn digits(s: &str) -> bool {
    !s.is_empty() && s.chars().all(|c| c.is_ascii_digit())
}

fn discount(subtotal: u64) -> u64 {
    if subtotal >= 100_000 { subtotal / 10 } else { 0 }
}

fn main() {
    let mut lines = io::stdin().lock().lines().map(|l| l.unwrap());
    let store = lines.next().unwrap_or_default();
    println!("{}", store.trim().to_uppercase());
    let (mut items, mut units, mut subtotal) = (0u64, 0u64, 0u64);
    let mut biggest: Option<(String, u64)> = None;
    for raw in lines {
        let line = raw.trim();
        if line.is_empty() {
            continue;
        }
        let Some(p) = parse_line(line) else {
            println!("skipped: {line}");
            continue;
        };
        let total = p.qty * p.price;
        println!("{} x{} @ {} = {}", p.item, p.qty, p.price, total);
        items += 1;
        units += p.qty;
        subtotal += total;
        if biggest.as_ref().map_or(true, |(_, best)| total > *best) {
            biggest = Some((p.item, total));
        }
    }
    let off = discount(subtotal);
    println!("----------");
    println!("items {items}, units {units}");
    println!("subtotal {subtotal}");
    println!("discount {off}");
    println!("total {}", subtotal - off);
    match biggest {
        Some((item, total)) => println!("biggest {item} {total}"),
        None => println!("biggest -"),
    }
}
```

```tests
in:
Warung Sari
rice 2 12500
tea two 5000
egg 10 2000
out:
WARUNG SARI
rice x2 @ 12500 = 25000
skipped: tea two 5000
egg x10 @ 2000 = 20000
----------
items 2, units 12
subtotal 45000
discount 0
total 45000
biggest rice 25000
---
in:
Toko Budi
laptop 1 95000
mouse 2 5000
out:
TOKO BUDI
laptop x1 @ 95000 = 95000
mouse x2 @ 5000 = 10000
----------
items 2, units 3
subtotal 105000
discount 10500
total 94500
biggest laptop 95000
---
in:
kios
pen 0 3000
book 2
cup -1 500
out:
KIOS
skipped: pen 0 3000
skipped: book 2
skipped: cup -1 500
----------
items 0, units 0
subtotal 0
discount 0
total 0
biggest -
---
in:
Pasar Pagi
a 1 50000

b 2 25000
out:
PASAR PAGI
a x1 @ 50000 = 50000
b x2 @ 25000 = 50000
----------
items 2, units 3
subtotal 100000
discount 10000
total 90000
biggest a 50000
```

<!-- explain -->
**Theory.** The program is one pass over the input. Everything the summary needs (how many lines, how many units, the subtotal, the biggest line) is kept in variables declared before the loop and updated once per valid line, so nothing has to be stored or read twice. Checking a line in its own function keeps the rules in one place: the main loop only asks "is this line valid?" and either prints it or skips it. The discount is a pure function of the subtotal, which makes it easy to test on its own: 99999 gives 0, 100000 gives 10000.

**Practice.** Split the line on spaces and check the number of words before looking at them, then check that the quantity and price contain only digits before converting them, so `two` or `-1` never reach the conversion. For the biggest line, compare with `>` rather than `>=`: then a later line with the same total does not replace the first one. Print the summary only after the loop has ended.
<!-- /task -->
