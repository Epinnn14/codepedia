---
title: Maps, dictionaries and sets
level: intermediate
minutes: 25
summary: HashMap and BTreeMap, get and the entry API, counting and grouping, HashSet and BTreeSet operations, and which keys are allowed.
---

## HashMap and BTreeMap

`HashMap<K, V>` stores values by key with fast lookups and **no order**; `BTreeMap<K, V>` keeps keys **sorted**. Both come from `std::collections`. `insert` adds or replaces, `get` returns an `Option<&V>`, `remove` deletes, `contains_key` tests.

<!-- diagram: hash-buckets -->

```rust run
use std::collections::{BTreeMap, HashMap};

fn main() {
    let mut stock: BTreeMap<&str, u32> = BTreeMap::new();
    stock.insert("rice", 25);
    stock.insert("salt", 4);
    stock.insert("coffee", 7);
    if let Some(salt) = stock.get_mut("salt") {
        *salt -= 1;
    }
    println!("{stock:?} {}", stock.len());
    println!(
        "{:?} {} {}",
        stock.get("tea"),
        stock.get("tea").copied().unwrap_or(0),
        stock.contains_key("rice")
    );
    stock.remove("rice");
    for (item, qty) in &stock {
        println!("{item} {qty}");
    }

    let prices: HashMap<&str, u32> = HashMap::from([("tea", 5000), ("cake", 18000)]);
    println!("{}", prices["tea"]);
}
```
```output
{"coffee": 7, "rice": 25, "salt": 3} 3
None 0 true
coffee 7
salt 3
5000
```

`prices["tea"]` panics if the key is missing; `get` is the safe version. Printing a `HashMap` shows its entries in an arbitrary order, so examples and tests use `BTreeMap` or sort the keys.

## The entry API

`map.entry(key)` gives a handle to the slot for that key, whether it exists or not. `.or_insert(0)` returns a mutable reference to the existing value or to a freshly inserted default, which makes counting and grouping one line each.

```rust run
use std::collections::BTreeMap;

fn main() {
    let text = "the cat and the hat and the bat";
    let mut counts: BTreeMap<&str, usize> = BTreeMap::new();
    for word in text.split_whitespace() {
        *counts.entry(word).or_insert(0) += 1;
    }
    println!("{counts:?}");

    let mut by_letter: BTreeMap<char, Vec<&str>> = BTreeMap::new();
    for word in text.split_whitespace() {
        by_letter
            .entry(word.chars().next().unwrap())
            .or_default()
            .push(word);
    }
    println!("{by_letter:?}");

    let mut top: Vec<(&str, usize)> = counts.into_iter().collect();
    top.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0)));
    println!("{:?}", &top[..2]);
}
```
```output
{"and": 2, "bat": 1, "cat": 1, "hat": 1, "the": 3}
{'a': ["and", "and"], 'b': ["bat"], 'c': ["cat"], 'h': ["hat"], 't': ["the", "the", "the"]}
[("the", 3), ("and", 2)]
```

`or_default()` inserts the type's default (`0`, an empty `Vec`, …). `into_iter()` consumes the map and yields owned `(key, value)` pairs.

## Sets

`HashSet<T>` and `BTreeSet<T>` hold unique values. `insert` returns `false` when the value was already present. Set algebra returns iterators: `intersection`, `union`, `difference`, `symmetric_difference`; `is_subset` answers inclusion.

```rust run
use std::collections::BTreeSet;

fn main() {
    let morning: BTreeSet<&str> = ["Ana", "Budi", "Cici"].into_iter().collect();
    let evening: BTreeSet<&str> = ["Cici", "Dedi"].into_iter().collect();
    let mut seen = BTreeSet::new();
    println!("{} {}", seen.insert("Ana"), seen.insert("Ana"));

    let both: Vec<_> = morning.intersection(&evening).collect();
    let all: Vec<_> = morning.union(&evening).collect();
    let only_morning: Vec<_> = morning.difference(&evening).collect();
    println!("{both:?} {all:?} {only_morning:?}");

    let mut unique = vec![3, 1, 3, 2, 1];
    unique.sort();
    unique.dedup();
    println!("{unique:?}");
}
```
```output
true false
["Cici"] ["Ana", "Budi", "Cici", "Dedi"] ["Ana", "Budi"]
[1, 2, 3]
```

## What can be a key

`HashMap` keys must implement `Eq` and `Hash`; `BTreeMap` keys must implement `Ord`. Integers, strings, chars, bools and tuples of them qualify, and your own structs do once you add `#[derive(PartialEq, Eq, Hash)]` (or `PartialOrd, Ord`). Floats do not implement `Eq`, so they cannot be keys directly.

```rust run
use std::collections::HashMap;

#[derive(Debug, PartialEq, Eq, Hash, Clone, Copy)]
struct Cell {
    row: u8,
    col: u8,
}

fn main() {
    let mut board = HashMap::new();
    board.insert(Cell { row: 0, col: 0 }, 'X');
    board.insert(Cell { row: 1, col: 1 }, 'O');
    println!(
        "{:?} {:?} {}",
        board.get(&Cell { row: 1, col: 1 }),
        board.get(&Cell { row: 2, col: 2 }),
        board.len()
    );
}
```
```output
Some('O') None 2
```

<!-- quiz -->
1. Which map keeps its keys sorted?
   - [ ] `HashMap`
   - [x] `BTreeMap`
   - [ ] Both
   > HashMap has no defined order.
2. What does `*map.entry(w).or_insert(0) += 1` do?
   - [x] Counts w, starting at 0 for a new key
   - [ ] Replaces the map
   - [ ] Panics on new keys
   > or_insert returns a mutable reference to the value.
3. What does `set.insert(x)` return when x is already there?
   - [ ] `true`
   - [x] `false`
   - [ ] A panic
   > Useful to detect duplicates.
4. Why can’t `f64` be a HashMap key?
   - [ ] It is too big
   - [x] It does not implement Eq and Hash (because of NaN)
   - [ ] Only strings can be keys
   > Round or wrap the value first.
<!-- /quiz -->
