---
title: Exam: Functions
---

<!-- quiz -->
1. What does a function return when its last line is `a + b` without a semicolon?
   - [ ] Nothing
   - [x] The value of `a + b`
   - [ ] A compile error always
   > The final expression is the return value.
2. Must parameter types be written?
   - [x] Yes, always
   - [ ] No, they are inferred
   - [ ] Only for strings
   > Signatures are the contract between functions.
3. How does a function return two values?
   - [ ] It cannot
   - [x] Return a tuple like `(u32, u32)`
   - [ ] Use two return statements
   > Destructure it with `let (a, b) = f();`.
<!-- /quiz -->

<!-- task -->
## Prime checker

Write `fn is_prime(n: u64) -> bool` and use it: for each input line `n` print `<n> prime` or `<n> not prime`. Then, after all lines, print `primes: <count>`.

```rust starter
use std::io;

fn is_prime(n: u64) -> bool {
    // your code here
    n == 2
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let n: u64 = line.trim().parse().unwrap();
        println!("{n} {}", is_prime(n));
    }
}
```

```rust solution
use std::io;

fn is_prime(n: u64) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut count = 0;
    for line in input.lines() {
        let n: u64 = line.trim().parse().unwrap();
        if is_prime(n) {
            count += 1;
            println!("{n} prime");
        } else {
            println!("{n} not prime");
        }
    }
    println!("primes: {count}");
}
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Theory.** A divisor larger than √n pairs with one smaller than √n, so testing `d * d <= n` is enough; for 1 000 000 007 that is about 31 623 tries instead of a billion. `return` leaves early; the final `true` is the tail expression.

**Practice.** Handle 0 and 1 first: they are not prime, and the loop would wrongly accept them.
<!-- /task -->

<!-- task -->
## Min, max and mean

Write `fn stats(values: &[i64]) -> Option<(i64, i64, f64)>` returning the minimum, maximum and mean, or `None` for an empty slice. Each input line holds space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with the mean to one decimal, or `empty`.

```rust starter
use std::io;

fn stats(values: &[i64]) -> Option<(i64, i64, f64)> {
    // your code here
    None
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let nums: Vec<i64> = line
            .split_whitespace()
            .map(|w| w.parse().unwrap())
            .collect();
        println!("{:?}", stats(&nums));
    }
}
```

```rust solution
use std::io;

fn stats(values: &[i64]) -> Option<(i64, i64, f64)> {
    let min = *values.iter().min()?;
    let max = *values.iter().max()?;
    let mean = values.iter().sum::<i64>() as f64 / values.len() as f64;
    Some((min, max, mean))
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let nums: Vec<i64> = line
            .split_whitespace()
            .map(|w| w.parse().unwrap())
            .collect();
        match stats(&nums) {
            Some((min, max, mean)) => println!("min={min} max={max} mean={mean:.1}"),
            None => println!("empty"),
        }
    }
}
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Theory.** Taking `&[i64]` lets the function accept a `Vec`, an array or part of one without copying. `iter().min()` returns `None` on an empty slice, and `?` turns that into the function's `None`, so there is no separate emptiness check. A tuple returns three values at once.

**Practice.** `match` on the result keeps printing in `main` and the logic in `stats`.
<!-- /task -->
