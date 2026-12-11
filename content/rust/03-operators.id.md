---
title: Operator dan ekspresi
level: beginner
minutes: 15
summary: Aritmetika, luapan bilangan bulat dan method checked serta wrapping, perbandingan, logika boolean, if sebagai ekspresi, dan mengapa hampir semua hal di Rust adalah ekspresi.
---

## Aritmetika

`+ - * / %` butuh kedua sisi dengan **tipe yang sama**: `i32 + i64` tidak terkompilasi. Pembagian bilangan bulat dipotong ke arah nol; `%` mengikuti tanda sisi kiri dan `rem_euclid` memberi hasil yang tidak negatif. Float punya method: `powi`, `sqrt`, `abs`, `round`, `floor`.

```rust run
fn main() {
    let (a, b) = (17, 5);
    println!("{} {} {} {} {}", a + b, a - b, a * b, a / b, a % b);
    println!("{} {} {}", -17 / 5, -17 % 5, (-17_i32).rem_euclid(5));
    println!(
        "{} {} {:.4}",
        2_i32.pow(10),
        2.0_f64.powi(10),
        2.0_f64.sqrt()
    );
    println!("{}", 0.1 + 0.2);
}
```
```output
22 12 85 3 2
-3 -2 3
1024 1024 1.4142
0.30000000000000004
```

`{:.4}` mencetak empat desimal. Menulis `2_i32` memberi literal tipenya secara langsung.

## Luapan

Pada build debug (seperti halaman ini), luapan bilangan bulat **panic** alih-alih membungkus diam-diam; build release membungkusnya. Ketika luapan mungkin terjadi, nyatakan apa yang kamu inginkan: `checked_add` mengembalikan `Option` (`None` saat meluap), `wrapping_add` membungkus, `saturating_add` berhenti di batasnya.

```rust run
fn main() {
    let max: u8 = 250;
    println!("{:?} {:?}", max.checked_add(5), max.checked_add(10));
    println!("{} {}", max.wrapping_add(10), max.saturating_add(10));
    let step: u8 = 10;
    println!("{}", max + step);
}
```
```output
[0m[1m[38;5;9merror[0m[0m[1m: this arithmetic operation will overflow[0m
[0m [0m[0m[1m[38;5;12m--> [0m[0m./main.rs:6:20[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;12m6[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0m    println!("{}", max + step);[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                    [0m[0m[1m[38;5;9m^^^^^^^^^^[0m[0m [0m[0m[1m[38;5;9mattempt to compute `250_u8 + 10_u8`, which would overflow[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m  [0m[0m[1m[38;5;12m= [0m[0m[1mnote[0m[0m: `#[deny(arithmetic_overflow)]` on by default[0m
```

## Perbandingan dan logika

`== != < <= > >=` membandingkan nilai dengan tipe yang sama; string dibandingkan berdasarkan isinya. `&&` dan `||` bersifat short-circuit, `!` adalah negasi. Kondisi harus `bool`: `if count {}` tidak terkompilasi untuk angka.

## Semuanya adalah ekspresi

`if` dan blok menghasilkan nilai: ekspresi terakhir tanpa titik koma adalah hasilnya. Jadi tidak ada operator ternary; `if` yang mengerjakannya.

```rust run
fn main() {
    let score = 72;
    let passed = score >= 70 && score <= 100;
    println!("{passed} {} {}", score == 72, "apple" < "banana");

    let items = 1;
    let label = if items == 1 { "item" } else { "items" };
    println!("{items} {label}");

    let shipping = {
        let base = 10_000;
        let heavy = true;
        if heavy {
            base * 2
        } else {
            base
        }
    };
    println!("{shipping}");
}
```
```output
true true true
1 item
20000
```

Kedua cabang `if` yang dipakai sebagai nilai harus bertipe sama. Titik koma setelah ekspresi terakhir mengubahnya menjadi pernyataan bernilai `()`, nilai "unit" yang kosong, sumber umum error tipe.

## Penugasan gabungan

`+=`, `-=`, `*=`, `/=`, `%=` memperbarui variabel `mut`. Tidak ada `++` atau `--`: tulis `x += 1`.

<!-- quiz -->
1. Apakah `let x: i64 = 5_i32 + 3_i64;` terkompilasi?
   - [ ] Ya
   - [x] Tidak, kedua sisi butuh tipe yang sama
   - [ ] Hanya di mode release
   > Konversi dengan `as` atau `i64::from`.
2. Apa yang dikembalikan `250_u8.checked_add(10)`?
   - [ ] `4`
   - [x] `None`
   - [ ] `255`
   > Ia Some hanya ketika hasilnya muat.
3. Bagaimana memilih di antara dua nilai di Rust?
   - [ ] `cond ? a : b`
   - [x] `if cond { a } else { b }`
   - [ ] `a or b`
   > if adalah ekspresi.
4. Bagaimana menaikkan `x` sebanyak satu?
   - [ ] `x++`
   - [x] `x += 1`
   - [ ] `++x`
   > Rust tidak punya operator increment.
<!-- /quiz -->
