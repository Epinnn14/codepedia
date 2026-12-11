---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `-7 / 2` in Rust with i32?
   - [ ] `-4`
   - [x] `-3`
   - [ ] `-3.5`
   > Integer division truncates toward zero.
2. What does `250u8 + 10` do at run time in a debug build?
   - [ ] Wraps to 4
   - [x] Panics with overflow
   - [ ] Becomes 260
   > Use wrapping_add or checked_add to choose.
3. Can you add an `i32` and an `f64` directly?
   - [ ] Yes
   - [x] No, convert with `as f64` first
   - [ ] Only in release builds
   > Rust has no implicit numeric conversion.
<!-- /quiz -->

<!-- task -->
## Time split

Read a number of seconds (0 or more). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let total: u64 = input.trim().parse().unwrap();
    // your code here
    println!("{total}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let total: u64 = input.trim().parse().unwrap();
    let h = total / 3600;
    let m = total % 3600 / 60;
    let s = total % 60;
    println!("{h}:{m:02}:{s:02}");
}
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Theory.** `/` and `%` on integers give quotient and remainder. `total % 3600 / 60` takes the seconds left after full hours and turns them into minutes; `%` and `/` have the same precedence and run left to right.

**Practice.** `{m:02}` pads with zeros to width 2.
<!-- /task -->

<!-- task -->
## Safe add

Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum>` if the sum fits in a `u8`, otherwise `a+b=overflow`. Also print `even` or `odd` after the sum when it fits.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let mut parts = line.split_whitespace();
        let a: u8 = parts.next().unwrap().parse().unwrap();
        let b: u8 = parts.next().unwrap().parse().unwrap();
        // your code here
        println!("{a} {b}");
    }
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let mut parts = line.split_whitespace();
        let a: u8 = parts.next().unwrap().parse().unwrap();
        let b: u8 = parts.next().unwrap().parse().unwrap();
        match a.checked_add(b) {
            Some(sum) => {
                let kind = if sum % 2 == 0 { "even" } else { "odd" };
                println!("{a}+{b}={sum} {kind}");
            }
            None => println!("{a}+{b}=overflow"),
        }
    }
}
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Theory.** Plain `a + b` on `u8` panics on overflow in debug builds and wraps in release builds. `checked_add` makes the choice explicit by returning `Option<u8>`: `None` when the result does not fit.

**Practice.** `match` on the `Option` handles both cases; `if` is an expression, so it can pick the word directly.
<!-- /task -->
