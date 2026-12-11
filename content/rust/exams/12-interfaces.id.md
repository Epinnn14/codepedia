---
title: Ujian: Interface dan generic
---

<!-- quiz -->
1. Apa itu trait?
   - [x] Sekumpulan method yang bisa diimplementasikan tipe
   - [ ] Sejenis struct
   - [ ] Sebuah modul
   > Mirip interface, ditambah default method.
2. Apa yang disyaratkan `fn total(items: &[impl Priced])`?
   - [x] Semua item bertipe sama yang mengimplementasikan Priced
   - [ ] Item boleh bertipe berbeda
   - [ ] Tidak ada
   > Tipe campuran butuh `&[Box<dyn Priced>]`.
3. Apa yang terjadi jika tipe mengimplementasikan trait tetapi tidak salah satu default method-nya?
   - [ ] Error kompilasi
   - [x] Badan bawaannya dipakai
   - [ ] Method-nya panic
   > Override hanya yang berbeda.
<!-- /quiz -->

<!-- task -->
## Barang berharga

Definisikan `trait Priced { fn price(&self) -> u64; fn label(&self) -> String; fn line(&self) -> String { … } }` dengan default `line` mengembalikan `<label>: <harga>`. Implementasikan untuk `Food { name, price }` (label adalah namanya) dan `Ticket { event, seats, each }` (label `<acara> x<kursi>`, harga kursi × each). Baris masukan berupa `food NAMA HARGA` atau `ticket ACARA KURSI EACH`. Cetak baris setiap item, lalu `total <jumlah>`.

```rust starter
use std::io;

trait Priced {
    fn price(&self) -> u64;
    fn label(&self) -> String;
    fn line(&self) -> String {
        // tulis kodemu di sini
        self.label()
    }
}

struct Food {
    name: String,
    price: u64,
}

struct Ticket {
    event: String,
    seats: u64,
    each: u64,
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let items: Vec<Box<dyn Priced>> = Vec::new();
    println!("{} {}", input.lines().count(), items.len());
}
```

```rust solution
use std::io;

trait Priced {
    fn price(&self) -> u64;
    fn label(&self) -> String;
    fn line(&self) -> String {
        format!("{}: {}", self.label(), self.price())
    }
}

struct Food {
    name: String,
    price: u64,
}

struct Ticket {
    event: String,
    seats: u64,
    each: u64,
}

impl Priced for Food {
    fn price(&self) -> u64 {
        self.price
    }
    fn label(&self) -> String {
        self.name.clone()
    }
}

impl Priced for Ticket {
    fn price(&self) -> u64 {
        self.seats * self.each
    }
    fn label(&self) -> String {
        format!("{} x{}", self.event, self.seats)
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut items: Vec<Box<dyn Priced>> = Vec::new();
    for line in input.lines() {
        let p: Vec<&str> = line.split_whitespace().collect();
        if p[0] == "food" {
            items.push(Box::new(Food {
                name: p[1].to_string(),
                price: p[2].parse().unwrap(),
            }));
        } else {
            items.push(Box::new(Ticket {
                event: p[1].to_string(),
                seats: p[2].parse().unwrap(),
                each: p[3].parse().unwrap(),
            }));
        }
    }
    for item in &items {
        println!("{}", item.line());
    }
    println!("total {}", items.iter().map(|i| i.price()).sum::<u64>());
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Teori.** Default `line` ditulis sekali di trait dan bekerja untuk setiap pengimplementasi karena hanya memanggil method yang diwajibkan. `Vec<Box<dyn Priced>>` menyimpan tipe yang berbeda berdampingan; setiap pemanggilan diarahkan saat berjalan ke implementasi yang tepat.

**Praktik.** `sum::<u64>()` butuh tipenya karena `sum` bisa menghasilkan beberapa tipe angka.
<!-- /task -->

<!-- task -->
## Terbesar generik

Tulis `fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T>`. Baris pertama masukan berisi bilangan bulat, baris kedua desimal, baris ketiga kata (masing-masing boleh kosong). Untuk masing-masing cetak `largest: <nilai>` atau `largest: none`.

```rust starter
use std::io;

fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T> {
    // tulis kodemu di sini
    items.first().copied()
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let lines: Vec<&str> = input.lines().collect();
    let ints: Vec<i64> = lines[0]
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    println!("{:?}", largest(&ints));
}
```

```rust solution
use std::fmt::Display;
use std::io;

fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T> {
    let mut best = *items.first()?;
    for &item in items {
        if item > best {
            best = item;
        }
    }
    Some(best)
}

fn report<T: Display>(value: Option<T>) {
    match value {
        Some(v) => println!("largest: {v}"),
        None => println!("largest: none"),
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let lines: Vec<&str> = input.lines().collect();
    let line = |i: usize| lines.get(i).copied().unwrap_or("");
    let ints: Vec<i64> = line(0)
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    let floats: Vec<f64> = line(1)
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    let words: Vec<&str> = line(2).split_whitespace().collect();
    report(largest(&ints));
    report(largest(&floats));
    report(largest(&words));
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Teori.** Bound `T: PartialOrd + Copy` meminta tepat apa yang dipakai badannya: `>` untuk membandingkan dan menyalin nilai keluar dari slice. `&str` memenuhi keduanya, sehingga fungsi yang sama menemukan kata terakhir menurut abjad (huruf kecil berada setelah huruf kapital). Fungsi generik kedua dengan `T: Display` mencetak hasil mana pun.

**Praktik.** `*items.first()?` mengembalikan `None` lebih awal untuk slice kosong.
<!-- /task -->
