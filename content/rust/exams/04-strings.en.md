---
title: Exam: Strings and text
---

<!-- quiz -->
1. What is the difference between `String` and `&str`?
   - [x] `String` owns growable text; `&str` borrows text
   - [ ] None
   - [ ] `&str` is mutable
   > Functions usually take `&str`.
2. Why is `s[0]` not allowed on a String?
   - [x] Strings are UTF-8, so a byte index may split a character
   - [ ] Strings are immutable
   - [ ] It is allowed
   > Use `chars().nth(0)` instead.
3. What does `"a,b,,c".split(',').count()` return?
   - [ ] 3
   - [x] 4
   - [ ] 5
   > Empty pieces between separators are kept.
<!-- /quiz -->

<!-- task -->
## Initials and title case

Read a full name (words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case) on the first line and the initials with dots (`B.S.`) on the second.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let words: Vec<&str> = input.split_whitespace().collect();
    // your code here
    println!("{}", words.len());
}
```

```rust solution
use std::io;

fn title(word: &str) -> String {
    let mut chars = word.chars();
    match chars.next() {
        Some(first) => first.to_uppercase().collect::<String>() + &chars.as_str().to_lowercase(),
        None => String::new(),
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let words: Vec<&str> = input.split_whitespace().collect();
    let titled: Vec<String> = words.iter().map(|w| title(w)).collect();
    println!("{}", titled.join(" "));
    let initials: String = titled
        .iter()
        .map(|w| format!("{}.", w.chars().next().unwrap()))
        .collect();
    println!("{initials}");
}
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
élise
out:
Élise
É.
```

<!-- explain -->
**Theory.** `split_whitespace` ignores runs of spaces and the trailing newline. `char::to_uppercase` returns an iterator because some characters become several (`ß` becomes `SS`), so it is collected into a `String`. `chars.as_str()` gives the rest of the word after the first character.

**Practice.** Collecting an iterator of `String`s into a `String` concatenates them.
<!-- /task -->

<!-- task -->
## Palindrome check

Each line is a phrase. Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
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
        let clean: Vec<char> = line
            .chars()
            .filter(|c| c.is_alphanumeric())
            .flat_map(|c| c.to_lowercase())
            .collect();
        let same = clean.iter().eq(clean.iter().rev());
        println!("{}", if same { "yes" } else { "no" });
    }
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Theory.** Comparing characters, not bytes, keeps non-ASCII letters intact. `is_alphanumeric` keeps letters and digits from any script. `iter().eq(iter().rev())` compares two iterators element by element without building a reversed copy.

**Practice.** `flat_map(|c| c.to_lowercase())` flattens the iterator each character produces.
<!-- /task -->
