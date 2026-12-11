---
title: Memory, references and copying
level: advanced
minutes: 35
summary: Ownership and moves, Copy types, clone, borrowing with & and &mut, the one-writer rule, lifetimes in signatures, Box, Rc and RefCell, and Drop.
---

## Ownership

Every value in Rust has exactly one **owner**, a variable. When the owner goes out of scope, the value is freed: no garbage collector and no manual `free`. Assigning a heap value such as a `String` or `Vec` to another variable, or passing it to a function, **moves** ownership; the old name can no longer be used. Small plain values (`i32`, `f64`, `bool`, `char`, tuples of them) implement `Copy` and are duplicated instead.

<!-- diagram: names-objects -->

```rust run
fn shout(s: String) -> String {
    s.to_uppercase()
}

fn main() {
    let a = 5;
    let b = a; // Copy: both usable
    println!("{a} {b}");

    let name = String::from("dewi");
    let moved = name; // move: `name` is no longer valid
                      // println!("{name}"); // error[E0382]: borrow of moved value
    println!("{moved}");

    let loud = shout(moved.clone()); // clone: a deep copy, both stay usable
    println!("{moved} {loud}");
    let gone = shout(moved); // moved into the function
    println!("{gone}");
}
```
```output
5 5
dewi
dewi DEWI
DEWI
```

`clone()` is explicit on purpose: copying a large `Vec` costs time and memory, so Rust makes you write it.

## Borrowing

Most functions only need to look at a value, so they **borrow** it with a reference: `&T` to read, `&mut T` to change. The compiler enforces one rule: at any moment you can have **either** any number of `&T` **or** exactly one `&mut T`. That rule is what rules out data races and iterator invalidation at compile time.

<!-- diagram: shallow-copy -->

```rust run
fn total(items: &[u32]) -> u32 {
    items.iter().sum()
}

fn add_bonus(items: &mut Vec<u32>, bonus: u32) {
    for x in items.iter_mut() {
        *x += bonus;
    }
    items.push(bonus);
}

fn main() {
    let mut scores = vec![70, 80];
    let r1 = &scores;
    let r2 = &scores;
    println!("{} {}", total(r1), r2.len());

    add_bonus(&mut scores, 5);
    println!("{scores:?}");

    let first = &scores[0];
    // scores.push(1); // error[E0502]: cannot borrow as mutable while `first` is in use
    println!("{first}");
    scores.push(1); // fine: `first` is no longer used
    println!("{scores:?}");
}
```
```output
150 2
[75, 85, 5]
75
[75, 85, 5, 1]
```

The commented `push` would reallocate the vector while `first` still points into it; in C++ that is a dangling pointer, in Rust it does not compile.

## Lifetimes

A reference must never outlive the value it points to. Usually the compiler works this out alone. When a function returns a reference derived from several inputs, you name a **lifetime** `'a` to say which input it comes from.

```rust run
fn longer<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() {
        a
    } else {
        b
    }
}

struct Highlight<'t> {
    text: &'t str,
}

impl<'t> Highlight<'t> {
    fn first_word(&self) -> &'t str {
        self.text.split_whitespace().next().unwrap_or("")
    }
}

fn main() {
    let city = String::from("Yogyakarta");
    let result;
    {
        let other = String::from("Solo");
        println!("{}", longer(&city, &other));
        result = longer(&city, "Bandung");
    }
    println!("{result}");
    let h = Highlight {
        text: "borrowed text here",
    };
    println!("{}", h.first_word());
}
```
```output
Yogyakarta
Yogyakarta
borrowed
```

## Box, Rc and RefCell

- `Box<T>` puts one value on the heap with a single owner; needed for recursive types and trait objects.
- `Rc<T>` allows **several owners** of read-only data; it counts references and frees the value when the last one goes. (`Arc` is the thread-safe version.)
- `RefCell<T>` moves the borrow check to run time: `borrow_mut()` panics if another borrow is active. `Rc<RefCell<T>>` is the usual "shared and mutable" combination.

`Drop` runs code when a value is freed, which is how files close and locks release automatically.

```rust run
use std::cell::RefCell;
use std::rc::Rc;

#[derive(Debug)]
enum List {
    Node(i32, Box<List>),
    End,
}

struct Noisy(&'static str);

impl Drop for Noisy {
    fn drop(&mut self) {
        println!("drop {}", self.0);
    }
}

fn main() {
    let list = List::Node(1, Box::new(List::Node(2, Box::new(List::End))));
    println!("{list:?}");

    let cart = Rc::new(RefCell::new(vec!["rice"]));
    let alias = Rc::clone(&cart);
    alias.borrow_mut().push("tea");
    println!("{:?} owners={}", cart.borrow(), Rc::strong_count(&cart));
    drop(alias);
    println!("owners={}", Rc::strong_count(&cart));

    let _a = Noisy("a");
    {
        let _b = Noisy("b");
        println!("inner scope ends");
    }
    println!("main ends");
}
```
```output
Node(1, Node(2, End))
["rice", "tea"] owners=2
owners=1
inner scope ends
drop b
main ends
drop a
```

Values are dropped in reverse order of creation at the end of their scope, so `b` goes first, then `a` after `main ends`.

<!-- quiz -->
1. After `let b = a;` with `a: String`, can you still use `a`?
   - [ ] Yes
   - [x] No, ownership moved to b
   - [ ] Only to read
   > Use `a.clone()` or `&a` to keep it.
2. Which combination of borrows is allowed at the same time?
   - [x] Many `&T`, or one `&mut T`
   - [ ] Many `&mut T`
   - [ ] `&T` and `&mut T` together
   > This rule prevents data races.
3. What does `Rc::strong_count` report?
   - [ ] Bytes used
   - [x] How many Rc owners share the value
   - [ ] Number of borrows
   > The value is freed when it reaches zero.
4. What does `'a` in `fn longer<'a>(a: &'a str, b: &'a str) -> &'a str` promise?
   - [x] The result lives no longer than both inputs
   - [ ] The strings are copied
   - [ ] Nothing
   > Lifetimes describe, they do not extend.
<!-- /quiz -->
