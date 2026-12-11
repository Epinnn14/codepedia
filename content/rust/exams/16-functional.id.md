---
title: Ujian: Pemrograman fungsional
---

<!-- quiz -->
1. Apa yang dikembalikan `(1..=4).map(|x| x * x).sum::<u32>()`?
   - [ ] 10
   - [x] 30
   - [ ] 16
   > 1 + 4 + 9 + 16.
2. Apa yang diterima `filter` untuk iterator berisi `&i32`?
   - [ ] `i32`
   - [x] `&&i32`
   - [ ] `&mut i32`
   > filter meminjam setiap item, jadi pola seperti `|&&x|` muncul.
3. Trait closure mana yang membuat closure bisa dipanggil berkali-kali sambil mengubah state yang ditangkap?
   - [ ] `Fn`
   - [x] `FnMut`
   - [ ] `FnOnce`
   > FnOnce hanya bisa dipanggil sekali.
<!-- /quiz -->

<!-- task -->
## Pipeline pesanan

Setiap baris berisi `pelanggan jumlah status`. Dengan method iterator (tanpa loop `for` eksplisit atas pesanan), cetak: total pesanan berstatus `paid`, jumlah pesanan `cancelled`, pesanan lunas tunggal terbesar sebagai `<pelanggan> <jumlah>` (yang pertama bila seri), dan pelanggan yang punya pesanan lunas, unik dan terurut, digabung dengan koma (`none` jika tidak ada). Cetak setiap jawaban di barisnya sendiri dengan label `paid total`, `cancelled`, `largest` (atau `largest none`), dan `customers`.

```rust starter
use std::io;

struct Order<'a> {
    customer: &'a str,
    amount: u64,
    status: &'a str,
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let orders: Vec<Order> = input
        .lines()
        .map(|l| {
            let p: Vec<&str> = l.split_whitespace().collect();
            Order {
                customer: p[0],
                amount: p[1].parse().unwrap(),
                status: p[2],
            }
        })
        .collect();
    // tulis kodemu di sini
    println!("{}", orders.len());
}
```

```rust solution
use std::collections::BTreeSet;
use std::io;

struct Order<'a> {
    customer: &'a str,
    amount: u64,
    status: &'a str,
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let orders: Vec<Order> = input
        .lines()
        .map(|l| {
            let p: Vec<&str> = l.split_whitespace().collect();
            Order {
                customer: p[0],
                amount: p[1].parse().unwrap(),
                status: p[2],
            }
        })
        .collect();
    let paid: Vec<&Order> = orders.iter().filter(|o| o.status == "paid").collect();
    println!("paid total {}", paid.iter().map(|o| o.amount).sum::<u64>());
    println!(
        "cancelled {}",
        orders.iter().filter(|o| o.status == "cancelled").count()
    );
    let biggest = paid.iter().rev().max_by_key(|o| o.amount);
    match biggest {
        Some(o) => println!("largest {} {}", o.customer, o.amount),
        None => println!("largest none"),
    }
    let names: BTreeSet<&str> = paid.iter().map(|o| o.customer).collect();
    let list: Vec<&str> = names.into_iter().collect();
    println!(
        "customers {}",
        if list.is_empty() {
            "none".to_string()
        } else {
            list.join(",")
        }
    );
}
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Teori.** Setiap jawaban adalah satu pipeline: `filter` lalu `sum`, `filter` lalu `count`, `map` lalu `collect` ke `BTreeSet` untuk nama yang unik dan terurut. `max_by_key` mengembalikan maksimum **terakhir** bila seri, jadi beriterasi terbalik dengan `rev()` membuatnya mengembalikan yang pertama.

**Praktik.** Kumpulkan pesanan lunas sekali sebagai referensi (`Vec<&Order>`) lalu pakai ulang, alih-alih menyaring tiga kali.
<!-- /task -->

<!-- task -->
## Penyusun fungsi

Baris pertama berisi angka `x`; baris kedua mendaftar langkah yang dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun `Vec<Box<dyn Fn(i64) -> i64>>` dari langkah-langkah itu, lalu lipat `x` melewatinya, cetak `<langkah> -> <nilai>` setelah masing-masing. Langkah yang tidak dikenal mencetak `skip <langkah>` dan tidak disertakan.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let x: i64 = lines.next().unwrap().trim().parse().unwrap();
    let steps: Vec<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    let mut fns: Vec<(&str, Box<dyn Fn(i64) -> i64>)> = Vec::new();
    // tulis kodemu di sini
    println!("{x} {}", steps.len());
}
```

```rust solution
use std::io;

fn make(step: &str) -> Option<Box<dyn Fn(i64) -> i64>> {
    let (name, arg) = step.split_once(':').unwrap_or((step, ""));
    let n: Option<i64> = arg.parse().ok();
    match (name, n) {
        ("add", Some(n)) => Some(Box::new(move |v| v + n)),
        ("mul", Some(n)) => Some(Box::new(move |v| v * n)),
        ("neg", None) => Some(Box::new(|v: i64| -v)),
        ("sq", None) => Some(Box::new(|v: i64| v * v)),
        _ => None,
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let x: i64 = lines.next().unwrap().trim().parse().unwrap();
    let steps: Vec<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    let mut fns: Vec<(&str, Box<dyn Fn(i64) -> i64>)> = Vec::new();
    for step in steps {
        match make(step) {
            Some(f) => fns.push((step, f)),
            None => println!("skip {step}"),
        }
    }
    let result = fns.iter().fold(x, |v, (name, f)| {
        let next = f(v);
        println!("{name} -> {next}");
        next
    });
    println!("result {result}");
}
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Teori.** Setiap closure punya tipenya sendiri, jadi list berisi closure berbeda menyimpannya dalam box sebagai `Box<dyn Fn(i64) -> i64>`. `move |v| v + n` menyalin `n` ke dalam closure, yang harus hidup lebih lama dari `make`. `fold` mengalirkan satu nilai melewati semua langkah: dimulai dengan `x` lalu menggantinya dengan hasil setiap langkah.

**Praktik.** Mencocokkan tuple `(name, n)` menolak `add` tanpa angka yang sah dan `neg` yang berangka di satu tempat saja.
<!-- /task -->
