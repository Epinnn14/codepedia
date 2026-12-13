---
title: Mini project: a ledger with undo
---

A complete program that uses what the Advanced chapters teach: functions as values, references and copies, and keeping data correct when something goes wrong. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Ledger with undo

Keep the accounts of a small shop and answer commands, one per line (empty lines are ignored). Every account is a list of signed changes; its balance is their sum.

**Commands.**

- `open <name> <amount>` opens an account whose first change is `+amount`.
- `deposit <name> <amount>` adds `+amount`; `withdraw <name> <amount>` adds `-amount`.
- `transfer <from> <to> <amount>` adds `-amount` to the first account and `+amount` to the second.
- `undo` takes back the last command that changed something and prints `undone <that command>`, its words joined by single spaces. Several `undo` in a row go further back.
- `history <name>` prints `<name>: ` and the changes with their sign, joined by `, `, for example `sari: +100, -30, +20`.
- `report` prints `<name> <balance>` for every account, highest balance first and equal balances in alphabetical order, then `total <sum of all balances>`. With no accounts it prints `(no accounts)`.

The changing commands (open, deposit, withdraw, transfer) print nothing. After the last command print `accounts <how many>`.

**Errors** print one line, change nothing, and cannot be undone. Check in this order:

1. `error: unknown command <word>`,
2. `error: usage: <command and its words>` when the number of words is wrong, for example `usage: transfer <from> <to> <amount>` or `usage: undo`,
3. `error: bad amount <x>` when the amount is not a whole number from 1 to 999999 written with digits only,
4. `error: account exists <name>` (open), `error: no account <name>` (every other command, the first name first),
5. `error: same account` when a transfer names one account twice,
6. `error: insufficient funds <name>` when a withdraw or transfer would make a balance negative,
7. `error: nothing to undo`.

Build `undo` from snapshots: before a command changes anything, keep a copy of all accounts together with the command, and `undo` puts the last copy back. The copy must be deep (copy the lists, not only the map), or later changes will leak into it. Use your language's functional tools (map, filter, sum, sort with a key) for `history` and `report`.

```rust starter
use std::collections::HashMap;
use std::io::{self, Read};

type Accounts = HashMap<String, Vec<i64>>; // name -> signed changes

fn usage(command: &str) -> Option<(&'static str, usize)> {
    Some(match command {
        "open" => ("open <name> <amount>", 2),
        "deposit" => ("deposit <name> <amount>", 2),
        "withdraw" => ("withdraw <name> <amount>", 2),
        "transfer" => ("transfer <from> <to> <amount>", 3),
        "undo" => ("undo", 0),
        "history" => ("history <name>", 1),
        "report" => ("report", 0),
        _ => return None,
    })
}

/// A whole number from 1 to 999999, written with digits only.
fn amount(text: &str) -> Result<i64, String> {
    // your code here
    Ok(0)
}

#[derive(Default)]
struct Ledger {
    accounts: Accounts,
    undo: Vec<(String, Accounts)>, // command line, accounts before it
}

impl Ledger {
    /// A deep copy: the vectors are copied too, so later changes cannot reach it.
    fn snapshot(&self) -> Accounts {
        // your code here
        Accounts::new()
    }

    fn balance(&self, name: &str) -> i64 {
        // your code here
        0
    }

    fn ranking(&self) -> Vec<String> {
        // your code here
        Vec::new()
    }
}

/// Carries out one command and returns the lines to print, or an error.
fn run(ledger: &mut Ledger, words: &[&str]) -> Result<Vec<String>, String> {
    // your code here
    Ok(Vec::new())
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut ledger = Ledger::default();
    for raw in input.lines() {
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut ledger, &words) {
            Ok(lines) => lines.iter().for_each(|line| println!("{line}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("accounts {}", ledger.accounts.len());
}
```

