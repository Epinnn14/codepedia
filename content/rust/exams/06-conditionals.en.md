---
title: Exam: Making decisions
---

<!-- quiz -->
1. Is `if` an expression in Rust?
   - [x] Yes, `let x = if c { 1 } else { 2 };` works
   - [ ] No
   - [ ] Only with `match`
   > Both branches must have the same type.
2. What must a `match` on an integer cover?
   - [ ] Only the values you care about
   - [x] Every possible value, usually with `_`
   - [ ] Exactly three arms
   > match is exhaustive.
3. Does `if 1 { … }` compile?
   - [ ] Yes
   - [x] No, the condition must be a bool
   - [ ] Only in unsafe code
   > Write `if n != 0`.
<!-- /quiz -->

<!-- task -->
## Grade letters

Each line has a score. Print `<score> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let line = line.trim();
        // your code here
        println!("{line}");
    }
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let line = line.trim();
        let letter = match line.parse::<i32>() {
            Ok(85..=100) => "A",
            Ok(70..=84) => "B",
            Ok(55..=69) => "C",
            Ok(0..=54) => "D",
            _ => "invalid",
        };
        println!("{line} {letter}");
    }
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Theory.** `match` can test a `Result` and a range at once: `Ok(85..=100)` matches only a successful parse inside the inclusive range. The final `_` covers both parse errors and out-of-range numbers, so the match is exhaustive.

**Practice.** Test the boundaries (84 and 85, 54 and 55): off-by-one mistakes live there.
<!-- /task -->

<!-- task -->
## Shipping cost

Each line is `weight_kg zone` where zone is `local`, `island` or `abroad`. Cost: local 10000 per kg, island 25000 per kg, abroad 90000 per kg, with weight rounded **up** to a whole kg and a minimum of 1 kg. Orders of 10 kg or more get 10% off (rounded down). Print the cost, or `unknown zone` for any other zone.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let weight: f64 = parts[0].parse().unwrap();
        let zone = parts[1];
        // your code here
        println!("{weight} {zone}");
    }
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let weight: f64 = parts[0].parse().unwrap();
        let zone = parts[1];
        let rate = match zone {
            "local" => 10_000,
            "island" => 25_000,
            "abroad" => 90_000,
            _ => {
                println!("unknown zone");
                continue;
            }
        };
        let kg = (weight.ceil() as u64).max(1);
        let mut cost = kg * rate;
        if kg >= 10 {
            cost -= cost / 10;
        }
        println!("{cost}");
    }
}
```

```tests
in:
2.3 local
0.2 island
out:
30000
25000
---
in:
9.5 abroad
10 local
out:
810000
90000
---
in:
1 moon
12.01 island
out:
unknown zone
292500
```

<!-- explain -->
**Theory.** `ceil()` rounds a float up; `as u64` then converts it. `max(1)` enforces the minimum without an `if`. A `match` arm may run a block that ends with `continue`, so the unknown zone skips the rest of the loop body.

**Practice.** The discount uses the rounded weight: 9.5 kg is charged as 10 kg, so it gets 10% off (900000 - 90000 = 810000).
<!-- /task -->
