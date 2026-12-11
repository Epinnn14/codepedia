---
title: Exam: Variables, values and types
---

<!-- quiz -->
1. What does `let x = 5; x = 6;` do?
   - [ ] Changes x to 6
   - [x] Fails to compile: x is immutable
   - [ ] Creates a second x
   > Use `let mut x` to allow changes.
2. What is shadowing?
   - [x] Declaring a new variable with the same name using `let`
   - [ ] Hiding a function
   - [ ] A memory leak
   > The new one can even have a different type.
3. What does `"42".parse::<u8>()` return?
   - [ ] `42`
   - [x] `Ok(42)`
   - [ ] `Some(42)`
   > Parsing can fail, so it returns a Result.
<!-- /quiz -->

<!-- task -->
## Shopping total

The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let price: u64 = lines.next().unwrap().trim().parse().unwrap();
    // your code here
    println!("{price}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let price: u64 = lines.next().unwrap().trim().parse().unwrap();
    let qty: u64 = lines.next().unwrap().trim().parse().unwrap();
    let subtotal = price * qty;
    let tax = subtotal * 11 / 100;
    println!("subtotal {subtotal}");
    println!("tax {tax}");
    println!("total {}", subtotal + tax);
}
```

```tests
in:
12500
3
out:
subtotal 37500
tax 4125
total 41625
---
in:
999
1
out:
subtotal 999
tax 109
total 1108
---
in:
3000000000
4
out:
subtotal 12000000000
tax 1320000000
total 13320000000
```

<!-- explain -->
**Theory.** Integer division truncates, so `* 11 / 100` rounds down; multiplying first keeps the precision. The third test exceeds `u32::MAX` (about 4.29 billion), so `u32` would overflow and panic; `u64` holds it.

**Practice.** Annotate the type on `let price: u64` so `parse` knows what to produce.
<!-- /task -->

<!-- task -->
## Swap and describe

Read two integers `a` and `b` (one per line, may be negative). Swap them and print `a=<a> b=<b>`, then on a second line print `sum=<a+b> product=<a*b>` using the swapped values.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<i64> = input.lines().map(|l| l.trim().parse().unwrap()).collect();
    let (a, b) = (nums[0], nums[1]);
    // your code here
    println!("a={a} b={b}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<i64> = input.lines().map(|l| l.trim().parse().unwrap()).collect();
    let (a, b) = (nums[0], nums[1]);
    let (a, b) = (b, a);
    println!("a={a} b={b}");
    println!("sum={} product={}", a + b, a * b);
}
```

```tests
in:
3
8
out:
a=8 b=3
sum=11 product=24
---
in:
-4
10
out:
a=10 b=-4
sum=6 product=-40
---
in:
0
0
out:
a=0 b=0
sum=0 product=0
```

<!-- explain -->
**Theory.** `let (a, b) = (b, a);` destructures a tuple and **shadows** the old names, so no temporary variable and no `mut` is needed. With `mut` you could also call `std::mem::swap(&mut a, &mut b)`.

**Practice.** `i64` accepts negative numbers; `u64` would fail to parse `-4`.
<!-- /task -->
