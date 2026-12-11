---
title: String dan teks
level: beginner
minutes: 20
summary: String dan &str, UTF-8 dan char, method string yang umum, membangun teks dengan format! dan push_str, dan mengapa string tidak bisa diindeks berdasarkan posisi.
---

## String dan &str

Rust punya dua tipe teks utama. `&str` adalah **string slice**: tampilan pinjaman atas teks UTF-8 milik pihak lain (literal string bertipe `&'static str`). `String` adalah buffer **milik sendiri** yang bisa bertambah. Fungsi biasanya menerima `&str` (teks apa pun bisa dipinjam sebagai `&str`) dan mengembalikan `String` ketika ia membuat teks baru.

```rust run
fn shout(text: &str) -> String {
    format!("{}!", text.to_uppercase())
}

fn main() {
    let literal: &str = "hai";
    let mut owned = String::from("Sari");
    owned.push_str(" Dewi");
    owned.push('!');
    println!("{} {} {}", shout(literal), shout(&owned), owned.len());
}
```
```output
HAI! SARI DEWI!! 10
```

`&owned` meminjam `String` sebagai `&str`. `format!` bekerja seperti `println!` tetapi mengembalikan `String`.

## UTF-8, byte, dan char

String adalah UTF-8: `len()` menghitung **byte**, dan satu karakter bisa memakai satu sampai empat byte. Itulah sebabnya `text[0]` tidak terkompilasi: posisi byte bisa jatuh di tengah sebuah karakter. Pakai `chars()` untuk menelusuri karakter, `chars().count()` untuk menghitungnya, dan slice seperti `&text[0..3]` hanya di batas karakter yang sudah diketahui.

```rust run
fn main() {
    let word = "kopi☕";
    println!("{} {}", word.len(), word.chars().count());
    for (i, c) in "héllo".char_indices() {
        print!("{i}:{c} ");
    }
    println!();
    let first: char = word.chars().next().unwrap();
    let last = word.chars().last().unwrap();
    println!("{first} {last} {}", &word[0..4]);
    let reversed: String = "stressed".chars().rev().collect();
    println!("{reversed}");
}
```
```output
7 5
0:h 1:é 3:l 4:l 5:o 
k ☕ kopi
desserts
```

## Method yang berguna

| Method | Fungsinya |
| --- | --- |
| `trim()`, `trim_start()`, `trim_end()` | membuang spasi di sekelilingnya |
| `to_uppercase()`, `to_lowercase()` | mengubah huruf besar kecil (mengembalikan `String`) |
| `contains`, `starts_with`, `ends_with` | menguji keberadaan teks |
| `find(pola)` | posisi byte sebagai `Option<usize>` |
| `split(pola)`, `split_whitespace()`, `lines()` | iterator atas potongan-potongan |
| `replace(a, b)`, `repeat(n)` | string baru |
| `parse::<T>()` | teks menjadi angka atau tipe lain |

```rust run
fn main() {
    let raw = "  Nasi Goreng, Mie Ayam, Sate  ";
    let menu: Vec<&str> = raw.trim().split(", ").collect();
    println!("{menu:?} {}", menu.len());
    println!("{}", menu.join(" | "));
    println!(
        "{} {:?} {:?}",
        raw.contains("Sate"),
        raw.find("Mie"),
        raw.find("Soto")
    );
    let words: Vec<&str> = "  a   b c ".split_whitespace().collect();
    println!("{words:?} {} {}", "a-b-c".replace('-', "/"), "ab".repeat(3));
}
```
```output
["Nasi Goreng", "Mie Ayam", "Sate"] 3
Nasi Goreng | Mie Ayam | Sate
true Some(15) None
["a", "b", "c"] a/b/c ababab
```

`collect()` mengumpulkan iterator menjadi koleksi; anotasi tipe `Vec<&str>` memberi tahu koleksi apa. Potongan-potongannya adalah slice `&str` yang **meminjam** dari `raw`, jadi tidak ada teks yang disalin.

## Membangun string

`format!` membangun `String` dari potongan-potongan; `push_str` dan `push` menambah ke `String` yang `mut`; `+` menggabungkan `String` dengan `&str` (menghabiskan sisi kirinya). Format specifier mengatur lebar dan perataan: `{:<8}` kiri, `{:>8}` kanan, `{:^8}` tengah, `{:08.2}` diisi nol dengan dua desimal.

```rust run
fn main() {
    let mut out = String::new();
    for i in 1..=3 {
        out.push_str(&format!("row {i};"));
    }
    out += " done";
    println!("{out}");

    let name = "tea";
    let price = 4500.5;
    println!("[{name:<8}] [{price:>10.2}] [{:^7}] [{:05}]", "mid", 42);
    let greeting = String::from("Hello, ") + name + "!";
    println!("{greeting}");
}
```
```output
row 1;row 2;row 3; done
[tea     ] [   4500.50] [  mid  ] [00042]
Hello, tea!
```

<!-- quiz -->
1. Tipe apa yang biasanya diterima fungsi untuk teks yang hanya dibacanya?
   - [ ] `String`
   - [x] `&str`
   - [ ] `Vec<char>`
   > String maupun literal bisa dipinjam sebagai &str.
2. Mengapa `"héllo"[1]` tidak terkompilasi?
   - [ ] String tidak bisa diubah
   - [x] Posisi byte bisa jatuh di tengah karakter UTF-8
   - [ ] Indeks dimulai dari 1
   > Pakai chars() atau char_indices().
3. Apa yang dihitung `"kopi☕".len()`?
   - [ ] Karakter
   - [x] Byte
   - [ ] Kata
   > chars().count() menghitung karakter.
4. Apa yang dikembalikan `format!`?
   - [ ] Tidak ada; ia mencetak
   - [x] Sebuah `String`
   - [ ] Sebuah `&str`
   > Ia println! tanpa mencetak.
<!-- /quiz -->
