---
title: Mini project: a gradebook
---

A complete program that uses what the Intermediate chapters teach: lists, maps, classes or structs, and errors. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Gradebook

Keep the scores of a class and answer commands, one per line (empty lines are ignored).

**Commands.**

- `add <name> <score>` adds a score from 0 to 100 to a student, creating the student the first time. It prints nothing.
- `remove <name>` removes a student and prints `removed <name>`.
- `top <k>` prints `top: ` and the names of the first k students in the ranking, joined by `, `.
- `report` prints one line per student, in ranking order: `<name> avg <average> best <highest score> n <number of scores>`.

After the last command print `students <how many>`.

**Ranking.** Highest average first; equal averages in alphabetical order of name.

**Average.** One decimal, rounded half up, with whole numbers only: compute `a10 = (sum * 10 + n / 2) / n` with integer division, then print `a10 / 10`, a dot and `a10 % 10`. Scores 1, 2 and 2 give `1.7`.

**Errors** print one line, and the program carries on with the next command:

- `error: bad score <x>` when the score is not a whole number from 0 to 100,
- `error: no student <name>` when `remove` names an unknown student,
- `error: bad number <k>` when k is not a whole number of at least 1,
- `error: usage: add <name> <score>` (or `usage: remove <name>`, `usage: top <k>`) when a command has the wrong number of words,
- `error: unknown command <word>` for anything else.

`top` and `report` print `(no students)` when the gradebook is empty.

Build it from three parts: a student type (name, scores, average, report line), a gradebook type that keeps the students in a map, and a `run` function that carries out one command and returns the lines to print. Report problems as errors (exceptions, or error values in Go, Rust, C and C++) and print them in one place, the main loop.

```rust starter
use std::collections::HashMap;
use std::io::{self, BufRead};

struct Student {
    name: String,
    scores: Vec<u32>,
}

impl Student {
    /// Ten times the average, rounded half up: 85.5 is 855.
    fn average10(&self) -> u32 {
        // your code here
        0
    }

    fn line(&self) -> String {
        // your code here
        self.name.clone()
    }
}

#[derive(Default)]
struct Gradebook {
    students: HashMap<String, Student>,
}

impl Gradebook {
    fn add(&mut self, name: &str, text: &str) -> Result<(), String> {
        // your code here
        Ok(())
    }

    fn remove(&mut self, name: &str) -> Result<(), String> {
        // your code here
        Ok(())
    }

    fn ranking(&self) -> Vec<&Student> {
        // your code here
        Vec::new()
    }
}

/// Carries out one command and returns the lines to print, or the error message.
fn run(book: &mut Gradebook, words: &[&str]) -> Result<Vec<String>, String> {
    // your code here
    Ok(Vec::new())
}

fn main() {
    let mut book = Gradebook::default();
    for raw in io::stdin().lock().lines() {
        let raw = raw.unwrap();
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut book, &words) {
            Ok(lines) => lines.iter().for_each(|l| println!("{l}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("students {}", book.students.len());
}
```

```rust solution
use std::collections::HashMap;
use std::io::{self, BufRead};

struct Student {
    name: String,
    scores: Vec<u32>,
}

impl Student {
    /// Ten times the average, rounded half up: 85.5 is 855.
    fn average10(&self) -> u32 {
        let n = self.scores.len() as u32;
        (self.scores.iter().sum::<u32>() * 10 + n / 2) / n
    }

    fn line(&self) -> String {
        let a = self.average10();
        let best = self.scores.iter().max().unwrap();
        format!("{} avg {}.{} best {} n {}", self.name, a / 10, a % 10, best, self.scores.len())
    }
}

#[derive(Default)]
struct Gradebook {
    students: HashMap<String, Student>,
}

fn whole(text: &str) -> Option<u32> {
    if text.is_empty() || !text.chars().all(|c| c.is_ascii_digit()) {
        return None;
    }
    text.parse().ok()
}

impl Gradebook {
    fn add(&mut self, name: &str, text: &str) -> Result<(), String> {
        let score = whole(text).filter(|s| *s <= 100).ok_or(format!("bad score {text}"))?;
        self.students
            .entry(name.to_string())
            .or_insert_with(|| Student { name: name.to_string(), scores: Vec::new() })
            .scores
            .push(score);
        Ok(())
    }

    fn remove(&mut self, name: &str) -> Result<(), String> {
        self.students.remove(name).map(|_| ()).ok_or(format!("no student {name}"))
    }

    fn ranking(&self) -> Vec<&Student> {
        let mut all: Vec<&Student> = self.students.values().collect();
        all.sort_by(|a, b| b.average10().cmp(&a.average10()).then_with(|| a.name.cmp(&b.name)));
        all
    }
}

/// Carries out one command and returns the lines to print, or the error message.
fn run(book: &mut Gradebook, words: &[&str]) -> Result<Vec<String>, String> {
    match (words[0], &words[1..]) {
        ("add", [name, score]) => book.add(name, score).map(|_| Vec::new()),
        ("add", _) => Err("usage: add <name> <score>".to_string()),
        ("remove", [name]) => book.remove(name).map(|_| vec![format!("removed {name}")]),
        ("remove", _) => Err("usage: remove <name>".to_string()),
        ("top", [k]) => {
            let k = whole(k).filter(|k| *k >= 1).ok_or(format!("bad number {k}"))?;
            let names: Vec<&str> = book.ranking().iter().take(k as usize).map(|s| s.name.as_str()).collect();
            Ok(if names.is_empty() { vec!["(no students)".to_string()] } else { vec![format!("top: {}", names.join(", "))] })
        }
        ("top", _) => Err("usage: top <k>".to_string()),
        ("report", _) => {
            let lines: Vec<String> = book.ranking().iter().map(|s| s.line()).collect();
            Ok(if lines.is_empty() { vec!["(no students)".to_string()] } else { lines })
        }
        (command, _) => Err(format!("unknown command {command}")),
    }
}

fn main() {
    let mut book = Gradebook::default();
    for raw in io::stdin().lock().lines() {
        let raw = raw.unwrap();
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut book, &words) {
            Ok(lines) => lines.iter().for_each(|l| println!("{l}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("students {}", book.students.len());
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Theory.** Each part has one job. A student knows its own scores and how to describe itself, so the rounding rule for the average lives in exactly one method. The gradebook owns the map from name to student: adding finds or creates the student, removing checks the name exists, and the ranking is a sort with two keys (average descending, then name ascending). `run` is the only part that knows the command words, and it never prints errors itself: it reports them, and the main loop turns every one into an `error:` line. That is why one bad command never stops the program.

**Practice.** Check the number of words before using them, and check that a score contains only digits before converting it, so `abc` or `-5` become a clean error instead of a crash. Keep the average as the whole number `a10` until the moment you print it; dividing with decimals and formatting afterwards rounds differently in different languages. For the ranking, sort by the negative average (or compare the averages the other way round) and then by name.
<!-- /task -->
