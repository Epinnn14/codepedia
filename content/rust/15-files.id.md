---
title: File dan format data
level: intermediate
minutes: 25
summary: Membaca dan menulis file utuh, menambahkan dengan OpenOptions, membaca baris demi baris dengan BufReader, menangani io::Error, dan mem-parse teks mirip CSV menjadi struct.
---

## File utuh

`std::fs::write(path, isi)` membuat atau mengganti sebuah file; `std::fs::read_to_string(path)` membacanya kembali sebagai `String`. Keduanya mengembalikan `io::Result`, sehingga file yang tidak ada dan masalah izin adalah nilai `Err` biasa.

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

`e.kind()` mengembalikan `io::ErrorKind` seperti `NotFound` atau `PermissionDenied`, dan itulah yang sebaiknya di-match oleh kode; pesan lengkapnya (`{e}`) berbeda antar sistem operasi.

## Menambahkan dan menulis sedikit demi sedikit

`OpenOptions` memilih cara membuka: `.append(true).create(true)` menambahkan ke akhir dan membuat file bila perlu. `File` mengimplementasikan `Write`, jadi `writeln!(file, …)` bisa dipakai. Bungkus dengan `BufWriter` saat menulis banyak potongan kecil, agar dikirim ke disk dalam kelompok besar.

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

`BufReader::lines()` menghasilkan `io::Result<String>` untuk setiap baris, tanpa newline, dan membaca file per blok, sehingga bisa dipakai untuk file yang lebih besar dari memori. Panggil `flush()` pada `BufWriter` agar error penulisan terlihat; jika tidak, error saat drop diabaikan begitu saja.

## Mem-parse teks terstruktur

Tanpa crate eksternal, format sederhana di-parse dengan memecah baris dan field. Untuk CSV sungguhan (tanda kutip, koma di dalam field) atau JSON, crate `csv` dan `serde_json` adalah pilihan standar.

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

`let [a, b, c] = fields[..] else { … };` adalah **let-else**: ia men-destructure ketika slice-nya berisi tepat tiga item dan selain itu menjalankan bloknya, yang harus keluar dari fungsi. `map_err` mengubah error parse menjadi pesan yang kita inginkan sebelum `?` mengembalikannya.

<!-- quiz -->
1. Apa yang dikembalikan `fs::read_to_string`?
   - [ ] `String`
   - [x] `io::Result<String>`
   - [ ] `Option<String>`
   > File yang tidak ada adalah nilai Err.
2. Bagaimana menambahkan baris ke akhir file yang sudah ada?
   - [ ] `fs::write`
   - [x] `OpenOptions::new().append(true)`
   - [ ] `File::create`
   > write dan create mengganti isinya.
3. Mengapa match pada `e.kind()` dan bukan pada pesannya?
   - [x] Kind-nya stabil; pesannya berbeda antar sistem
   - [ ] Pesannya kosong
   - [ ] Lebih cepat
   > ErrorKind::NotFound sama di mana-mana.
4. Mengapa memanggil `flush()` pada BufWriter?
   - [ ] Untuk membaca file
   - [x] Untuk menulis buffer sekarang dan melihat error apa pun
   - [ ] Ia menghapus file
   > Error saat drop diabaikan.
<!-- /quiz -->
