---
title: Error dan exception
level: intermediate
minutes: 30
summary: Result dan Option sebagai pengganti exception, operator ?, enum error buatan sendiri dengan Display, mengonversi error dengan From, Box<dyn Error>, dan panic untuk bug.
---

## Result sebagai pengganti exception

Rust tidak punya exception. Fungsi yang bisa gagal mengembalikan `Result<T, E>`: `Ok(nilai)` atau `Err(error)`. Nilai yang mungkin tidak ada adalah `Option<T>`: `Some(nilai)` atau `None`. Compiler tidak mengizinkanmu memakai `T` di dalamnya tanpa menangani kasus lainnya, sehingga lupa memeriksa error menjadi error kompilasi, bukan crash di produksi.

<!-- diagram: exception-flow -->

```rust run
fn parse_age(text: &str) -> Result<u32, String> {
    let n: u32 = match text.trim().parse() {
        Ok(n) => n,
        Err(e) => return Err(format!("age {text:?}: {e}")),
    };
    if n > 150 {
        return Err(format!("age {n} out of range"));
    }
    Ok(n)
}

fn main() {
    for input in ["42", "abc", "200", "-3"] {
        match parse_age(input) {
            Ok(age) => println!("ok {age}"),
            Err(msg) => println!("error: {msg}"),
        }
    }
    println!("{}", parse_age("x").unwrap_or(0));
    println!("{}", parse_age("7").is_ok());
}
```
```output
ok 42
error: age "abc": invalid digit found in string
error: age 200 out of range
error: age "-3": invalid digit found in string
0
true
```

## Operator ?

Menulis `match` di sekitar setiap pemanggilan menjadi panjang. `expr?` berarti: jika `expr` adalah `Ok(v)` (atau `Some(v)`), lanjutkan dengan `v`; jika tidak, kembalikan error-nya dari fungsi saat ini juga. Fungsinya sendiri harus mengembalikan `Result` (atau `Option`) agar `?` bekerja.

```rust run
use std::num::ParseIntError;

fn sum_line(line: &str) -> Result<i64, ParseIntError> {
    let mut total = 0;
    for part in line.split(',') {
        total += part.trim().parse::<i64>()?;
    }
    Ok(total)
}

fn first_even(values: &[i64]) -> Option<i64> {
    let v = values.iter().find(|v| *v % 2 == 0)?;
    Some(v * 10)
}

fn main() {
    println!("{:?}", sum_line("1, 2, 3"));
    println!("{:?}", sum_line("1, two, 3"));
    println!("{:?} {:?}", first_even(&[3, 4, 5]), first_even(&[1, 3]));
}
```
```output
Ok(6)
Err(ParseIntError { kind: InvalidDigit })
Some(40) None
```

## Tipe error buatan sendiri

Error berupa `String` cukup untuk program kecil, tetapi pemanggil tidak bisa membedakan jenis kegagalan. Sebuah `enum` mendaftar setiap jenis, bisa membawa detail, dan mengimplementasikan `Display` (untuk pesannya) serta `std::error::Error`. Mengimplementasikan `From<ErrorLain>` membuat `?` otomatis mengonversi error pustaka menjadi error milikmu.

```rust run
use std::fmt;
use std::num::ParseIntError;

#[derive(Debug)]
enum OrderError {
    BadQuantity(ParseIntError),
    OutOfStock { item: String, left: u32 },
}

impl fmt::Display for OrderError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            OrderError::BadQuantity(e) => write!(f, "bad quantity: {e}"),
            OrderError::OutOfStock { item, left } => write!(f, "only {left} {item} left"),
        }
    }
}

impl std::error::Error for OrderError {}

impl From<ParseIntError> for OrderError {
    fn from(e: ParseIntError) -> Self {
        OrderError::BadQuantity(e)
    }
}

fn order(item: &str, qty_text: &str, stock: u32) -> Result<u32, OrderError> {
    let qty: u32 = qty_text.parse()?;
    if qty > stock {
        return Err(OrderError::OutOfStock {
            item: item.to_string(),
            left: stock,
        });
    }
    Ok(stock - qty)
}

fn main() {
    for (item, qty) in [("rice", "3"), ("rice", "x"), ("salt", "9")] {
        match order(item, qty, 5) {
            Ok(left) => println!("{item}: {left} left"),
            Err(OrderError::OutOfStock { left, .. }) if left == 0 => println!("sold out"),
            Err(e) => println!("{item}: {e}"),
        }
    }
}
```
```output
rice: 2 left
rice: bad quantity: invalid digit found in string
salt: only 5 salt left
```

