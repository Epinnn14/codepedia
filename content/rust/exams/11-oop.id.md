---
title: Ujian: Class, struct, dan objek
---

<!-- quiz -->
1. Di mana method untuk sebuah struct ditaruh?
   - [ ] Di dalam definisi struct
   - [x] Di blok `impl`
   - [ ] Di sebuah class
   > Data dan perilaku ditulis terpisah.
2. Apa arti `Self` di dalam `impl Account`?
   - [ ] Instance saat ini
   - [x] Tipe `Account`
   - [ ] Class induk
   > `self` (huruf kecil) adalah instance-nya.
3. Mengapa memakai enum berisi data alih-alih beberapa struct?
   - [x] Satu tipe mencakup setiap kasus dan match memeriksa semuanya tertangani
   - [ ] Enum lebih cepat diketik
   - [ ] Struct tidak bisa menyimpan data
   > Menambah varian membuat compiler menunjuk setiap match yang perlu diperbarui.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Implementasikan `struct Account { owner: String, balance: u64 }` dengan `new`, `deposit(&mut self, n)`, dan `withdraw(&mut self, n) -> Result<(), String>`. Baris pertama masukan adalah pemiliknya; setiap baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.

```rust starter
use std::io;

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
    // tulis kodemu di sini
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let acc = Account::new(lines.next().unwrap().trim());
    println!("{}: {}", acc.owner, acc.balance);
}
```

```rust solution
use std::io;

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

    fn deposit(&mut self, n: u64) {
        self.balance += n;
    }

    fn withdraw(&mut self, n: u64) -> Result<(), String> {
        if n > self.balance {
            return Err(format!("insufficient funds ({})", self.balance));
        }
        self.balance -= n;
        Ok(())
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let mut acc = Account::new(lines.next().unwrap().trim());
    for line in lines {
        let (cmd, n) = line.split_once(' ').unwrap();
        let n: u64 = n.trim().parse().unwrap();
        let result = match cmd {
            "deposit" => {
                acc.deposit(n);
                Ok(())
            }
            _ => acc.withdraw(n),
        };
        match result {
            Ok(()) => println!("ok {}", acc.balance),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("{}: {}", acc.owner, acc.balance);
}
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Teori.** Method yang mengubah rekening menerima `&mut self`, jadi variabel pemanggilnya harus `let mut`. Mengembalikan `Result` dari `withdraw` menjadikan kegagalan bagian dari tipe: pemanggil tidak bisa mengabaikannya diam-diam, dan saldo tidak berubah saat error. Memakai `u64` berarti saldo negatif bahkan tidak bisa direpresentasikan.

**Praktik.** Kedua cabang `match` pertama menghasilkan `Result`, jadi satu `match` kedua mencetak setiap hasil.
<!-- /task -->

<!-- task -->
## Bangun datar dengan enum

Definisikan `enum Shape { Circle(f64), Rect(f64, f64), Triangle(f64, f64, f64) }` dengan method `area` dan `perimeter`. Setiap baris berisi `circle r`, `rect w h`, atau `triangle a b c`; cetak `<jenis> area=<a> perimeter=<p>` dengan dua desimal. Luas segitiga memakai rumus Heron.

```rust starter
use std::io;

enum Shape {
    Circle(f64),
    Rect(f64, f64),
    Triangle(f64, f64, f64),
}

// tulis kodemu di sini

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let n: Vec<f64> = parts[1..].iter().map(|p| p.parse().unwrap()).collect();
        println!("{} {:?}", parts[0], n);
    }
}
```

```rust solution
use std::f64::consts::PI;
use std::io;

enum Shape {
    Circle(f64),
    Rect(f64, f64),
    Triangle(f64, f64, f64),
}

impl Shape {
    fn area(&self) -> f64 {
        match *self {
            Shape::Circle(r) => PI * r * r,
            Shape::Rect(w, h) => w * h,
            Shape::Triangle(a, b, c) => {
                let s = (a + b + c) / 2.0;
                (s * (s - a) * (s - b) * (s - c)).sqrt()
            }
        }
    }

    fn perimeter(&self) -> f64 {
        match *self {
            Shape::Circle(r) => 2.0 * PI * r,
            Shape::Rect(w, h) => 2.0 * (w + h),
            Shape::Triangle(a, b, c) => a + b + c,
        }
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let n: Vec<f64> = parts[1..].iter().map(|p| p.parse().unwrap()).collect();
        let shape = match parts[0] {
            "circle" => Shape::Circle(n[0]),
            "rect" => Shape::Rect(n[0], n[1]),
            _ => Shape::Triangle(n[0], n[1], n[2]),
        };
        println!(
            "{} area={:.2} perimeter={:.2}",
            parts[0],
            shape.area(),
            shape.perimeter()
        );
    }
}
```

```tests
in:
circle 1
out:
circle area=3.14 perimeter=6.28
---
in:
rect 2 3.5
triangle 3 4 5
out:
rect area=7.00 perimeter=11.00
triangle area=6.00 perimeter=12.00
---
in:
circle 2.5
triangle 2 2 2
out:
circle area=19.63 perimeter=15.71
triangle area=1.73 perimeter=6.00
```

<!-- explain -->
**Teori.** Setiap varian enum membawa tepat data yang dibutuhkannya. `match *self` menyalin field `f64` keluar (karena `Copy`), dan karena `match` bersifat menyeluruh, menambahkan bentuk keempat akan membuat compiler menandai kedua method sampai keduanya menanganinya. Rumus Heron: dengan `s` setengah keliling, luas = √(s(s−a)(s−b)(s−c)).

**Praktik.** Parse baris menjadi enum sekali, lalu panggil method-nya.
<!-- /task -->
