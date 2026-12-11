---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Di mana program Rust mulai berjalan?
   - [x] Di `fn main()`
   - [ ] Di baris pertama file
   - [ ] Di `mod main`
   > Setiap crate biner punya fungsi main.
2. Mengapa `println!` diakhiri `!`?
   - [x] Itu macro
   - [ ] Ia bisa gagal
   - [ ] Itu unsafe
   > Macro memeriksa string format saat kompilasi.
3. Apa yang terjadi ketika kode mengindeks melewati akhir vector?
   - [ ] Membaca memori sampah
   - [x] Panic dengan pesan index out of bounds
   - [ ] Mengembalikan 0
   > Output yang sudah dicetak sebelum panic tetap ada.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Rust.`, dan `<nama> has <n> letters.` dengan `n` menghitung karakter, bukan byte.

```rust starter
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();
    // tulis kodemu di sini
    println!("{name}");
}
```

```rust solution
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();
    println!("Hello, {name}!");
    println!("Welcome to Rust.");
    println!("{name} has {} letters.", name.chars().count());
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Rust.
Sari has 4 letters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Rust.
Budi Santoso has 12 letters.
---
in:
Zoë
out:
Hello, Zoë!
Welcome to Rust.
Zoë has 3 letters.
```

<!-- explain -->
**Teori.** `read_line` menambahkan baris beserta newline-nya ke sebuah `String`; `trim()` membuangnya dan mengembalikan `&str`. `len()` menghitung byte UTF-8, sehingga `ë` terhitung dua kali; `chars().count()` menghitung karakter.

**Praktik.** Argumen bernama seperti `{name}` membaca variabel yang ada dalam cakupan; ekspresi seperti `name.chars().count()` butuh `{}` posisional.
<!-- /task -->

<!-- task -->
## Nama dalam kotak

Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (jumlah karakter + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.

```rust starter
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();
    // tulis kodemu di sini
    println!("| {name} |");
}
```

```rust solution
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();
    let edge = format!("+{}+", "-".repeat(name.chars().count() + 2));
    println!("{edge}");
    println!("| {name} |");
    println!("{edge}");
}
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
Rust
out:
+------+
| Rust |
+------+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Teori.** `"-".repeat(n)` membuat `String` baru berisi potongan itu yang diulang `n` kali. Menghitung karakter membuat kotaknya tetap lurus untuk nama beraksen.

**Praktik.** Bangun garis tepinya sekali dengan `format!` lalu cetak dua kali, alih-alih mengulang ekspresinya.
<!-- /task -->
