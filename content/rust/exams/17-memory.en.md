---
title: Exam: Memory, references and copying
---

<!-- quiz -->
1. What happens to a `String` passed by value to a function?
   - [ ] It is copied
   - [x] Ownership moves into the function
   - [ ] It is borrowed
   > Pass `&s` to lend it instead.
2. Which types are copied instead of moved?
   - [x] Types that implement `Copy`, like integers and bool
   - [ ] All types
   - [ ] Vec and String
   > Heap-owning types are moved.
3. What does `RefCell::borrow_mut` do if another borrow is active?
   - [ ] Waits
   - [x] Panics at run time
   - [ ] Returns a copy
   > RefCell checks borrows at run time.
<!-- /quiz -->

<!-- task -->
## Borrow, do not move

Implement `fn longest<'a>(words: &'a [String]) -> Option<&'a str>` (first longest on ties) and `fn shout_all(words: &mut Vec<String>)` that upper-cases every word in place. Read words from the input, print the longest (or `none`), call `shout_all`, then print the words joined by spaces and finally the original count. The vector must not be cloned.

```rust starter
use std::io;

fn longest<'a>(words: &'a [String]) -> Option<&'a str> {
    // your code here
    None
}

fn shout_all(words: &mut Vec<String>) {}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut words: Vec<String> = input.split_whitespace().map(String::from).collect();
    println!("{:?}", longest(&words));
    shout_all(&mut words);
    println!("{}", words.len());
}
```

```rust solution
use std::io;

fn longest<'a>(words: &'a [String]) -> Option<&'a str> {
    let mut best: Option<&'a str> = None;
    for w in words {
        if best.map_or(true, |b| w.chars().count() > b.chars().count()) {
            best = Some(w);
        }
    }
    best
}

fn shout_all(words: &mut Vec<String>) {
    for w in words.iter_mut() {
        *w = w.to_uppercase();
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut words: Vec<String> = input.split_whitespace().map(String::from).collect();
    match longest(&words) {
        Some(w) => println!("{w}"),
        None => println!("none"),
    }
    shout_all(&mut words);
    println!("{}", words.join(" "));
    println!("{}", words.len());
}
```

```tests
in:
nasi goreng spesial
out:
spesial
NASI GORENG SPESIAL
3
---
in:
ab cd
ef
out:
ab
AB CD EF
3
---
in:
out:
none

0
```

<!-- explain -->
**Theory.** `longest` only reads, so it borrows `&[String]`; the lifetime `'a` says the returned `&str` points into that slice. The borrow ends after the `match` uses it, which is why `shout_all(&mut words)` is allowed afterwards: shared and mutable borrows never overlap. `iter_mut` gives `&mut String`, and `*w = …` replaces each value in place.

**Practice.** Using `>` (not `>=`) keeps the first word on ties.
<!-- /task -->

<!-- task -->
## Shared playlist

Two users share one playlist through `Rc<RefCell<Vec<String>>>`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show`, where user is `a` or `b`; each user holds their own `Rc` clone. `remove` deletes the first match or prints `not found`. `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. At the end print `owners <n>` with the strong count.

```rust starter
use std::cell::RefCell;
use std::io;
use std::rc::Rc;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let playlist = Rc::new(RefCell::new(Vec::<String>::new()));
    // your code here
    println!("owners {}", Rc::strong_count(&playlist));
}
```

```rust solution
use std::cell::RefCell;
use std::io;
use std::rc::Rc;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let playlist = Rc::new(RefCell::new(Vec::<String>::new()));
    let a = Rc::clone(&playlist);
    let b = Rc::clone(&playlist);
    for line in input.lines() {
        let mut parts = line.splitn(3, ' ');
        let user = parts.next().unwrap();
        let cmd = parts.next().unwrap_or("");
        let song = parts.next().unwrap_or("").to_string();
        let list = if user == "a" { &a } else { &b };
        match cmd {
            "add" => list.borrow_mut().push(song),
            "remove" => {
                let mut songs = list.borrow_mut();
                match songs.iter().position(|s| *s == song) {
                    Some(i) => {
                        songs.remove(i);
                    }
                    None => println!("not found"),
                }
            }
            _ => {
                let songs = list.borrow();
                if songs.is_empty() {
                    println!("{user}: empty");
                } else {
                    println!("{user}: {}", songs.join(", "));
                }
            }
        }
    }
    println!("owners {}", Rc::strong_count(&playlist));
}
```

```tests
in:
a add Bengawan Solo
b add Rayuan Pulau Kelapa
a show
out:
a: Bengawan Solo, Rayuan Pulau Kelapa
owners 3
---
in:
b show
a remove X
out:
b: empty
not found
owners 3
---
in:
a add x
b remove x
a show
b add y
b add y
a remove y
b show
out:
a: empty
b: y
owners 3
```

<!-- explain -->
**Theory.** `Rc` gives several owners of the same vector, and `Rc::strong_count` counts them: the original plus two clones is 3. `Rc` alone only allows reading, so `RefCell` adds mutation with borrow checks at run time. Each `borrow_mut()` guard is dropped at the end of its arm, so the next command can borrow again.

**Practice.** `splitn(3, ' ')` keeps spaces inside the song title.
<!-- /task -->
