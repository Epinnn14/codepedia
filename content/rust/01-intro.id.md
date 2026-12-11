---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Untuk apa Rust dibuat, fn main dan println!, macro, cara compiler menjelaskan error, dan apa itu panic.
---

## Apa itu Rust

Rust adalah bahasa sistem yang dikompilasi: secepat C dan C++ dan tanpa garbage collector, tetapi menutup sekelompok besar bug (memakai memori yang sudah dibebaskan, data race, crash karena pointer null) **saat kompilasi**, lewat aturan kepemilikannya (ownership). Rust dipakai untuk browser (sebagian Firefox), sistem operasi, alat command-line, game engine, back end web, dan WebAssembly.

Di halaman ini programmu dikompilasi oleh `rustc` sungguhan yang dibangun untuk WebAssembly lalu dijalankan di browsermu. Compiler-nya ketat, dan pesan error-nya terkenal sangat membantu: bacalah, biasanya pesan itu memberi tahu persis cara memperbaiki masalahnya.

<!-- diagram: how-code-runs -->

## Program pertamamu

Program Rust dimulai di `fn main()`. `println!` mencetak satu baris; `!` berarti ia adalah **macro**, kode yang diperluas saat kompilasi, itulah sebabnya `println!` bisa memeriksa string formatnya. `{}` di string format diganti dengan argumen berikutnya.

```rust run
fn main() {
    println!("hello what can we build now?");
    let year = 2026;
    println!("{} lessons in {}", 20, year);
    println!("{year} is also fine inside the braces");
    print!("no newline, ");
    println!("then one");
}
```
```output
hello what can we build now?
20 lessons in 2026
2026 is also fine inside the braces
no newline, then one
```

Pernyataan diakhiri `;`. `let` membuat variabel (pelajaran 2). Nama di dalam kurung kurawal (`{year}`) langsung ditangkap, sehingga string format yang panjang tetap mudah dibaca.

## Komentar

Komentar `//` berlaku sampai akhir baris. `///` di atas sebuah item adalah **doc comment**: `cargo doc` mengubahnya menjadi dokumentasi, dan kode di dalamnya bahkan bisa dijalankan sebagai tes.

## Error kompilasi

Compiler memeriksa tipe, kepemilikan, dan banyak hal lain sebelum apa pun berjalan. Ketika ia menolak, ia menunjuk tempat yang persis dan sering menyarankan perbaikannya.

```rust run
/// Adds tax to a price in rupiah.
fn with_tax(price: u32) -> u32 {
    price + price * 11 / 100
}

fn main() {
    println!("start");
    let total: u32 = with_tax("12500");
    println!("{total}");
}
```
```output
[0m[1m[38;5;9merror[E0308][0m[0m[1m: mismatched types[0m
[0m [0m[0m[1m[38;5;12m--> [0m[0m./main.rs:8:31[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;12m8[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0m    let total: u32 = with_tax("12500");[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                      [0m[0m[1m[38;5;12m--------[0m[0m [0m[0m[1m[38;5;9m^^^^^^^[0m[0m [0m[0m[1m[38;5;9mexpected `u32`, found `&str`[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                      [0m[0m[1m[38;5;12m|[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m                      [0m[0m[1m[38;5;12marguments to this function are incorrect[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;10mnote[0m[0m: function defined here[0m
[0m [0m[0m[1m[38;5;12m--> [0m[0m./main.rs:2:4[0m
[0m  [0m[0m[1m[38;5;12m|[0m
[0m[1m[38;5;12m2[0m[0m [0m[0m[1m[38;5;12m|[0m[0m [0m[0mfn with_tax(price: u32) -> u32 {[0m
[0m  [0m[0m[1m[38;5;12m|[0m[0m    [0m[0m[1m[38;5;10m^^^^^^^^[0m[0m [0m[0m[1m[38;5;12m----------[0m
```

Baca pesannya dari atas: kode error (`E0308`, cari dengan `rustc --explain E0308`), baris dan kolom, tipe yang bertentangan, dan petunjuknya. Perhatikan bahwa `start` tidak tercetak: tidak ada yang berjalan sampai programnya terkompilasi.

## Panic

Beberapa masalah baru ditemukan saat berjalan, seperti mengindeks melewati ujung sebuah vector. Rust lalu **panic**: ia berhenti dan mencetak pesan beserta file dan barisnya. Output yang tercetak sebelum panic tetap ada.

```rust run
fn main() {
    let scores = vec![90, 85];
    println!("start");
    let third = scores[2];
    println!("{third}");
}
```
```output
start

thread 'main' (1) panicked at ./main.rs:4:23:
index out of bounds: the len is 2 but the index is 2
```

## Menjalankan Rust di komputermu

Pasang Rust dengan **rustup** (rustup.rs). Lalu `cargo new hello` membuat proyek, `cargo run` membangun dan menjalankannya, `cargo build --release` membuat executable yang dioptimalkan, `cargo fmt` memformat kode, dan `cargo clippy` menyarankan perbaikan. Cargo adalah build tool sekaligus package manager; pustaka ("crate") berasal dari crates.io.

<!-- quiz -->
1. Apa arti `!` di `println!`?
   - [x] Itu macro
   - [ ] Ia panic
   - [ ] Itu unsafe
   > Macro diperluas saat kompilasi.
2. Di mana program Rust dimulai?
   - [x] Di `fn main()`
   - [ ] Di baris pertama
   - [ ] Di lib.rs
   > Program biner dimulai di main.
3. Apa yang terjadi ketika kode panic?
   - [ ] Itu error kompilasi
   - [x] Program berhenti dengan pesan; output sebelumnya tetap ada
   - [ ] Diabaikan
   > Panic untuk bug dan keadaan yang mustahil.
4. Alat mana yang membangun, menjalankan, dan mengelola dependensi?
   - [ ] rustc
   - [x] cargo
   - [ ] rustfmt
   > cargo memanggil rustc untukmu.
<!-- /quiz -->
