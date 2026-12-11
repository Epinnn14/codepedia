---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Apa yang dikembalikan fungsi yang baris terakhirnya `a + b` tanpa titik koma?
   - [ ] Tidak ada
   - [x] Nilai `a + b`
   - [ ] Selalu error kompilasi
   > Ekspresi terakhir adalah nilai kembaliannya.
2. Apakah tipe parameter wajib ditulis?
   - [x] Ya, selalu
   - [ ] Tidak, disimpulkan otomatis
   - [ ] Hanya untuk string
   > Signature adalah kontrak antar fungsi.
3. Bagaimana fungsi mengembalikan dua nilai?
   - [ ] Tidak bisa
   - [x] Kembalikan tuple seperti `(u32, u32)`
   - [ ] Pakai dua pernyataan return
   > Destructure dengan `let (a, b) = f();`.
<!-- /quiz -->

<!-- task -->
## Pengecek bilangan prima

Tulis `fn is_prime(n: u64) -> bool` lalu pakai: untuk setiap baris masukan `n` cetak `<n> prime` atau `<n> not prime`. Lalu, setelah semua baris, cetak `primes: <jumlah>`.

```rust starter
use std::io;

fn is_prime(n: u64) -> bool {
    // tulis kodemu di sini
    n == 2
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let n: u64 = line.trim().parse().unwrap();
        println!("{n} {}", is_prime(n));
    }
}
```

```rust solution
use std::io;

fn is_prime(n: u64) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut count = 0;
    for line in input.lines() {
        let n: u64 = line.trim().parse().unwrap();
        if is_prime(n) {
            count += 1;
            println!("{n} prime");
        } else {
            println!("{n} not prime");
        }
    }
    println!("primes: {count}");
}
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Teori.** Pembagi yang lebih besar dari √n berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji `d * d <= n` sudah cukup; untuk 1 000 000 007 itu sekitar 31 623 percobaan, bukan satu miliar. `return` keluar lebih awal; `true` terakhir adalah ekspresi ekor.

**Praktik.** Tangani 0 dan 1 lebih dulu: keduanya bukan prima, dan loop-nya akan salah menerimanya.
<!-- /task -->

<!-- task -->
## Min, maks, dan rata-rata

Tulis `fn stats(values: &[i64]) -> Option<(i64, i64, f64)>` yang mengembalikan minimum, maksimum, dan rata-rata, atau `None` untuk slice kosong. Setiap baris masukan berisi bilangan bulat dipisah spasi (mungkin tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan rata-rata satu desimal, atau `empty`.

```rust starter
use std::io;

fn stats(values: &[i64]) -> Option<(i64, i64, f64)> {
    // tulis kodemu di sini
    None
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let nums: Vec<i64> = line
            .split_whitespace()
            .map(|w| w.parse().unwrap())
            .collect();
        println!("{:?}", stats(&nums));
    }
}
```

```rust solution
use std::io;

fn stats(values: &[i64]) -> Option<(i64, i64, f64)> {
    let min = *values.iter().min()?;
    let max = *values.iter().max()?;
    let mean = values.iter().sum::<i64>() as f64 / values.len() as f64;
    Some((min, max, mean))
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let nums: Vec<i64> = line
            .split_whitespace()
            .map(|w| w.parse().unwrap())
            .collect();
        match stats(&nums) {
            Some((min, max, mean)) => println!("min={min} max={max} mean={mean:.1}"),
            None => println!("empty"),
        }
    }
}
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Teori.** Menerima `&[i64]` membuat fungsi bisa menerima `Vec`, array, atau sebagiannya tanpa menyalin. `iter().min()` mengembalikan `None` pada slice kosong, dan `?` mengubahnya menjadi `None` milik fungsi, jadi tidak perlu pemeriksaan kosong tersendiri. Tuple mengembalikan tiga nilai sekaligus.

**Praktik.** `match` pada hasilnya menjaga pencetakan tetap di `main` dan logikanya di `stats`.
<!-- /task -->