`match` bisa memilih satu jenis error (di sini dengan guard) dan mencetak sisanya lewat `Display`.

## Box<dyn Error> untuk aplikasi

Ketika kamu hanya perlu melaporkan error, bukan memeriksanya, kembalikan `Result<T, Box<dyn std::error::Error>>`. Tipe error apa pun terkonversi ke sana dengan `?`, dan `"teks".into()` membuatnya dari string. `main` juga boleh mengembalikan `Result` seperti itu; `Err` dicetak ke stderr dan program keluar dengan kode 1.

```rust run
use std::error::Error;

fn average(text: &str) -> Result<f64, Box<dyn Error>> {
    let mut nums = Vec::new();
    for part in text.split_whitespace() {
        nums.push(part.parse::<f64>()?);
    }
    if nums.is_empty() {
        return Err("no numbers".into());
    }
    Ok(nums.iter().sum::<f64>() / nums.len() as f64)
}

fn main() {
    for text in ["4 8 9", "", "1 x"] {
        match average(text) {
            Ok(avg) => println!("{avg:.2}"),
            Err(e) => println!("error: {e}"),
        }
    }
}
```
```output
7.00
error: no numbers
error: invalid float literal
```

## Panic untuk bug

`panic!` menghentikan program dengan sebuah pesan: pakai untuk situasi yang berarti kodenya sendiri salah. `unwrap()` dan `expect("alasan")` panic pada `Err`/`None`; keduanya wajar di skrip singkat dan tes, atau ketika kegagalan memang tidak mungkin terjadi, dan `expect` mendokumentasikan alasannya. Indeks di luar jangkauan, overflow bilangan bulat di build debug, dan pembagian dengan nol juga panic.

```rust run
fn main() {
    let port: u16 = "8080".parse().expect("port is a constant");
    println!("port {port}");
    let scores = vec![90, 75];
    println!("before");
    let third = scores[2];
    println!("never printed {third}");
}
```
```output
port 8080
before

thread 'main' (1) panicked at ./main.rs:6:23:
index out of bounds: the len is 2 but the index is 2
```

Pesan panic masuk ke stderr dan menyebut file serta barisnya. Utamakan `get(2)` atau `Result` ketika masukannya berasal dari luar programmu.

<!-- quiz -->
1. Apa yang dilakukan `value?` ketika value berisi `Err(e)`?
   - [ ] Panic
   - [x] Mengembalikan error dari fungsi saat ini
   - [ ] Mengabaikannya
   > Ia mengonversi error-nya dengan From bila perlu.
2. Mengapa mengimplementasikan `From<ParseIntError>` untuk enum error-mu?
   - [x] Agar `?` mengonversi error parse secara otomatis
   - [ ] Untuk mencetaknya
   - [ ] Wajib untuk setiap enum
   > Display menangani pencetakan.
3. Kapan `panic!` alat yang tepat?
   - [ ] Untuk masukan pengguna yang salah
   - [x] Untuk bug, keadaan yang seharusnya tidak pernah dicapai kode
   - [ ] Untuk setiap error
   > Kegagalan yang bisa diduga mengembalikan Result.
4. Apa yang bisa dikembalikan fungsi dengan `Box<dyn Error>`?
   - [x] Tipe error apa pun
   - [ ] Hanya string
   - [ ] Hanya error IO
   > Cocok untuk aplikasi yang hanya melaporkan error.
<!-- /quiz -->
