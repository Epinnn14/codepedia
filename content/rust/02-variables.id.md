---
title: Variabel, nilai, dan tipe
level: beginner
minutes: 20
summary: let dan mut, shadowing, tipe skalar, const, konversi eksplisit dengan as dan From, serta mengurai teks menjadi angka.
---

## let dan mut

Variabel secara bawaan **tidak bisa diubah**: `let x = 5;` tidak bisa diganti. Tambahkan `mut` untuk mengizinkan perubahan. Ini membuat jelas nilai mana yang berubah dan mana yang tetap. Tipe disimpulkan dari nilainya, atau ditulis setelah titik dua.

```rust run
fn main() {
    let city = "Bandung";
    let mut count = 3;
    count += 1;
    let price: f64 = 12_500.0;
    println!("{city} {count} {price}");
    count = "four";
}
```
```output
[0m[1m[38;5;9merror[E0308][0m[0m[1m: mismatched types[0m
[0m [0m[0m[1m[38;5;12m--> [0m[0m./main.rs:7:13[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;12m3[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0m    let mut count = 3;[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                     [0m[0m[1m[38;5;12m-[0m[0m [0m[0m[1m[38;5;12mexpected due to this value[0m
[0m[1m[38;5;12m...[0m
[0m[1m[38;5;12m7[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0m    count = "four";[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m             [0m[0m[1m[38;5;9m^^^^^^[0m[0m [0m[0m[1m[38;5;9mexpected integer, found `&str`[0m
```

Tipe tidak pernah berubah setelah ditetapkan, jadi memberikan teks ke variabel bilangan bulat adalah error. **Shadowing** berbeda: `let` baru dengan nama yang sama membuat variabel baru, yang boleh bertipe baru. Ini berguna untuk mengubah sebuah nilai langkah demi langkah.

```rust run
fn main() {
    let input = "  42  ";
    let input = input.trim();
    let input: i32 = input.parse().unwrap();
    println!("{}", input * 2);

    let (x, y) = (3, 4);
    let _unused = 0; // a leading underscore silences the "unused" warning
    println!("{x} {y}");
}
```
```output
84
3 4
```

## Tipe skalar

| Tipe | Isi |
| --- | --- |
| `i8` `i16` `i32` `i64` `i128` | bilangan bulat bertanda (`i32` adalah bawaannya) |
| `u8` `u16` `u32` `u64` `usize` | bilangan bulat tanpa tanda (`usize` untuk indeks dan panjang) |
| `f64`, `f32` | bilangan floating-point (`f64` adalah bawaannya) |
| `bool` | `true` atau `false` |
| `char` | satu nilai skalar Unicode, dalam tanda kutip tunggal (4 byte) |

Teks adalah `&str` (potongan string yang dipinjam) atau `String` (string milik sendiri yang bisa bertambah), dibahas di pelajaran 4.

```rust run
fn main() {
    let small: u8 = 255;
    let big: i64 = 10_000_000_000;
    let ratio = 7.0 / 2.0;
    let ok = big > 0;
    let letter = 'é';
    println!("{small} {big} {ratio} {ok} {letter}");
    println!("{} {} {}", i32::MAX, u8::MAX, f64::EPSILON);
}
```
```output
255 10000000000 3.5 true é
2147483647 255 0.0000000000000002220446049250313
```

## Konstanta

`const NAMA: Tipe = nilai;` mendeklarasikan konstanta yang diketahui saat kompilasi; tipenya wajib dan namanya `UPPER_SNAKE_CASE`. Konstanta boleh dideklarasikan di luar fungsi.

## Konversi

Rust tidak pernah mengonversi angka secara diam-diam. `as` mengonversi antartipe angka (memotong float, membungkus bilangan bulat yang tidak muat). `From`/`into` hanya mengonversi ketika tidak ada informasi yang bisa hilang, dan `try_from` mengembalikan `Result` ketika konversinya bisa gagal.

```rust run
const TAX_RATE: f64 = 0.11;
const MAX_ITEMS: usize = 50;

fn main() {
    let items: u32 = 3;
    let price: f64 = 12_500.0;
    let total = price * items as f64;
    println!("{} {}", total * (1.0 + TAX_RATE), MAX_ITEMS);

    println!("{} {} {}", 7.9_f64 as i32, -1_i32 as u8, 300_i32 as u8);
    let wide: i64 = i64::from(items);
    let narrow = u8::try_from(300_i32);
    println!("{wide} {narrow:?}");
}
```
```output
41625.00000000001 50
7 255 44
3 Err(TryFromIntError(()))
```

`{narrow:?}` memakai format **Debug**, yang mencetak tipe seperti `Result` dan `Option` beserta isinya.

## Mengurai teks

`"42".parse::<i32>()` mengembalikan `Result`: `Ok(42)` atau `Err(…)` untuk teks yang bukan angka. `unwrap()` mengeluarkan nilainya dan panic jika error, cukup untuk percobaan cepat; pelajaran 13 menunjukkan cara menangani error dengan benar.

```rust run
fn main() {
    let good = "42".parse::<i32>();
    let bad = "4x2".parse::<i32>();
    let float: f64 = "3.5".parse().unwrap();
    println!("{good:?} {bad:?} {}", float * 2.0);
    println!("{}", good.unwrap() + 1);
    println!("{}", "12px".parse::<i32>().unwrap_or(0));
}
```
```output
Ok(42) Err(ParseIntError { kind: InvalidDigit }) 7
43
0
```

<!-- quiz -->
1. Bagaimana membuat variabel bisa diubah?
   - [ ] `let var x`
   - [x] `let mut x`
   - [ ] Variabel selalu bisa diubah
   > Tidak bisa diubah adalah bawaannya.
2. Apa itu shadowing?
   - [ ] Mengubah tipe variabel di tempat
   - [x] Mendeklarasikan variabel baru dengan nama yang sama memakai let
   - [ ] Menyembunyikan fungsi
   > Variabel baru boleh bertipe berbeda.
3. Apa yang dikembalikan `"4x2".parse::<i32>()`?
   - [ ] 0
   - [x] `Err` di dalam Result
   - [ ] Panic
   > unwrap() padanya akan panic.
4. Apa hasil `300_i32 as u8`?
   - [ ] 255
   - [x] 44 (membungkus)
   - [ ] Error
   > Pakai try_from untuk mendeteksi luapan.
<!-- /quiz -->
