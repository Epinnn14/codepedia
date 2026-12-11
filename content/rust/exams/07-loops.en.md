---
title: Exam: Loops
---

<!-- quiz -->
1. What does `for i in 1..5` produce?
   - [ ] 1 to 5
   - [x] 1 to 4
   - [ ] 0 to 5
   > Use `1..=5` to include 5.
2. What can `break value` do inside `loop`?
   - [x] Return a value from the loop expression
   - [ ] Nothing, it is an error
   - [ ] Skip one iteration
   > `let x = loop { … break 5; };`
3. How do you break out of an outer loop from an inner one?
   - [x] `break outer;` with a label `'outer:`
   - [ ] It is impossible
   - [ ] `return` only
   > Labels start with an apostrophe.
<!-- /quiz -->

<!-- task -->
## Multiplication table

Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let n: u32 = input.trim().parse().unwrap();
    // your code here
    println!("{n}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let n: u32 = input.trim().parse().unwrap();
    for row in 1..=n {
        let mut line = String::new();
        for col in 1..=n {
            line += &format!("{:>4}", row * col);
        }
        println!("{line}");
    }
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Theory.** Nested loops run the inner loop completely for each turn of the outer loop. `1..=n` is an inclusive range, so the table includes `n` itself.

**Practice.** Build each row in a `String` and print it once, or use `print!` inside and `println!()` after the inner loop.
<!-- /task -->

<!-- task -->
## Collatz steps

Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let start: u64 = line.trim().parse().unwrap();
        // your code here
        println!("{start}");
    }
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let start: u64 = line.trim().parse().unwrap();
        let (mut n, mut steps, mut peak) = (start, 0, start);
        while n != 1 {
            n = if n % 2 == 0 { n / 2 } else { 3 * n + 1 };
            steps += 1;
            peak = peak.max(n);
        }
        println!("{start}: {steps} steps, peak {peak}");
    }
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Theory.** `while` fits when the number of turns is unknown in advance; the condition is checked before each turn, so `1` takes zero steps. Tracking a running maximum needs a variable initialised to the start value.

**Practice.** `if … else` as an expression computes the next value in one line; `u64` leaves room for the peak.
<!-- /task -->
