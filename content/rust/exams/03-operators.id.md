---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `-7 / 2` di Rust dengan i32?
   - [ ] `-4`
   - [x] `-3`
   - [ ] `-3.5`
   > Pembagian bilangan bulat memotong ke arah nol.
2. Apa yang terjadi pada `250u8 + 10` saat berjalan di build debug?
   - [ ] Berputar menjadi 4
   - [x] Panic karena overflow
   - [ ] Menjadi 260
   > Pakai wrapping_add atau checked_add untuk memilih.
3. Bisakah menjumlahkan `i32` dan `f64` secara langsung?
   - [ ] Ya
   - [x] Tidak, konversi dulu dengan `as f64`
   - [ ] Hanya di build rilis
   > Rust tidak punya konversi angka implisit.
<!-- /quiz -->

<!-- task -->
## Pecah waktu

Baca jumlah detik (0 atau lebih). Cetak sebagai `H:MM:SS`, jam tanpa nol di depan, sedangkan menit dan detik dua digit.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let total: u64 = input.trim().parse().unwrap();
    // tulis kodemu di sini
    println!("{total}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let total: u64 = input.trim().parse().unwrap();
    let h = total / 3600;
    let m = total % 3600 / 60;
    let s = total % 60;
    println!("{h}:{m:02}:{s:02}");
}
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Teori.** `/` dan `%` pada bilangan bulat memberi hasil bagi dan sisa. `total % 3600 / 60` mengambil detik yang tersisa setelah jam penuh lalu mengubahnya menjadi menit; `%` dan `/` punya prioritas sama dan dijalankan dari kiri ke kanan.

**Praktik.** `{m:02}` mengisi nol sampai lebar 2.
<!-- /task -->

<!-- task -->
## Penjumlahan aman

Setiap baris berisi dua angka `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah>` jika jumlahnya muat di `u8`, selain itu `a+b=overflow`. Cetak juga `even` atau `odd` setelah jumlahnya ketika muat.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let mut parts = line.split_whitespace();
        let a: u8 = parts.next().unwrap().parse().unwrap();
        let b: u8 = parts.next().unwrap().parse().unwrap();
        // tulis kodemu di sini
        println!("{a} {b}");
    }
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let mut parts = line.split_whitespace();
        let a: u8 = parts.next().unwrap().parse().unwrap();
        let b: u8 = parts.next().unwrap().parse().unwrap();
        match a.checked_add(b) {
            Some(sum) => {
                let kind = if sum % 2 == 0 { "even" } else { "odd" };
                println!("{a}+{b}={sum} {kind}");
            }
            None => println!("{a}+{b}=overflow"),
        }
    }
}
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Teori.** `a + b` biasa pada `u8` panic saat overflow di build debug dan berputar di build rilis. `checked_add` membuat pilihannya eksplisit dengan mengembalikan `Option<u8>`: `None` ketika hasilnya tidak muat.

**Praktik.** `match` pada `Option` menangani kedua kasus; `if` adalah ekspresi, jadi bisa langsung memilih katanya.
<!-- /task -->
