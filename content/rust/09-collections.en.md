---
title: Lists, arrays and tuples
level: intermediate
minutes: 25
summary: Fixed arrays, Vec and its methods, slices, sorting with sort_by_key and sort_by, tuples, and indexing safely with get.
---

## Arrays, Vec and slices

- An **array** `[i32; 3]` has a fixed length known at compile time and lives inline (often on the stack).
- A **Vec** `Vec<i32>` is a growable list on the heap: `vec![…]`, `push`, `pop`, `insert`, `remove`, `len`.
- A **slice** `&[i32]` borrows a run of elements from either; functions take slices to accept both.

Indexing with `v[i]` panics when `i` is out of range; `v.get(i)` returns an `Option` instead.

<!-- diagram: list-index -->

```rust run
fn main() {
    let week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
    println!("{} {} {:?}", week.len(), week[0], &week[5..]);

    let mut queue = vec!["Ana", "Budi", "Cici"];
    queue.push("Dedi");
    queue.insert(0, "Eka");
    let removed = queue.remove(2);
    let last = queue.pop();
    println!("{queue:?} {removed} {last:?}");
    println!(
        "{:?} {:?} {}",
        queue.get(1),
        queue.get(10),
        queue.contains(&"Ana")
    );
    let first_two = &queue[..2];
    println!("{first_two:?}");
}
```
```output
7 Mon ["Sat", "Sun"]
["Eka", "Ana", "Cici"] Budi Some("Dedi")
Some("Ana") None true
["Eka", "Ana"]
```

`{:?}` prints vectors, arrays and slices in Debug form. `contains` takes a reference to the value it looks for.

## Sorting and searching

`sort()` sorts in place (elements must be orderable); floats are not totally ordered, so they use `sort_by(|a, b| a.total_cmp(b))`. `sort_by_key(|x| key)` sorts by a derived key, and `sort_by` takes a comparison that returns an `Ordering`; chain tie-breakers with `then_with`. `iter().position`, `iter().max()`, `binary_search` and `dedup` cover most searches.

```rust run
fn main() {
    let mut nums = vec![10, 9, 1, 25, 9];
    nums.sort();
    println!(
        "{nums:?} {:?} {:?}",
        nums.binary_search(&25),
        nums.iter().max()
    );
    nums.dedup();
    nums.reverse();
    println!("{nums:?}");

    let mut products = vec![
        ("tea", 5000),
        ("cake", 18000),
        ("rice", 12000),
        ("milk", 12000),
    ];
    products.sort_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(b.0)));
    println!("{products:?}");
    products.sort_by_key(|p| p.0.len());
    println!("{:?}", products.iter().map(|p| p.0).collect::<Vec<_>>());
    let mut prices: Vec<f64> = vec![2.5, 1.25, 3.0];
    prices.sort_by(|a, b| a.total_cmp(b));
    println!("{prices:?}");
}
```
```output
[1, 9, 9, 10, 25] Ok(4) Some(25)
[25, 10, 9, 1]
[("cake", 18000), ("milk", 12000), ("rice", 12000), ("tea", 5000)]
["tea", "cake", "milk", "rice"]
[1.25, 2.5, 3.0]
```

`sort_by_key` is **stable**: items with equal keys keep their previous order, which is why the earlier sort still shows among names of the same length.

## Tuples

A tuple groups a fixed number of values of possibly different types: `(String, u32)`. Access fields with `.0`, `.1`, or destructure them with `let (name, age) = person;`. For anything long-lived, a struct with named fields (lesson 11) is clearer.

```rust run
fn min_max(values: &[i32]) -> Option<(i32, i32)> {
    let first = *values.first()?;
    Some(
        values
            .iter()
            .fold((first, first), |(lo, hi), &v| (lo.min(v), hi.max(v))),
    )
}

fn main() {
    let person = ("Sari", 24);
    let (name, age) = person;
    println!("{name} {age} {}", person.0);
    println!("{:?} {:?}", min_max(&[7, 3, 9, 4]), min_max(&[]));

    let rows = 3;
    let cols = 4;
    let mut grid = vec![vec![0; cols]; rows];
    grid[1][2] = 7;
    for row in &grid {
        println!("{row:?}");
    }
}
```
```output
Sari 24 Sari
Some((3, 9)) None
[0, 0, 0, 0]
[0, 0, 7, 0]
[0, 0, 0, 0]
```

`vec![vec![0; cols]; rows]` clones the inner vector for each row, so every row is independent. The `?` in `min_max` returns `None` early when the slice is empty (lesson 13 covers `?`).

<!-- quiz -->
1. What does `v.get(10)` return on a 3-element vector?
   - [ ] A panic
   - [x] `None`
   - [ ] `0`
   > `v[10]` would panic.
2. Which parameter type accepts arrays, vectors and parts of them?
   - [ ] `Vec<T>`
   - [x] `&[T]`
   - [ ] `[T; 3]`
   > Slices borrow a run of elements.
3. Why do floats need `sort_by(|a, b| a.total_cmp(b))`?
   - [ ] Floats are slow
   - [x] NaN makes float order partial, so `sort()` is not available
   - [ ] It is a style rule
   > total_cmp defines a total order.
4. Is `sort_by_key` stable?
   - [x] Yes
   - [ ] No
   - [ ] Only for numbers
   > Equal keys keep their order; sort_unstable is faster but not stable.
<!-- /quiz -->
