---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Apa yang ditinggalkan `read_line` di akhir string?
   - [ ] Tidak ada
   - [x] Karakter baris baru
   - [ ] Sebuah spasi
   > Panggil trim() sebelum parse.
2. Apa yang dilakukan `{:>8.2}` pada 3.14159?
   - [x] Meratakan kanan `3.14` dalam 8 kolom
   - [ ] Mencetak 8 desimal
   - [ ] Meratakan kiri
   > Lebar, lalu presisi setelah titik.
3. Ke mana `eprintln!` menulis?
   - [ ] stdout
   - [x] stderr
   - [ ] Sebuah file
   > Jauhkan pesan diagnostik dari output utama.
<!-- /quiz -->

<!-- task -->
## Tabel struk

Setiap baris masukan berisi `nama jumlah harga`. Cetak satu baris per item: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 diikuti total keseluruhan rata kanan dalam 8.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut grand = 0;
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let qty: u64 = parts[1].parse().unwrap();
        let price: u64 = parts[2].parse().unwrap();
        grand += qty * price;
        // tulis kodemu di sini
    }
    println!("{grand}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut grand = 0;
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let qty: u64 = parts[1].parse().unwrap();
        let price: u64 = parts[2].parse().unwrap();
        grand += qty * price;
        println!("{:<8}{:>3} {:>8}", parts[0], qty, qty * price);
    }
    println!("{}", "-".repeat(20));
    println!("{:<12}{:>8}", "TOTAL", grand);
}
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Teori.** Di spesifikasi format, `<` meratakan kiri, `>` meratakan kanan, dan angkanya adalah lebar minimum; nilai yang lebih panjang tidak pernah dipotong. Kolom-kolomnya sejajar karena setiap baris memakai lebar yang sama: 8 + 3 + 1 + 8 = 20, sama dengan garis pemisahnya.

**Praktik.** `"-".repeat(20)` menghindari mengetik garisnya secara manual.
<!-- /task -->

<!-- task -->
## Rata-rata angka

Masukan berisi angka yang dipisahkan spasi dan baris baru (mungkin ada baris kosong). Cetak `count <n>`, `sum <s>` dengan dua desimal, dan `avg <a>` dengan dua desimal. Jika tidak ada angka, cetak `no data`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<f64> = input
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    // tulis kodemu di sini
    println!("{}", nums.len());
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<f64> = input
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    if nums.is_empty() {
        println!("no data");
        return;
    }
    let sum: f64 = nums.iter().sum();
    println!("count {}", nums.len());
    println!("sum {sum:.2}");
    println!("avg {:.2}", sum / nums.len() as f64);
}
```

```tests
in:
1 2 3
4
out:
count 4
sum 10.00
avg 2.50
---
in:
2.5

7.25 -1
out:
count 3
sum 8.75
avg 2.92
---
in:
out:
no data
```

<!-- explain -->
**Teori.** Membaca seluruh stdin dengan `io::read_to_string` lalu memecah di whitespace menangani campuran spasi, baris baru, dan baris kosong. Membagi dengan `nums.len()` butuh `as f64` karena Rust tidak pernah mengonversi angka secara implisit.

**Praktik.** Periksa masukan kosong lebih dulu: rata-rata dari ketiadaan akan menjadi `NaN`.
<!-- /task -->
