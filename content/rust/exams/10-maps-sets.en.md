---
title: Exam: Maps, dictionaries and sets
---

<!-- quiz -->
1. Why do examples use `BTreeMap` when printing?
   - [ ] It is faster
   - [x] Its keys come out sorted, so output is predictable
   - [ ] HashMap cannot print
   > HashMap order is unspecified.
2. What does `map.entry(k).or_default()` give for a new key in `BTreeMap<String, Vec<u32>>`?
   - [x] A mutable reference to a new empty Vec
   - [ ] None
   - [ ] A panic
   > Then push onto it.
3. What does `a.intersection(&b)` contain?
   - [ ] Items in either set
   - [x] Items in both sets
   - [ ] Items only in a
   > union is "either", difference is "only in a".
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all text. Count words case-insensitively, where a word is a run of letters (anything else separates words). Print the 3 most frequent as `<word> <count>`, ties broken alphabetically. Print fewer if there are fewer distinct words.

```rust starter
use std::collections::HashMap;
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut counts: HashMap<String, usize> = HashMap::new();
    // your code here
    println!("{}", counts.len());
}
```

```rust solution
use std::collections::HashMap;
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut counts: HashMap<String, usize> = HashMap::new();
    for word in input
        .split(|c: char| !c.is_alphabetic())
        .filter(|w| !w.is_empty())
    {
        *counts.entry(word.to_lowercase()).or_insert(0) += 1;
    }
    let mut top: Vec<(String, usize)> = counts.into_iter().collect();
    top.sort_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(&b.0)));
    for (word, n) in top.iter().take(3) {
        println!("{word} {n}");
    }
}
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Theory.** `split` with a closure splits on every character the closure accepts; filtering empty pieces removes the gaps between consecutive separators. A `HashMap` has no order, so the result is moved into a `Vec` and sorted by count (descending) then word.

**Practice.** `take(3)` prints at most three, and fewer when the list is shorter.
<!-- /task -->

<!-- task -->
## Class overlap

The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty, names may repeat). Print three lines: `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by a comma and a space, or `-` when empty.

```rust starter
use std::collections::BTreeSet;
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let a: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    let b: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    // your code here
    println!("{} {}", a.len(), b.len());
}
```

```rust solution
use std::collections::BTreeSet;
use std::io;

fn show<'a>(items: impl Iterator<Item = &'a &'a str>) -> String {
    let list: Vec<&str> = items.copied().collect();
    if list.is_empty() {
        "-".to_string()
    } else {
        list.join(", ")
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let a: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    let b: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    println!("both: {}", show(a.intersection(&b)));
    println!("only A: {}", show(a.difference(&b)));
    println!("only B: {}", show(b.difference(&a)));
}
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Theory.** Collecting into a `BTreeSet` removes repeats and keeps names sorted, so the set operations come out in order with no extra sort. `intersection` and `difference` return iterators of references into the sets.

**Practice.** `unwrap_or("")` treats a missing line as empty, and one helper formats all three answers, including the `-` case.
<!-- /task -->
