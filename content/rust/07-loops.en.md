---
title: Loops
level: beginner
minutes: 20
summary: loop with break values, while and while let, for over ranges and iterators, enumerate and rev, labels, and iterating collections by reference.
---

## loop, while, for

- `loop { … }` repeats until `break`; `break value` makes the loop produce a value.
- `while condition { … }` repeats while the condition holds.
- `for x in iterable { … }` visits each item; ranges are written `0..5` (5 excluded) or `1..=5` (5 included).

```rust run
fn main() {
    for i in 1..=3 {
        println!("{i} x 7 = {}", i * 7);
    }
    let evens: Vec<i32> = (0..10).step_by(2).collect();
    println!("{evens:?}");
    for i in (1..=3).rev() {
        print!("{i} ");
    }
    println!();

    let mut n: u64 = 27;
    let mut steps = 0;
    while n != 1 {
        n = if n % 2 == 0 { n / 2 } else { 3 * n + 1 };
        steps += 1;
    }
    println!("Collatz steps for 27: {steps}");

    let mut tries = 0;
    let square = loop {
        tries += 1;
        if tries * tries > 50 {
            break tries * tries;
        }
    };
    println!("first square over 50: {square}");
}
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
[0, 2, 4, 6, 8]
3 2 1 
Collatz steps for 27: 111
first square over 50: 64
```

## Iterating collections

`for x in &v` borrows each element (the vector stays usable afterwards), `for x in &mut v` lets you change them through `*x`, and `for x in v` **moves** the elements out, consuming the vector. `.iter().enumerate()` adds the index.

```rust run
fn main() {
    let fruits = vec!["mango", "salak", "durian"];
    for (i, f) in fruits.iter().enumerate() {
        println!("{} {f}", i + 1);
    }
    let mut scores = vec![70, 80];
    for s in &mut scores {
        *s += 10;
    }
    println!("{scores:?} {}", fruits.len());
    for c in "Hai!".chars() {
        print!("{c}.");
    }
    println!();
}
```
```output
1 mango
2 salak
3 durian
[80, 90] 3
H.a.i.!.
```

## break, continue and labels

`break` and `continue` act on the innermost loop. Give an outer loop a **label** (`'search:`) to break out of both at once; `break 'search value` can even return a value from the labelled `loop`.

```rust run
fn main() {
    let grid = [[3, 8, 1], [9, -2, 7], [4, 6, 5]];
    let mut found = None;
    'search: for (r, row) in grid.iter().enumerate() {
        for (c, &v) in row.iter().enumerate() {
            if v < 0 {
                found = Some((r, c));
                break 'search;
            }
        }
    }
    println!("first negative at {found:?}");

    for i in 1..=10 {
        if i % 3 != 0 {
            continue;
        }
        print!("{i} ");
    }
    println!();
}
```
```output
first negative at Some((1, 1))
3 6 9 
```

## while let

`while let Some(x) = stack.pop() { … }` repeats as long as the pattern matches: a neat way to drain a stack or queue.

```rust run
fn main() {
    let mut stack = vec![1, 2, 3];
    while let Some(top) = stack.pop() {
        print!("{top} ");
    }
    println!("empty: {}", stack.is_empty());
}
```
```output
3 2 1 empty: true
```

<!-- quiz -->
1. Does `0..5` include 5?
   - [ ] Yes
   - [x] No; `0..=5` does
   - [ ] Only in loops
   > `..` excludes the end, `..=` includes it.
2. What does `for x in v` do to the vector `v`?
   - [ ] Borrows it
   - [x] Moves it, so it cannot be used afterwards
   - [ ] Copies it
   > Use `&v` to borrow.
3. How does a `loop` return a value?
   - [ ] `return value`
   - [x] `break value`
   - [ ] It cannot
   > `let x = loop { … break 5; };`
4. What does `while let Some(x) = stack.pop()` do?
   - [x] Pops until the stack is empty
   - [ ] Pops once
   - [ ] Loops forever
   > pop returns None when empty.
<!-- /quiz -->