```rust solution
use std::collections::HashMap;
use std::io::{self, Read};

type Accounts = HashMap<String, Vec<i64>>; // name -> signed changes

fn usage(command: &str) -> Option<(&'static str, usize)> {
    Some(match command {
        "open" => ("open <name> <amount>", 2),
        "deposit" => ("deposit <name> <amount>", 2),
        "withdraw" => ("withdraw <name> <amount>", 2),
        "transfer" => ("transfer <from> <to> <amount>", 3),
        "undo" => ("undo", 0),
        "history" => ("history <name>", 1),
        "report" => ("report", 0),
        _ => return None,
    })
}

/// A whole number from 1 to 999999, written with digits only.
fn amount(text: &str) -> Result<i64, String> {
    let digits = (1..=6).contains(&text.len()) && text.bytes().all(|b| b.is_ascii_digit());
    match text.parse::<i64>() {
        Ok(n) if digits && n >= 1 => Ok(n),
        _ => Err(format!("bad amount {text}")),
    }
}

#[derive(Default)]
struct Ledger {
    accounts: Accounts,
    undo: Vec<(String, Accounts)>, // command line, accounts before it
}

impl Ledger {
    /// A deep copy: the vectors are copied too, so later changes cannot reach it.
    fn snapshot(&self) -> Accounts {
        self.accounts.clone()
    }

    fn balance(&self, name: &str) -> i64 {
        self.accounts[name].iter().sum()
    }

    fn need(&self, name: &str) -> Result<(), String> {
        if self.accounts.contains_key(name) { Ok(()) } else { Err(format!("no account {name}")) }
    }

    fn ranking(&self) -> Vec<String> {
        let mut names: Vec<String> = self.accounts.keys().cloned().collect();
        names.sort_by(|x, y| self.balance(y).cmp(&self.balance(x)).then_with(|| x.cmp(y)));
        names
    }
}

/// Carries out one command and returns the lines to print, or an error.
fn run(ledger: &mut Ledger, words: &[&str]) -> Result<Vec<String>, String> {
    let (command, args) = (words[0], &words[1..]);
    let (help, size) = usage(command).ok_or(format!("unknown command {command}"))?;
    if args.len() != size {
        return Err(format!("usage: {help}"));
    }
    match command {
        "undo" => {
            let (line, before) = ledger.undo.pop().ok_or("nothing to undo")?;
            ledger.accounts = before;
            return Ok(vec![format!("undone {line}")]);
        }
        "history" => {
            ledger.need(args[0])?;
            let parts: Vec<String> = ledger.accounts[args[0]].iter().map(|c| format!("{c:+}")).collect();
            return Ok(vec![format!("{}: {}", args[0], parts.join(", "))]);
        }
        "report" => {
            if ledger.accounts.is_empty() {
                return Ok(vec!["(no accounts)".to_string()]);
            }
            let mut lines: Vec<String> = ledger.ranking().iter().map(|n| format!("{n} {}", ledger.balance(n))).collect();
            let total: i64 = ledger.accounts.keys().map(|n| ledger.balance(n)).sum();
            lines.push(format!("total {total}"));
            return Ok(lines);
        }
        _ => {}
    }
    let a = amount(args[args.len() - 1])?;
    let before = ledger.snapshot();
    match command {
        "open" => {
            if ledger.accounts.contains_key(args[0]) {
                return Err(format!("account exists {}", args[0]));
            }
            ledger.accounts.insert(args[0].to_string(), vec![a]);
        }
        "deposit" => {
            ledger.need(args[0])?;
            ledger.accounts.get_mut(args[0]).unwrap().push(a);
        }
        "withdraw" => {
            ledger.need(args[0])?;
            if ledger.balance(args[0]) < a {
                return Err(format!("insufficient funds {}", args[0]));
            }
            ledger.accounts.get_mut(args[0]).unwrap().push(-a);
        }
        _ => {
            let (src, dst) = (args[0], args[1]);
            ledger.need(src)?;
            ledger.need(dst)?;
            if src == dst {
                return Err("same account".to_string());
            }
            if ledger.balance(src) < a {
                return Err(format!("insufficient funds {src}"));
            }
            ledger.accounts.get_mut(src).unwrap().push(-a);
            ledger.accounts.get_mut(dst).unwrap().push(a);
        }
    }
    ledger.undo.push((words.join(" "), before));
    Ok(Vec::new())
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut ledger = Ledger::default();
    for raw in input.lines() {
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut ledger, &words) {
            Ok(lines) => lines.iter().for_each(|line| println!("{line}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("accounts {}", ledger.accounts.len());
}
```

```tests
in:
open sari 100
open budi 50
deposit budi 70
withdraw sari 30
transfer budi sari 20
history sari
history budi
report
out:
sari: +100, -30, +20
budi: +50, +70, -20
budi 100
sari 90
total 190
accounts 2
---
in:
open ana 10
withdraw ana 11
transfer ana ana 5
transfer ana zed 5
deposit zed 1
open ana 5
deposit ana -3
deposit ana 0
withdraw  ana  4
history ana
fly away
out:
error: insufficient funds ana
error: same account
error: no account zed
error: no account zed
error: account exists ana
error: bad amount -3
error: bad amount 0
ana: +10, -4
error: unknown command fly
accounts 1
---
in:
undo
open x 5
open y 5
deposit x 10
undo
undo
report
history y
undo
report
undo
out:
error: nothing to undo
undone deposit x 10
undone open y 5
x 5
total 5
error: no account y
undone open x 5
(no accounts)
error: nothing to undo
accounts 0
---
in:
open a 7
open b 9
open c 7
transfer b c 2
report
undo extra
report now
history
transfer a b
undo
report
out:
c 9
a 7
b 7
total 23
error: usage: undo
error: usage: report
error: usage: history <name>
error: usage: transfer <from> <to> <amount>
undone transfer b c 2
b 9
a 7
c 7
total 23
accounts 3
```

<!-- explain -->
**Theory.** `undo` works because every change is preceded by a snapshot of the whole ledger, and a snapshot is only safe when it shares nothing with the live data. A map holds references to its lists: copying only the map gives a new map that points at the same lists, so the next deposit would change the "old" copy too, and `undo` would bring back a state that already contains the change. A deep copy copies every list as well. (In C the arrays live inside the struct, so copying the struct is already deep; in PHP arrays are copied when assigned; in Rust `clone` copies everything it owns.) The second idea is to check everything before changing anything: a transfer that fails half way would leave money missing, so every check runs first and the two changes happen together at the end.

**Practice.** Keep the order of the checks exactly as listed; the tests depend on it, and it is the order a reader expects (is this a command, is it complete, is the amount sensible, do the accounts exist, does the money cover it). Take the snapshot before the first change but push it only after the command succeeded, so a failed command can never be undone. A balance is `sum` over the changes, `history` is a `map` from each change to its signed text joined with `, `, and the ranking is one sort with two keys: the negative balance, then the name.
<!-- /task -->
