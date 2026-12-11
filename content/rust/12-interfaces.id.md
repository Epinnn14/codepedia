---
title: Interface dan generic
level: intermediate
minutes: 30
summary: Trait sebagai interface, default method, fungsi generic dengan trait bound, impl Trait, trait object dengan dyn, dan derive trait yang umum.
---

## Trait

**Trait** menggambarkan perilaku yang bisa diimplementasikan tipe: `trait Shape { fn area(&self) -> f64; }`. Sebuah tipe ikut serta dengan `impl Shape for Circle { … }`. Trait boleh menyediakan **default method** yang dibangun di atas method yang diwajibkan. Sebagian besar perilaku standar Rust adalah trait: `Display`, `Clone`, `PartialEq`, `Iterator`, `From`.

```rust run
trait Shape {
    fn area(&self) -> f64;
    fn name(&self) -> String;
    fn describe(&self) -> String {
        format!("{} with area {:.2}", self.name(), self.area())
    }
}

struct Circle {
    r: f64,
}
struct Rect {
    w: f64,
    h: f64,
}

impl Shape for Circle {
    fn area(&self) -> f64 {
        std::f64::consts::PI * self.r * self.r
    }
    fn name(&self) -> String {
        "circle".into()
    }
}

impl Shape for Rect {
    fn area(&self) -> f64 {
        self.w * self.h
    }
    fn name(&self) -> String {
        "rect".into()
    }
    fn describe(&self) -> String {
        format!("{}x{} rect", self.w, self.h)
    }
}

fn main() {
    println!("{}", Circle { r: 1.0 }.describe());
    println!("{}", Rect { w: 2.0, h: 3.0 }.describe());
}
```
```output
circle with area 3.14
2x3 rect
```

## Generic dengan trait bound

Fungsi generic `fn largest<T: PartialOrd>(items: &[T]) -> &T` bekerja untuk `T` apa pun yang memenuhi **bound**-nya. Compiler membuat salinan khusus untuk setiap tipe yang dipakai (**monomorfisasi**), sehingga generic tidak memakan biaya saat berjalan. `impl Trait` di posisi argumen adalah cara lebih pendek menulis hal yang sama; klausa `where` menjaga bound yang panjang tetap mudah dibaca.

```rust run
use std::fmt::Display;

fn largest<T: PartialOrd>(items: &[T]) -> Option<&T> {
    let mut best = items.first()?;
    for item in items {
        if item > best {
            best = item;
        }
    }
    Some(best)
}

fn show_all(items: &[impl Display]) -> String {
    items.iter().map(|i| format!("[{i}]")).collect()
}

fn pair_up<A, B>(a: A, b: B) -> (A, B)
where
    A: Clone,
    B: Clone,
{
    (a, b)
}

fn main() {
    println!(
        "{:?} {:?} {:?}",
        largest(&[3, 9, 4]),
        largest(&["kiwi", "apple"]),
        largest::<f64>(&[])
    );
    println!("{}", show_all(&[1, 2, 3]));
    println!("{:?}", pair_up("age", 30));
}
```
```output
Some(9) Some("kiwi") None
[1][2][3]
("age", 30)
```

## Tipe generic

Struct dan enum juga bisa menerima parameter tipe. `Option<T>` dan `Result<T, E>` adalah enum generic dari pustaka standar. Blok `impl<T> Stack<T>` menyediakan method untuk setiap `T`.

```rust run
#[derive(Debug, Default)]
struct Stack<T> {
    items: Vec<T>,
}

impl<T> Stack<T> {
    fn push(&mut self, item: T) {
        self.items.push(item);
    }
    fn pop(&mut self) -> Option<T> {
        self.items.pop()
    }
    fn peek(&self) -> Option<&T> {
        self.items.last()
    }
    fn len(&self) -> usize {
        self.items.len()
    }
}

fn main() {
    let mut s: Stack<&str> = Stack::default();
    s.push("a");
    s.push("b");
    println!("{:?} {}", s.peek(), s.len());
    println!("{:?} {}", s.pop(), s.len());
    println!("{:?} {:?}", s.pop(), s.pop());
}
```
```output
Some("b") 2
Some("b") 1
Some("a") None
```

## Trait object

Generic butuh tipe konkret saat kompilasi. Untuk menyimpan tipe yang **berbeda-beda** dalam satu koleksi, pakai **trait object**: `Box<dyn Shape>` atau `&dyn Shape`. Pemanggilan lalu melewati tabel pointer fungsi yang dipilih saat berjalan (**dynamic dispatch**).

```rust run
trait Payment {
    fn amount(&self) -> u64;
    fn fee(&self) -> u64 {
        0
    }
    fn label(&self) -> String;
}

struct Cash(u64);
struct Card {
    amount: u64,
    last4: String,
}

impl Payment for Cash {
    fn amount(&self) -> u64 {
        self.0
    }
    fn label(&self) -> String {
        "cash".into()
    }
}

impl Payment for Card {
    fn amount(&self) -> u64 {
        self.amount
    }
    fn fee(&self) -> u64 {
        self.amount * 2 / 100
    }
    fn label(&self) -> String {
        format!("card ****{}", self.last4)
    }
}

fn main() {
    let payments: Vec<Box<dyn Payment>> = vec![
        Box::new(Cash(50_000)),
        Box::new(Card {
            amount: 120_000,
            last4: "4242".into(),
        }),
    ];
    let mut fees = 0;
    for p in &payments {
        println!("{} {} fee {}", p.label(), p.amount(), p.fee());
        fees += p.fee();
    }
    println!("fees {fees}");
}
```
```output
cash 50000 fee 0
card ****4242 120000 fee 2400
fees 2400
```

Ketika kumpulan variannya tetap dan sudah diketahui, `enum` dengan `match` (pelajaran 11) sering lebih sederhana dan lebih cepat daripada trait object; ketika pihak lain harus bisa menambah tipe baru, trait adalah alatnya.

## Derive trait

`#[derive(Debug, Clone, PartialEq, Eq, Hash, PartialOrd, Ord, Default)]` meminta compiler mengimplementasikan trait-trait ini field demi field. Derive hanya yang memang didukung tipemu; misalnya `Copy` hanya untuk tipe data biasa yang kecil.

<!-- quiz -->
1. Bagaimana sebuah tipe mengimplementasikan trait?
   - [x] `impl Trait for Type { … }`
   - [ ] `class Type implements Trait`
   - [ ] Otomatis
   > Implementasi bersifat eksplisit di Rust.
2. Apa yang diizinkan `T: PartialOrd` di `fn largest<T: PartialOrd>`?
   - [x] Membandingkan nilai T dengan `>`
   - [ ] Mencetak T
   - [ ] Meng-clone T
   > Bound-nya membuka operasi itu.
3. Kapan kamu butuh `Box<dyn Trait>`?
   - [x] Untuk menyimpan tipe berbeda di balik satu trait dalam satu koleksi
   - [ ] Untuk setiap fungsi generic
   - [ ] Tidak pernah
   > Generic butuh satu tipe konkret per pemakaian.
4. Apa itu monomorfisasi?
   - [ ] Pemeriksaan tipe saat berjalan
   - [x] Membuat salinan khusus kode generic per tipe
   - [ ] Kebocoran memori
   > Itulah sebabnya generic tidak berbiaya saat berjalan.
<!-- /quiz -->
