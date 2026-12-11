---
title: Files and data formats
level: intermediate
minutes: 25
summary: Reading and writing whole files, appending with OpenOptions, reading line by line with BufReader, handling io::Error, and parsing CSV-like text into structs.
---

## Whole files

`std::fs::write(path, contents)` creates or replaces a file; `std::fs::read_to_string(path)` reads it back as a `String`. Both return `io::Result`, so missing files and permission problems are ordinary `Err` values.

```rust run
use std::fs;
use std::io;

fn main() -> io::Result<()> {
    fs::write("notes.txt", "buy rice\ncall Budi\n")?;
    let text = fs::read_to_string("notes.txt")?;
    print!("{text}");
    println!("{} lines, {} bytes", text.lines().count(), text.len());

    match fs::read_to_string("missing.txt") {
        Ok(_) => println!("found"),
        Err(e) => println!("{:?}", e.kind()),
    }
    fs::remove_file("notes.txt")?;
    println!("exists: {}", fs::metadata("notes.txt").is_ok());
    Ok(())
}
```
```output
buy rice
call Budi
2 lines, 19 bytes
NotFound
exists: false
```

`e.kind()` returns an `io::ErrorKind` such as `NotFound` or `PermissionDenied`, which is what code should match on; the full message (`{e}`) differs between operating systems.

## Appending and writing in pieces

`OpenOptions` chooses how to open: `.append(true).create(true)` adds to the end and creates the file if needed. A `File` implements `Write`, so `writeln!(file, …)` works. Wrap it in a `BufWriter` when writing many small pieces, so they are sent to the disk in large batches.

```rust run
use std::fs::{self, File, OpenOptions};
use std::io::{self, BufRead, BufReader, BufWriter, Write};

fn log(line: &str) -> io::Result<()> {
    let mut file = OpenOptions::new()
        .append(true)
        .create(true)
        .open("app.log")?;
    writeln!(file, "{line}")
}

fn main() -> io::Result<()> {
    let _ = fs::remove_file("app.log");
    log("start")?;
    log("load 3 items")?;
    log("stop")?;

    let reader = BufReader::new(File::open("app.log")?);
    for (n, line) in reader.lines().enumerate() {
        println!("{}: {}", n + 1, line?);
    }

    let mut out = BufWriter::new(File::create("squares.txt")?);
    for i in 1..=5 {
        write!(out, "{} ", i * i)?;
    }
    out.flush()?;
    println!("{}", fs::read_to_string("squares.txt")?.trim_end());
    Ok(())
}
```
```output
1: start
2: load 3 items
3: stop
1 4 9 16 25
```

`BufReader::lines()` yields `io::Result<String>` for each line, without the newline, and reads the file a block at a time, so it works for files larger than memory. Call `flush()` on a `BufWriter` to surface any write error; otherwise errors at drop time are silently ignored.

## Parsing structured text

Without external crates, simple formats are parsed by splitting lines and fields. For real CSV (quotes, commas inside fields) or JSON, the `csv` and `serde_json` crates are the standard choice.

```rust run
#[derive(Debug)]
struct Sale {
    item: String,
    qty: u32,
    price: u64,
}

fn parse(text: &str) -> Result<Vec<Sale>, String> {
    let mut sales = Vec::new();
    for (n, line) in text.lines().enumerate().skip(1) {
        let fields: Vec<&str> = line.split(',').map(str::trim).collect();
        let [item, qty, price] = fields[..] else {
            return Err(format!("line {}: expected 3 fields", n + 1));
        };
        let qty = qty
            .parse()
            .map_err(|_| format!("line {}: bad qty {qty:?}", n + 1))?;
        let price = price
            .parse()
            .map_err(|_| format!("line {}: bad price", n + 1))?;
        sales.push(Sale {
            item: item.to_string(),
            qty,
            price,
        });
    }
    Ok(sales)
}

fn main() {
    let csv = "item,qty,price\ntea,2,5000\ncake,1,18000\nrice, 3 ,12000";
    match parse(csv) {
        Ok(sales) => {
            for s in &sales {
                println!("{:<5}{:>3} x {:>6}", s.item, s.qty, s.price);
            }
            let total: u64 = sales.iter().map(|s| s.qty as u64 * s.price).sum();
            println!("total {total}");
        }
        Err(e) => println!("{e}"),
    }
    println!("{:?}", parse("h\ntea,x,1").map(|v| v.len()));
    println!("{:?}", parse("h\ntea,1").map(|v| v.len()));
}
```
```output
tea    2 x   5000
cake   1 x  18000
rice   3 x  12000
total 64000
Err("line 2: bad qty \"x\"")
Err("line 2: expected 3 fields")
```

`let [a, b, c] = fields[..] else { … };` is a **let-else**: it destructures when the slice has exactly three items and otherwise runs the block, which must leave the function. `map_err` turns a parse error into the message we want before `?` returns it.

<!-- quiz -->
1. What does `fs::read_to_string` return?
   - [ ] `String`
   - [x] `io::Result<String>`
   - [ ] `Option<String>`
   > Missing files are Err values.
2. How do you add lines to the end of an existing file?
   - [ ] `fs::write`
   - [x] `OpenOptions::new().append(true)`
   - [ ] `File::create`
   > write and create replace the contents.
3. Why match on `e.kind()` rather than the message?
   - [x] The kind is stable; the message differs between systems
   - [ ] Messages are empty
   - [ ] It is faster
   > ErrorKind::NotFound is the same everywhere.
4. Why call `flush()` on a BufWriter?
   - [ ] To read the file
   - [x] To write the buffer now and see any error
   - [ ] It deletes the file
   > Errors during drop are ignored.
<!-- /quiz -->
