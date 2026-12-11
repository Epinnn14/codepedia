---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Signature fungsi mana yang mengizinkan `?` pada `ParseIntError` di dalamnya?
   - [ ] `fn f() -> i32`
   - [x] `fn f() -> Result<i32, ParseIntError>`
   - [ ] `fn f()`
   > Fungsinya harus mengembalikan Result yang cocok.
2. Apa hasil `unwrap_or(0)` pada `Err(e)`?
   - [ ] Panic
   - [x] `0`
   - [ ] `e`
   > Ia memberi nilai cadangan.
3. Apa yang diubah `map_err`?
   - [ ] Nilai Ok
   - [x] Nilai Err
   - [ ] Keduanya
   > Pakai untuk mengubah error pustaka menjadi pesan atau tipe milikmu.
<!-- /quiz -->

<!-- task -->
## Validator konfigurasi

Setiap baris berisi `kunci=nilai`. Parse dengan `fn parse_line(line: &str) -> Result<(String, u16), ConfigError>` dengan `ConfigError` sebuah enum berisi `MissingEquals`, `EmptyKey`, dan `BadNumber(String)`, yang mengimplementasikan `Display` sebagai `missing '='`, `empty key`, dan `bad number '<nilai>'`. Nilainya harus muat di `u16`. Cetak `<kunci> = <nilai>` atau `line <n>: <error>`, dengan nomor baris dimulai dari 1.

```rust starter
use std::fmt;
use std::io;

enum ConfigError {
    MissingEquals,
    EmptyKey,
    BadNumber(String),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        // tulis kodemu di sini
        write!(f, "error")
    }
}

fn parse_line(line: &str) -> Result<(String, u16), ConfigError> {
    Err(ConfigError::MissingEquals)
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for (i, line) in input.lines().enumerate() {
        if let Err(e) = parse_line(line) {
            println!("line {}: {e}", i + 1);
        }
    }
}
```

```rust solution
use std::fmt;
use std::io;

enum ConfigError {
    MissingEquals,
    EmptyKey,
    BadNumber(String),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            ConfigError::MissingEquals => write!(f, "missing '='"),
            ConfigError::EmptyKey => write!(f, "empty key"),
            ConfigError::BadNumber(v) => write!(f, "bad number '{v}'"),
        }
    }
}

fn parse_line(line: &str) -> Result<(String, u16), ConfigError> {
    let (key, value) = line.split_once('=').ok_or(ConfigError::MissingEquals)?;
    let key = key.trim();
    if key.is_empty() {
        return Err(ConfigError::EmptyKey);
    }
    let value = value.trim();
    let n = value
        .parse::<u16>()
        .map_err(|_| ConfigError::BadNumber(value.to_string()))?;
    Ok((key.to_string(), n))
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for (i, line) in input.lines().enumerate() {
        match parse_line(line) {
            Ok((key, value)) => println!("{key} = {value}"),
            Err(e) => println!("line {}: {e}", i + 1),
        }
    }
}
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number '70000'
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number 'x'
line 3: bad number '-1'
```

<!-- explain -->
**Teori.** Enum error menamai setiap cara fungsi bisa gagal, dan `Display` mengubah masing-masing menjadi pesan. `ok_or` mengonversi `Option` dari `split_once` menjadi `Result`, dan `map_err` mengganti `ParseIntError` milik pustaka dengan varian kita, sehingga `?` bekerja pada keduanya. 70000 tidak muat di `u16` (maks 65535), jadi parse-nya gagal.

**Praktik.** Jaga `parse_line` bebas dari pencetakan; `main` yang memutuskan cara melapor.
<!-- /task -->

<!-- task -->
## Rantai pembagian aman

Setiap baris berisi angka awal diikuti pembagi, semuanya bilangan bulat. Bagi angka awal dengan setiap pembagi secara bergiliran memakai pembagian bilangan bulat. Pakai `checked_div` dan `?` di dalam `fn chain(nums: &[i64]) -> Option<i64>`; cetak hasilnya atau `undefined` jika ada pembagi nol. Baris berisi kata yang bukan angka mencetak `invalid`.

```rust starter
use std::io;

fn chain(nums: &[i64]) -> Option<i64> {
    // tulis kodemu di sini
    nums.first().copied()
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let nums: Vec<i64> = line
            .split_whitespace()
            .map(|w| w.parse().unwrap())
            .collect();
        println!("{:?}", chain(&nums));
    }
}
```

```rust solution
use std::io;

fn chain(nums: &[i64]) -> Option<i64> {
    let (first, rest) = nums.split_first()?;
    let mut acc = *first;
    for d in rest {
        acc = acc.checked_div(*d)?;
    }
    Some(acc)
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parsed: Result<Vec<i64>, _> =
            line.split_whitespace().map(|w| w.parse::<i64>()).collect();
        match parsed {
            Err(_) => println!("invalid"),
            Ok(nums) => match chain(&nums) {
                Some(v) => println!("{v}"),
                None => println!("undefined"),
            },
        }
    }
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Teori.** `checked_div` mengembalikan `None` alih-alih panic ketika pembaginya nol; `?` pada `Option` menghentikan rantainya di situ juga. Meng-collect `Result` ke `Result<Vec<_>, _>` menolak seluruh baris pada kata pertama yang salah. Pembagian bilangan bulat memotong ke arah nol, jadi -9 / 2 adalah -4.

**Praktik.** `split_first` memisahkan angka awal dari pembaginya dan mengembalikan `None` untuk slice kosong.
<!-- /task -->
