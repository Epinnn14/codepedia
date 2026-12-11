---
title: Ujian: Modul dan paket
---

<!-- quiz -->
1. Bisakah kode di luar `mod shop` membaca field yang dideklarasikan tanpa `pub`?
   - [ ] Ya
   - [x] Tidak
   - [ ] Hanya di tes
   > Field privat secara bawaan meskipun struct-nya pub.
2. Apa yang dilakukan `use std::collections::BTreeMap;`?
   - [ ] Menyalin kodenya
   - [x] Membuatmu bisa menulis `BTreeMap` alih-alih path lengkapnya
   - [ ] Mengunduh crate
   > Itu hanya jalan pintas nama.
3. File mana yang mendeklarasikan dependensi sebuah package?
   - [ ] main.rs
   - [x] Cargo.toml
   - [ ] lib.rs
   > `cargo add` mengeditnya untukmu.
<!-- /quiz -->

<!-- task -->
## Modul suhu

Buat `mod convert` dengan fungsi publik `c_to_f`, `f_to_c`, dan `c_to_k` (semuanya `f64 -> f64`), serta fungsi bantu privat `round1` yang dipakai ketiganya untuk membulatkan ke satu desimal. Setiap baris masukan berisi angka dan konversi yang dituju, ditulis seperti `20 C>F`, `68 F>C`, `0 C>K`; cetak nilai hasil konversi dengan satu desimal, atau `unsupported`.

```rust starter
use std::io;

mod convert {
    // tulis kodemu di sini
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let (value, unit) = line.split_once(' ').unwrap();
        let value: f64 = value.parse().unwrap();
        println!("{value} {unit}");
    }
}
```

```rust solution
use std::io;

mod convert {
    fn round1(x: f64) -> f64 {
        (x * 10.0).round() / 10.0
    }

    pub fn c_to_f(c: f64) -> f64 {
        round1(c * 9.0 / 5.0 + 32.0)
    }

    pub fn f_to_c(f: f64) -> f64 {
        round1((f - 32.0) * 5.0 / 9.0)
    }

    pub fn c_to_k(c: f64) -> f64 {
        round1(c + 273.15)
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let (value, unit) = line.split_once(' ').unwrap();
        let value: f64 = value.parse().unwrap();
        let result = match unit.trim() {
            "C>F" => Some(convert::c_to_f(value)),
            "F>C" => Some(convert::f_to_c(value)),
            "C>K" => Some(convert::c_to_k(value)),
            _ => None,
        };
        match result {
            Some(v) => println!("{v:.1}"),
            None => println!("unsupported"),
        }
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Teori.** Item di dalam modul bersifat privat kecuali ditandai `pub`, jadi `main` bisa memanggil `convert::c_to_f` tetapi tidak `convert::round1`; fungsi bantu itu bisa berubah nanti tanpa merusak pemanggilnya. Path menamai item dari modul saat ini: `convert::c_to_f`.

**Praktik.** `round1` mengalikan dengan 10, membulatkan, lalu membagi kembali; 273,15 dibulatkan menjadi 273,2.
<!-- /task -->

<!-- task -->
## Inventaris dengan field privat

Di `mod store`, definisikan `pub struct Inventory` dengan `BTreeMap<String, u32>` yang **privat** dan method publik `new`, `add(&mut self, item, qty)`, `take(&mut self, item, qty) -> bool` (false dan tanpa perubahan jika tidak cukup), serta `report(&self) -> String` (pasangan `item:qty` digabung dengan spasi, terurut, item yang nol dihapus). Baris masukan berupa `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya (atau `empty`).

```rust starter
use std::io;

mod store {
    use std::collections::BTreeMap;

    pub struct Inventory {
        items: BTreeMap<String, u32>,
    }

    impl Inventory {
        pub fn new() -> Self {
            Inventory {
                items: BTreeMap::new(),
            }
        }
        // tulis kodemu di sini
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let inv = store::Inventory::new();
    println!("{}", input.lines().count());
}
```

```rust solution
use std::io;

mod store {
    use std::collections::BTreeMap;

    pub struct Inventory {
        items: BTreeMap<String, u32>,
    }

    impl Inventory {
        pub fn new() -> Self {
            Inventory {
                items: BTreeMap::new(),
            }
        }

        pub fn add(&mut self, item: &str, qty: u32) {
            *self.items.entry(item.to_string()).or_insert(0) += qty;
        }

        pub fn take(&mut self, item: &str, qty: u32) -> bool {
            match self.items.get_mut(item) {
                Some(have) if *have >= qty => {
                    *have -= qty;
                    if *have == 0 {
                        self.items.remove(item);
                    }
                    true
                }
                _ => false,
            }
        }

        pub fn report(&self) -> String {
            let parts: Vec<String> = self.items.iter().map(|(k, v)| format!("{k}:{v}")).collect();
            if parts.is_empty() {
                "empty".to_string()
            } else {
                parts.join(" ")
            }
        }
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut inv = store::Inventory::new();
    for line in input.lines() {
        let p: Vec<&str> = line.split_whitespace().collect();
        let qty: u32 = p[2].parse().unwrap();
        if p[0] == "add" {
            inv.add(p[1], qty);
        } else if !inv.take(p[1], qty) {
            println!("no");
        }
    }
    println!("{}", inv.report());
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Teori.** Menjaga map tetap privat berarti satu-satunya cara mengubah stok adalah lewat `add` dan `take`, sehingga aturannya (tidak pernah di bawah nol, hapus item yang kosong) tidak bisa dilewati. Match guard `Some(have) if *have >= qty` menggabungkan "ada" dan "cukup" dalam satu cabang.

**Praktik.** `BTreeMap` menjaga laporan tetap terurut tanpa langkah tambahan.
<!-- /task -->
