---
title: Map, dictionary, dan set
level: intermediate
minutes: 25
summary: HashMap dan BTreeMap, get dan entry API, menghitung dan mengelompokkan, operasi HashSet dan BTreeSet, serta kunci apa yang diizinkan.
---

## HashMap dan BTreeMap

`HashMap<K, V>` menyimpan nilai berdasarkan kunci dengan pencarian cepat dan **tanpa urutan**; `BTreeMap<K, V>` menjaga kunci tetap **terurut**. Keduanya berasal dari `std::collections`. `insert` menambah atau mengganti, `get` mengembalikan `Option<&V>`, `remove` menghapus, `contains_key` menguji.

<!-- diagram: hash-buckets -->

```rust run
use std::collections::{BTreeMap, HashMap};

fn main() {
    let mut stock: BTreeMap<&str, u32> = BTreeMap::new();
    stock.insert("rice", 25);
    stock.insert("salt", 4);
    stock.insert("coffee", 7);
    if let Some(salt) = stock.get_mut("salt") {
        *salt -= 1;
    }
    println!("{stock:?} {}", stock.len());
    println!(
        "{:?} {} {}",
        stock.get("tea"),
        stock.get("tea").copied().unwrap_or(0),
        stock.contains_key("rice")
    );
    stock.remove("rice");
    for (item, qty) in &stock {
        println!("{item} {qty}");
    }

    let prices: HashMap<&str, u32> = HashMap::from([("tea", 5000), ("cake", 18000)]);
    println!("{}", prices["tea"]);
}
```
```output
{"coffee": 7, "rice": 25, "salt": 3} 3
None 0 true
coffee 7
salt 3
5000
```

`prices["tea"]` panic jika kuncinya tidak ada; `get` adalah versi yang aman. Mencetak `HashMap` menampilkan entrinya dalam urutan sembarang, jadi contoh dan tes memakai `BTreeMap` atau mengurutkan kuncinya.

## Entry API

`map.entry(kunci)` memberi pegangan ke slot untuk kunci itu, ada atau tidak. `.or_insert(0)` mengembalikan referensi yang bisa diubah ke nilai yang sudah ada atau ke nilai bawaan yang baru dimasukkan, sehingga menghitung dan mengelompokkan masing-masing cukup satu baris.

```rust run
use std::collections::BTreeMap;

fn main() {
    let text = "the cat and the hat and the bat";
    let mut counts: BTreeMap<&str, usize> = BTreeMap::new();
    for word in text.split_whitespace() {
        *counts.entry(word).or_insert(0) += 1;
    }
    println!("{counts:?}");

    let mut by_letter: BTreeMap<char, Vec<&str>> = BTreeMap::new();
    for word in text.split_whitespace() {
        by_letter
            .entry(word.chars().next().unwrap())
            .or_default()
            .push(word);
    }
    println!("{by_letter:?}");

    let mut top: Vec<(&str, usize)> = counts.into_iter().collect();
    top.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0)));
    println!("{:?}", &top[..2]);
}
```
```output
{"and": 2, "bat": 1, "cat": 1, "hat": 1, "the": 3}
{'a': ["and", "and"], 'b': ["bat"], 'c': ["cat"], 'h': ["hat"], 't': ["the", "the", "the"]}
[("the", 3), ("and", 2)]
```

`or_default()` memasukkan nilai bawaan tipenya (`0`, `Vec` kosong, …). `into_iter()` menghabiskan map-nya dan menghasilkan pasangan `(kunci, nilai)` milik sendiri.

## Set

`HashSet<T>` dan `BTreeSet<T>` menyimpan nilai unik. `insert` mengembalikan `false` ketika nilainya sudah ada. Aljabar himpunan mengembalikan iterator: `intersection`, `union`, `difference`, `symmetric_difference`; `is_subset` menjawab soal keterkandungan.

```rust run
use std::collections::BTreeSet;

fn main() {
    let morning: BTreeSet<&str> = ["Ana", "Budi", "Cici"].into_iter().collect();
    let evening: BTreeSet<&str> = ["Cici", "Dedi"].into_iter().collect();
    let mut seen = BTreeSet::new();
    println!("{} {}", seen.insert("Ana"), seen.insert("Ana"));

    let both: Vec<_> = morning.intersection(&evening).collect();
    let all: Vec<_> = morning.union(&evening).collect();
    let only_morning: Vec<_> = morning.difference(&evening).collect();
    println!("{both:?} {all:?} {only_morning:?}");

    let mut unique = vec![3, 1, 3, 2, 1];
    unique.sort();
    unique.dedup();
    println!("{unique:?}");
}
```
```output
true false
["Cici"] ["Ana", "Budi", "Cici", "Dedi"] ["Ana", "Budi"]
[1, 2, 3]
```

## Apa yang bisa menjadi kunci

Kunci `HashMap` harus mengimplementasikan `Eq` dan `Hash`; kunci `BTreeMap` harus mengimplementasikan `Ord`. Bilangan bulat, string, char, bool, dan tuple berisi mereka memenuhi syarat, begitu pula struct buatanmu setelah kamu menambahkan `#[derive(PartialEq, Eq, Hash)]` (atau `PartialOrd, Ord`). Float tidak mengimplementasikan `Eq`, jadi tidak bisa langsung menjadi kunci.

```rust run
use std::collections::HashMap;

#[derive(Debug, PartialEq, Eq, Hash, Clone, Copy)]
struct Cell {
    row: u8,
    col: u8,
}

fn main() {
    let mut board = HashMap::new();
    board.insert(Cell { row: 0, col: 0 }, 'X');
    board.insert(Cell { row: 1, col: 1 }, 'O');
    println!(
        "{:?} {:?} {}",
        board.get(&Cell { row: 1, col: 1 }),
        board.get(&Cell { row: 2, col: 2 }),
        board.len()
    );
}
```
```output
Some('O') None 2
```

<!-- quiz -->
1. Map mana yang menjaga kuncinya terurut?
   - [ ] `HashMap`
   - [x] `BTreeMap`
   - [ ] Keduanya
   > HashMap tidak punya urutan yang ditentukan.
2. Apa yang dilakukan `*map.entry(w).or_insert(0) += 1`?
   - [x] Menghitung w, dimulai dari 0 untuk kunci baru
   - [ ] Mengganti map-nya
   - [ ] Panic pada kunci baru
   > or_insert mengembalikan referensi yang bisa diubah ke nilainya.
3. Apa yang dikembalikan `set.insert(x)` ketika x sudah ada?
   - [ ] `true`
   - [x] `false`
   - [ ] Panic
   > Berguna untuk mendeteksi duplikat.
4. Mengapa `f64` tidak bisa menjadi kunci HashMap?
   - [ ] Terlalu besar
   - [x] Ia tidak mengimplementasikan Eq dan Hash (karena NaN)
   - [ ] Hanya string yang bisa menjadi kunci
   > Bulatkan atau bungkus nilainya dulu.
<!-- /quiz -->
