---
title: Ujian: Variabel, nilai, dan tipe
---

<!-- quiz -->
1. Apa yang dilakukan `let x = 5; x = 6;`?
   - [ ] Mengubah x menjadi 6
   - [x] Gagal dikompilasi: x tidak bisa diubah
   - [ ] Membuat x kedua
   > Pakai `let mut x` agar bisa diubah.
2. Apa itu shadowing?
   - [x] Mendeklarasikan variabel baru dengan nama sama memakai `let`
   - [ ] Menyembunyikan fungsi
   - [ ] Kebocoran memori
   > Variabel barunya bahkan boleh bertipe lain.
3. Apa yang dikembalikan `"42".parse::<u8>()`?
   - [ ] `42`
   - [x] `Ok(42)`
   - [ ] `Some(42)`
   > Parsing bisa gagal, jadi mengembalikan Result.
<!-- /quiz -->

<!-- task -->
## Total belanja

Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah) dan `total <s + t>`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let price: u64 = lines.next().unwrap().trim().parse().unwrap();
    // tulis kodemu di sini
    println!("{price}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let price: u64 = lines.next().unwrap().trim().parse().unwrap();
    let qty: u64 = lines.next().unwrap().trim().parse().unwrap();
    let subtotal = price * qty;
    let tax = subtotal * 11 / 100;
    println!("subtotal {subtotal}");
    println!("tax {tax}");
    println!("total {}", subtotal + tax);
}
```

```tests
in:
12500
3
out:
subtotal 37500
tax 4125
total 41625
---
in:
999
1
out:
subtotal 999
tax 109
total 1108
---
in:
3000000000
4
out:
subtotal 12000000000
tax 1320000000
total 13320000000
```

<!-- explain -->
**Teori.** Pembagian bilangan bulat memotong, jadi `* 11 / 100` membulatkan ke bawah; mengalikan dulu menjaga ketelitian. Tes ketiga melebihi `u32::MAX` (sekitar 4,29 miliar), sehingga `u32` akan overflow dan panic; `u64` sanggup menampungnya.

**Praktik.** Tulis tipenya di `let price: u64` agar `parse` tahu apa yang harus dihasilkan.
<!-- /task -->

<!-- task -->
## Tukar dan jelaskan

Baca dua bilangan bulat `a` dan `b` (satu per baris, bisa negatif). Tukar keduanya lalu cetak `a=<a> b=<b>`, kemudian di baris kedua cetak `sum=<a+b> product=<a*b>` memakai nilai yang sudah ditukar.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<i64> = input.lines().map(|l| l.trim().parse().unwrap()).collect();
    let (a, b) = (nums[0], nums[1]);
    // tulis kodemu di sini
    println!("a={a} b={b}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<i64> = input.lines().map(|l| l.trim().parse().unwrap()).collect();
    let (a, b) = (nums[0], nums[1]);
    let (a, b) = (b, a);
    println!("a={a} b={b}");
    println!("sum={} product={}", a + b, a * b);
}
```

```tests
in:
3
8
out:
a=8 b=3
sum=11 product=24
---
in:
-4
10
out:
a=10 b=-4
sum=6 product=-40
---
in:
0
0
out:
a=0 b=0
sum=0 product=0
```

<!-- explain -->
**Teori.** `let (a, b) = (b, a);` men-destructure tuple dan **membayangi** nama lamanya, jadi tidak perlu variabel sementara maupun `mut`. Dengan `mut` kamu juga bisa memanggil `std::mem::swap(&mut a, &mut b)`.

**Praktik.** `i64` menerima bilangan negatif; `u64` akan gagal mem-parse `-4`.
<!-- /task -->
