---
title: Idiom dan gaya
level: advanced
minutes: 25
summary: Kombinator Option dan Result, if let dan let-else, matches!, sintaks struct update dengan Default, From dan Into, newtype, iterator sebagai ganti loop indeks, rustfmt dan clippy.
---

## Kombinator Option dan Result

Alih-alih menumpuk `match`, rangkai method-method kecil: `map` mengubah nilai di dalamnya, `and_then` merangkai langkah lain yang bisa gagal, `unwrap_or` / `unwrap_or_else` memberi nilai cadangan, `ok_or` mengubah `Option` menjadi `Result`, dan `filter` mempertahankan nilai hanya jika lolos uji. `if let` menangani satu kasus; `let … else` menangani kasus lainnya dan keluar lebih awal.

```rust run
use std::collections::HashMap;

fn discount_for(code: &str) -> Option<u32> {
    let codes = HashMap::from([("HEMAT10", 10), ("MERDEKA", 17)]);
    codes.get(code.trim().to_uppercase().as_str()).copied()
}

fn final_price(price: u32, code: Option<&str>) -> u32 {
    let pct = code.and_then(discount_for).unwrap_or(0);
    price - price * pct / 100
}

fn first_word_len(text: &str) -> Result<usize, String> {
    let Some(word) = text.split_whitespace().next() else {
        return Err("empty text".to_string());
    };
    Ok(word.len())
}

fn main() {
    println!(
        "{} {} {}",
        final_price(100_000, Some(" hemat10")),
        final_price(100_000, Some("X")),
        final_price(100_000, None)
    );
    println!(
        "{:?} {:?}",
        first_word_len("  sate ayam"),
        first_word_len("   ")
    );
    let age = "17".parse::<u32>().ok().filter(|a| *a >= 18).map(|a| a * 2);
    println!("{age:?}");
    if let Some(p) = discount_for("merdeka") {
        println!("{p}%");
    }
    let ch = 'x';
    println!("{}", matches!(ch, 'a'..='z' | '_'));
}
```
```output
90000 100000 100000
Ok(4) Err("empty text")
None
17%
true
```

`code.and_then(discount_for)` mengirim fungsi berdasarkan namanya di tempat yang mengharapkan closure: jika kodenya ada, cari; kedua langkah bisa menghasilkan `None`.

## Membangun nilai

Implementasikan atau derive `Default` untuk nilai bawaan yang masuk akal, lalu pakai **sintaks struct update** `..Default::default()` untuk mengatur hanya yang berbeda. Implementasikan `From<X> for Y` dan kamu mendapat `x.into()` secara gratis. **Newtype** (`struct Rupiah(u64);`) memberi angka biasa tipenya sendiri, sehingga kamu tidak bisa mengirim jumlah barang di tempat yang mengharapkan harga.

```rust run
use std::fmt;

#[derive(Debug, Clone, Copy, PartialEq, PartialOrd)]
struct Rupiah(u64);

impl From<u64> for Rupiah {
    fn from(n: u64) -> Self {
        Rupiah(n)
    }
}

impl fmt::Display for Rupiah {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "Rp{}", self.0)
    }
}

#[derive(Debug)]
struct Config {
    host: String,
    port: u16,
    retries: u8,
    verbose: bool,
}

impl Default for Config {
    fn default() -> Self {
        Config {
            host: "localhost".into(),
            port: 8080,
            retries: 3,
            verbose: false,
        }
    }
}

fn charge(amount: Rupiah) -> String {
    format!("charged {amount}")
}

fn main() {
    let c = Config {
        verbose: true,
        port: 9000,
        ..Default::default()
    };
    println!("{c:?}");
    let price: Rupiah = 25_000.into();
    println!("{} {}", charge(price), price > Rupiah(20_000));
    // charge(3); // error: expected `Rupiah`, found integer
}
```
```output
Config { host: "localhost", port: 9000, retries: 3, verbose: true }
charged Rp25000 true
```

## Iterator sebagai ganti loop indeks

`for i in 0..v.len() { v[i] … }` memeriksa batas di setiap akses dan menyembunyikan maksud. Iterasi langsung (`for x in &v`), pakai `enumerate` ketika butuh posisinya, `windows(2)` untuk tetangga, `chunks(n)` untuk kelompok, dan `zip` untuk menelusuri dua list bersamaan.

```rust run
fn main() {
    let temps = [29, 31, 30, 33, 35, 34];
    let rises = temps.windows(2).filter(|w| w[1] > w[0]).count();
    println!("rises: {rises}");
    for (day, pair) in temps.chunks(2).enumerate() {
        println!("day {}: {:?}", day + 1, pair);
    }
    let hottest = temps
        .iter()
        .enumerate()
        .max_by_key(|&(_, t)| t)
        .map(|(i, _)| i + 1);
    println!("hottest reading #{}", hottest.unwrap());

    let label = if temps.iter().all(|&t| t < 36) {
        "no heat alert"
    } else {
        "heat alert"
    };
    println!("{label}");
    let s: String = ["a", "b", "c"].join("-");
    println!("{s}");
}
```
```output
rises: 3
day 1: [29, 31]
day 2: [30, 33]
day 3: [35, 34]
hottest reading #5
no heat alert
a-b-c
```

## Perkakas menentukan gaya

- `cargo fmt` (rustfmt) memformat semuanya dengan cara yang sama, sehingga gaya tidak pernah menjadi topik code review.
- `cargo clippy` menambahkan ratusan lint yang menangkap kode yang tidak idiomatis: `clone` yang tidak perlu, `len() == 0` alih-alih `is_empty()`, loop manual yang bisa menjadi iterator.
- Penamaan: `snake_case` untuk fungsi dan variabel, `CamelCase` untuk tipe dan trait, `SCREAMING_SNAKE_CASE` untuk konstanta.
- Kembalikan `Result` untuk kegagalan yang bisa diduga, simpan `unwrap` untuk tes dan kasus yang mustahil, dan utamakan peminjaman (`&str`, `&[T]`) di parameter.

<!-- quiz -->
1. Apa yang dilakukan `opt.and_then(f)` ketika opt berisi `Some(x)`?
   - [x] Mengembalikan f(x), yang juga sebuah Option
   - [ ] Selalu mengembalikan Some
   - [ ] Panic
   > map akan membungkus hasilnya lagi.
2. Apa yang dilakukan `..Default::default()` di literal struct?
   - [x] Mengisi setiap field yang tidak ditulis dengan nilai bawaannya
   - [ ] Mengatur ulang struct
   - [ ] Tidak ada
   > Sintaks struct update.
3. Mengapa membungkus harga dalam `struct Rupiah(u64)`?
   - [ ] Agar lebih cepat
   - [x] Agar sistem tipe mencegah tercampurnya harga dengan angka lain
   - [ ] Diwajibkan oleh Display
   > Newtype tidak berbiaya saat berjalan.
4. Perkakas mana yang menunjukkan kode Rust yang tidak idiomatis?
   - [ ] cargo fmt
   - [x] cargo clippy
   - [ ] cargo doc
   > fmt hanya memformat.
<!-- /quiz -->
