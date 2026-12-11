---
title: Testing dan debugging
level: advanced
minutes: 25
summary: Unit test dengan #[test] dan cargo test, assert!, assert_eq!, dan assert_ne!, test yang mengembalikan Result, should_panic, debugging dengan dbg! dan {:#?}, serta membaca error compiler.
---

## Tes tinggal di samping kodenya

Test runner Rust sudah ada di dalam Cargo. Sebuah tes adalah fungsi bertanda `#[test]`, biasanya di dalam blok `#[cfg(test)] mod tests` di bagian bawah file yang sama; `cfg(test)` berarti blok itu hanya dikompilasi untuk `cargo test`. Karena modul itu adalah anak, tes bisa menjangkau fungsi privat dengan `use super::*;`.

```rust
pub fn discount(price: u64, percent: u64) -> u64 {
    price - price * percent / 100
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn ten_percent() {
        assert_eq!(discount(50_000, 10), 45_000);
    }

    #[test]
    fn zero_percent_keeps_price() {
        assert_eq!(discount(1_000, 0), 1_000, "no discount should change nothing");
    }

    #[test]
    #[should_panic(expected = "subtract with overflow")]
    fn over_one_hundred_panics() {
        discount(100, 150);
    }
}
```

```text
$ cargo test
running 3 tests
test tests::ten_percent ... ok
test tests::zero_percent_keeps_price ... ok
test tests::over_one_hundred_panics - should panic ... ok

test result: ok. 3 passed; 0 failed; 0 ignored
```

`assert_eq!(kiri, kanan)` mencetak kedua nilai ketika berbeda, itulah sebabnya ia lebih baik daripada `assert!(a == b)`. Argumen tambahan opsional menambahkan pesan. `cargo test discount` hanya menjalankan tes yang namanya mengandung "discount".

## Tes yang mengembalikan Result

Tes boleh mengembalikan `Result<(), E>`; mengembalikan `Err` membuatnya gagal. Dengan begitu `?` bisa dipakai di dalam tes, sehingga tes yang banyak mem-parse tetap pendek. Runner di browser tidak punya `cargo test`, jadi contoh yang bisa dijalankan memanggil fungsi-fungsi tesnya dari `main` dan melapor dengan cara yang sama.

```rust run
fn parse_rgb(hex: &str) -> Result<(u8, u8, u8), String> {
    let h = hex.strip_prefix('#').ok_or("missing #")?;
    if h.len() != 6 {
        return Err(format!("expected 6 digits, got {}", h.len()));
    }
    let part = |i: usize| u8::from_str_radix(&h[i..i + 2], 16).map_err(|e| e.to_string());
    Ok((part(0)?, part(2)?, part(4)?))
}

fn parses_white() -> Result<(), String> {
    let rgb = parse_rgb("#ffffff")?;
    if rgb != (255, 255, 255) {
        return Err(format!("got {rgb:?}"));
    }
    Ok(())
}

fn rejects_short() -> Result<(), String> {
    match parse_rgb("#fff") {
        Err(e) if e.contains("6 digits") => Ok(()),
        other => Err(format!("expected a length error, got {other:?}")),
    }
}

fn parses_teal() -> Result<(), String> {
    let rgb = parse_rgb("#008080")?;
    if rgb != (0, 128, 129) {
        return Err(format!("left: {rgb:?}, right: (0, 128, 129)"));
    }
    Ok(())
}

fn main() {
    let tests: [(&str, fn() -> Result<(), String>); 3] = [
        ("parses_white", parses_white),
        ("rejects_short", rejects_short),
        ("parses_teal", parses_teal),
    ];
    let mut failed = 0;
    for (name, test) in tests {
        match test() {
            Ok(()) => println!("test {name} ... ok"),
            Err(e) => {
                failed += 1;
                println!("test {name} ... FAILED: {e}");
            }
        }
    }
    println!("{} passed; {failed} failed", tests.len() - failed);
}
```
```output
test parses_white ... ok
test rejects_short ... ok
test parses_teal ... FAILED: left: (0, 128, 128), right: (0, 128, 129)
2 passed; 1 failed
```

`parses_teal` sengaja gagal: nilai yang diharapkan punya salah ketik (129 alih-alih 128). Tes yang gagal berarti kodenya atau tesnya yang salah, dan membaca kedua nilai berdampingan memberi tahu yang mana.

## Debugging

- `dbg!(expr)` mencetak file, baris, ekspresi, dan nilainya ke stderr, lalu mengembalikan nilainya, sehingga bisa membungkus sub-ekspresi apa pun.
- `{:#?}` mencetak nilai Debug dengan rapi dalam beberapa baris.
- Error compiler punya kode seperti `E0382`; `rustc --explain E0382` mencetak penjelasan lengkap beserta contohnya.

```rust run
#[derive(Debug)]
struct Order {
    id: u32,
    items: Vec<&'static str>,
}

fn main() {
    let qty = 3;
    let total = dbg!(qty * 12_000) + 2_000;
    println!("total {total}");
    let order = Order {
        id: 7,
        items: vec!["tea", "cake"],
    };
    println!("{order:#?}");
}
```
```output
total 38000
Order {
    id: 7,
    items: [
        "tea",
        "cake",
    ],
}
[./main.rs:9:17] qty * 12_000 = 36000
```

Keluaran `dbg!` masuk ke stderr, jadi di sini muncul setelah keluaran biasa; hapus sebelum commit, sama seperti print yang tertinggal.

<!-- quiz -->
1. Apa yang dilakukan `#[cfg(test)]` pada modul tes?
   - [x] Hanya mengompilasinya untuk `cargo test`
   - [ ] Menjalankannya saat program mulai
   - [ ] Menyembunyikannya dari Git
   > Build rilis tidak menyertakan tes.
2. Mengapa lebih memilih `assert_eq!(a, b)` daripada `assert!(a == b)`?
   - [x] Ia mencetak kedua nilai ketika berbeda
   - [ ] Lebih cepat
   - [ ] Tidak pernah gagal
   > Kamu langsung melihat nilai sebenarnya.
3. Apa yang membuatmu bisa memakai `?` di dalam tes?
   - [x] Mengembalikan `Result<(), E>` dari tes
   - [ ] #[should_panic]
   - [ ] Tidak ada, itu tidak diizinkan
   > Err membuat tes gagal.
4. Ke mana `dbg!` mencetak?
   - [ ] stdout
   - [x] stderr, dengan file dan baris
   - [ ] File log
   > Dan ia mengembalikan nilainya.
<!-- /quiz -->
