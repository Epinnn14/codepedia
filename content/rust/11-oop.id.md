---
title: Class, struct, dan objek
level: intermediate
minutes: 30
summary: Struct dan blok impl, method dengan &self dan &mut self, fungsi terkait seperti new, privasi dengan pub, enum yang membawa data, serta derive Debug dan Display.
---

## Struct dan impl

Rust tidak punya class. `struct` menyimpan field bernama; perilaku ditaruh di blok `impl`. Method menerima `&self` untuk membaca, `&mut self` untuk mengubah, atau `self` untuk menghabiskan nilainya. **Fungsi terkait** tanpa `self`, menurut konvensi bernama `new`, berperan sebagai konstruktor dan dipanggil dengan `Tipe::new(…)`.

<!-- diagram: class-instances -->

```rust run
#[derive(Debug)]
struct Account {
    owner: String,
    balance: u64,
}

impl Account {
    fn new(owner: &str) -> Self {
        Account {
            owner: owner.to_string(),
            balance: 0,
        }
    }

    fn deposit(&mut self, amount: u64) {
        self.balance += amount;
    }

    fn withdraw(&mut self, amount: u64) -> Result<(), String> {
        if amount > self.balance {
            return Err(format!("only {} available", self.balance));
        }
        self.balance -= amount;
        Ok(())
    }

    fn balance(&self) -> u64 {
        self.balance
    }
}

fn main() {
    let mut a = Account::new("Nina");
    a.deposit(75_000);
    println!("{:?}", a.withdraw(100_000));
    println!("{:?} {}", a.withdraw(25_000), a.balance());
    println!("{} {a:?}", a.owner);
}
```
```output
Err("only 75000 available")
Ok(()) 50000
Nina Account { owner: "Nina", balance: 50000 }
```

`#[derive(Debug)]` menghasilkan kode untuk mencetak struct dengan `{:?}`. `Self` di dalam `impl` berarti tipe yang sedang diimplementasikan.

## Privasi

Semuanya privat bagi **modul**-nya kecuali ditandai `pub`. Di dalam satu file (seperti di sini) semua field terlihat, tetapi di sebuah pustaka kamu menjadikan struct-nya `pub` dan menjaga field-nya privat, sehingga `deposit` dan `withdraw` adalah satu-satunya cara mengubah saldo.

## Enum membawa data

`enum` di Rust mendaftar alternatif, dan setiap varian boleh menyimpan datanya sendiri. Bersama `match`, ini memodelkan "salah satu dari beberapa bentuk" dengan tepat, di tempat bahasa lain memakai hierarki class.

```rust run
enum Shape {
    Circle { r: f64 },
    Rect { w: f64, h: f64 },
    Square(f64),
}

impl Shape {
    fn area(&self) -> f64 {
        match self {
            Shape::Circle { r } => std::f64::consts::PI * r * r,
            Shape::Rect { w, h } => w * h,
            Shape::Square(s) => s * s,
        }
    }

    fn name(&self) -> &'static str {
        match self {
            Shape::Circle { .. } => "circle",
            Shape::Rect { .. } => "rect",
            Shape::Square(_) => "square",
        }
    }
}

fn main() {
    let shapes = [
        Shape::Circle { r: 1.0 },
        Shape::Rect { w: 2.0, h: 3.0 },
        Shape::Square(4.0),
    ];
    for s in &shapes {
        println!("{} {:.2}", s.name(), s.area());
    }
}
```
```output
circle 3.14
rect 6.00
square 16.00
```

## Display: mencetak untuk manusia

`Debug` (`{:?}`) ditujukan untuk developer. Untuk mencetak nilai dengan rapi memakai `{}`, implementasikan trait `Display` (trait dibahas di pelajaran berikutnya). Method `fmt`-nya menulis ke formatter dengan `write!`.

```rust run
use std::fmt;

#[derive(Debug, Clone, Copy, PartialEq)]
struct Temperature {
    celsius: f64,
}

impl Temperature {
    fn from_fahrenheit(f: f64) -> Self {
        Temperature {
            celsius: (f - 32.0) * 5.0 / 9.0,
        }
    }
}

impl fmt::Display for Temperature {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{:.1}°C", self.celsius)
    }
}

fn main() {
    let a = Temperature { celsius: 30.0 };
    let b = Temperature::from_fahrenheit(98.6);
    println!("{a} and {b}");
    println!("{a:?} {}", a == Temperature { celsius: 30.0 });
    let copy = a; // Copy: `a` is still usable
    println!("{copy} {a}");
}
```
```output
30.0°C and 37.0°C
Temperature { celsius: 30.0 } true
30.0°C 30.0°C
```

`#[derive(Clone, Copy, PartialEq)]` menambahkan penyalinan dan `==` untuk struct data biasa yang kecil. Tipe tanpa `Copy` **dipindahkan** ketika diberikan, seperti yang dijelaskan pelajaran 17.

<!-- quiz -->
1. Receiver apa yang dibutuhkan method yang mengubah struct?
   - [ ] `&self`
   - [x] `&mut self`
   - [ ] Tidak ada
   > `&self` hanya untuk membaca.
2. Bagaimana konstruktor biasanya ditulis di Rust?
   - [x] `fn new(…) -> Self` di blok impl
   - [ ] `constructor()`
   - [ ] `new Type()`
   > Itu fungsi terkait biasa.
3. Apa yang bisa disimpan varian enum?
   - [ ] Tidak ada
   - [x] Datanya sendiri, seperti field atau tuple
   - [ ] Hanya bilangan bulat
   > match lalu mengeluarkan datanya.
4. Apa yang dibutuhkan untuk mencetak nilai dengan `{}`?
   - [ ] `#[derive(Debug)]`
   - [x] Implementasi `Display`
   - [ ] Tidak ada
   > Debug untuk `{:?}`.
<!-- /quiz -->
