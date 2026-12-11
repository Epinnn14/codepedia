---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. Which command runs the tests in a Cargo project?
   - [ ] `cargo run`
   - [x] `cargo test`
   - [ ] `rustc --test` only
   > It compiles the cfg(test) code too.
2. What does `#[should_panic]` mean on a test?
   - [x] The test passes only if the code panics
   - [ ] Panics are ignored
   - [ ] The test is skipped
   > Add `expected = "…"` to check the message.
3. What should a test check first for a function that splits a bill?
   - [ ] Only a typical case
   - [x] Typical cases plus edge cases like zero people and remainders
   - [ ] Nothing, the compiler checks it
   > Bugs hide at the edges.
<!-- /quiz -->

<!-- task -->
## Fix the bill splitter

`split_bill(total, people)` should return each person's share, where the first `total % people` people pay one more, so the shares always add up to the total; with 0 people it returns an error. The starter has a buggy version and a small test runner. Fix the function so every test in the runner passes; then, for each input line `total people`, print the shares joined by spaces or `error: no people`. The runner's report must stay as the first output line.

```rust starter
use std::io;

fn split_bill(total: u64, people: u64) -> Result<Vec<u64>, String> {
    // your code here
    Ok(vec![total / people; people as usize])
}

fn run_tests() -> String {
    let cases: [(u64, u64, Result<Vec<u64>, String>); 3] = [
        (100, 4, Ok(vec![25, 25, 25, 25])),
        (10, 3, Ok(vec![4, 3, 3])),
        (5, 0, Err("no people".to_string())),
    ];
    let mut passed = 0;
    for (total, people, expected) in &cases {
        if split_bill(*total, *people) == *expected {
            passed += 1;
        }
    }
    format!("tests {passed}/{}", cases.len())
}

fn main() {
    println!("{}", run_tests());
    let input = io::read_to_string(io::stdin()).unwrap();
    println!("{}", input.lines().count());
}
```

```rust solution
use std::io;

fn split_bill(total: u64, people: u64) -> Result<Vec<u64>, String> {
    if people == 0 {
        return Err("no people".to_string());
    }
    let base = total / people;
    let extra = total % people;
    Ok((0..people).map(|i| base + u64::from(i < extra)).collect())
}

fn run_tests() -> String {
    let cases: [(u64, u64, Result<Vec<u64>, String>); 3] = [
        (100, 4, Ok(vec![25, 25, 25, 25])),
        (10, 3, Ok(vec![4, 3, 3])),
        (5, 0, Err("no people".to_string())),
    ];
    let mut passed = 0;
    for (total, people, expected) in &cases {
        if split_bill(*total, *people) == *expected {
            passed += 1;
        }
    }
    format!("tests {passed}/{}", cases.len())
}

fn main() {
    println!("{}", run_tests());
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let (t, p) = line.split_once(' ').unwrap();
        match split_bill(t.parse().unwrap(), p.trim().parse().unwrap()) {
            Ok(shares) => println!(
                "{}",
                shares
                    .iter()
                    .map(|s| s.to_string())
                    .collect::<Vec<_>>()
                    .join(" ")
            ),
            Err(e) => println!("error: {e}"),
        }
    }
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Theory.** The buggy version divides only, so 10 / 3 gives three shares of 3 and one rupiah disappears; with 0 people it panics on division by zero, which is what running the starter shows. The tests encode both rules: shares sum to the total, and zero people is an error. `u64::from(i < extra)` turns `true` into 1, giving the remainder to the first people.

**Practice.** Write the edge cases as tests before fixing: when the report says `tests 3/3`, the function matches the specification.
<!-- /task -->

<!-- task -->
## Assert helper

Write `fn check(name: &str, got: i64, want: i64) -> bool` that prints `ok <name>` when equal, or `FAIL <name>: got <got>, want <want>`, and returns whether it passed. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers. Evaluate it, call `check`, and finish with `<passed> passed, <failed> failed`.

```rust starter
use std::io;

fn check(name: &str, got: i64, want: i64) -> bool {
    // your code here
    got == want
}

fn eval(expr: &str) -> i64 {
    0
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let p: Vec<&str> = line.split_whitespace().collect();
        check(p[0], eval(p[1]), p[2].parse().unwrap());
    }
}
```

```rust solution
use std::io;

fn check(name: &str, got: i64, want: i64) -> bool {
    if got == want {
        println!("ok {name}");
        true
    } else {
        println!("FAIL {name}: got {got}, want {want}");
        false
    }
}

fn eval(expr: &str) -> i64 {
    let pos = expr[1..].find(['+', '-', '*']).map(|i| i + 1).unwrap();
    let a: i64 = expr[..pos].parse().unwrap();
    let b: i64 = expr[pos + 1..].parse().unwrap();
    match &expr[pos..pos + 1] {
        "+" => a + b,
        "-" => a - b,
        _ => a * b,
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let (mut passed, mut failed) = (0, 0);
    for line in input.lines() {
        let p: Vec<&str> = line.split_whitespace().collect();
        if check(p[0], eval(p[1]), p[2].parse().unwrap()) {
            passed += 1;
        } else {
            failed += 1;
        }
    }
    println!("{passed} passed, {failed} failed");
}
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Theory.** This is what `assert_eq!` does, minus the panic: compare, report both values on failure, and let the caller count results. Showing `got` and `want` side by side is what makes a failing test quick to diagnose. Searching for the operator from index 1 lets the first number be negative.

**Practice.** `i64` holds 100000 × 100000 = 10¹⁰, which overflows `i32`.
<!-- /task -->
