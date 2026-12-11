---
title: Exam: Files and data formats
---

<!-- quiz -->
1. What does `fs::write("a.txt", s)` do when a.txt exists?
   - [ ] Appends
   - [x] Replaces the contents
   - [ ] Returns an error
   > Use OpenOptions with append(true) to add.
2. What does `BufReader::lines()` yield?
   - [ ] `String` with the newline
   - [x] `io::Result<String>` without the newline
   - [ ] Bytes
   > Each read can fail, so each line is a Result.
3. Which value tells a missing file apart from other IO errors?
   - [x] `e.kind() == ErrorKind::NotFound`
   - [ ] The message text
   - [ ] The line number
   > Kinds are stable across systems.
<!-- /quiz -->

<!-- task -->
## Save and reload notes

Write every non-empty input line, trimmed, to `notes.txt`, one per line, numbering them as `<n>. <text>`. Then append a final line `(<count> notes)` using `OpenOptions`. Finally read the file back and print it exactly.

```rust starter
use std::fs;
use std::io;

fn main() -> io::Result<()> {
    let input = io::read_to_string(io::stdin())?;
    // your code here
    print!("{}", fs::read_to_string("notes.txt").unwrap_or_default());
    Ok(())
}
```

```rust solution
use std::fs::{self, OpenOptions};
use std::io::{self, Write};

fn main() -> io::Result<()> {
    let input = io::read_to_string(io::stdin())?;
    let notes: Vec<&str> = input
        .lines()
        .map(str::trim)
        .filter(|l| !l.is_empty())
        .collect();
    let mut text = String::new();
    for (i, note) in notes.iter().enumerate() {
        text += &format!("{}. {}\n", i + 1, note);
    }
    fs::write("notes.txt", text)?;
    let mut file = OpenOptions::new().append(true).open("notes.txt")?;
    writeln!(file, "({} notes)", notes.len())?;
    print!("{}", fs::read_to_string("notes.txt")?);
    Ok(())
}
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Theory.** `fs::write` creates or replaces the file, so running the program twice gives the same result. `OpenOptions::new().append(true)` opens the existing file for adding at the end, and `writeln!` works on any `Write`. Returning `io::Result<()>` from `main` lets `?` handle every IO step.

**Practice.** Filtering empty lines before numbering keeps the numbers consecutive.
<!-- /task -->

<!-- task -->
## CSV summary

The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back line by line with `BufReader`, skipping the header. Lines that do not have two fields or a numeric temperature are counted as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.

```rust starter
use std::fs::{self, File};
use std::io::{self, BufRead, BufReader};

fn main() -> io::Result<()> {
    let input = io::read_to_string(io::stdin())?;
    fs::write("temps.csv", input)?;
    let reader = BufReader::new(File::open("temps.csv")?);
    for line in reader.lines().skip(1) {
        let line = line?;
        // your code here
        println!("{line}");
    }
    Ok(())
}
```

```rust solution
use std::collections::BTreeMap;
use std::fs::{self, File};
use std::io::{self, BufRead, BufReader};

fn main() -> io::Result<()> {
    let input = io::read_to_string(io::stdin())?;
    fs::write("temps.csv", input)?;
    let reader = BufReader::new(File::open("temps.csv")?);
    let mut sums: BTreeMap<String, (f64, u32)> = BTreeMap::new();
    let mut bad = 0;
    for line in reader.lines().skip(1) {
        let line = line?;
        let fields: Vec<&str> = line.split(',').map(str::trim).collect();
        match fields[..] {
            [city, temp] => match temp.parse::<f64>() {
                Ok(t) => {
                    let e = sums.entry(city.to_string()).or_insert((0.0, 0));
                    e.0 += t;
                    e.1 += 1;
                }
                Err(_) => bad += 1,
            },
            _ => bad += 1,
        }
    }
    for (city, (sum, n)) in &sums {
        println!("{city} avg {:.1}", sum / *n as f64);
    }
    println!("bad lines: {bad}");
    Ok(())
}
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.5
out:
Bandung avg 24.0
Jakarta avg 32.2
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Theory.** `BufReader::lines()` reads the file in blocks and yields one `io::Result<String>` per line, so `?` handles read errors. `skip(1)` drops the header. Matching the field slice against `[city, temp]` accepts exactly two fields; anything else is a bad line. A `BTreeMap` of (sum, count) builds the averages and keeps cities sorted.

**Practice.** 32.25 prints as `32.2`: Rust rounds the binary value, and 32.25 sits exactly halfway, where it rounds to even.
<!-- /task -->
