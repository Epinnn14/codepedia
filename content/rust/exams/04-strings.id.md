---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Apa beda `String` dan `&str`?
   - [x] `String` memiliki teks yang bisa bertambah; `&str` meminjam teks
   - [ ] Tidak ada
   - [ ] `&str` bisa diubah
   > Fungsi biasanya menerima `&str`.
2. Mengapa `s[0]` tidak diizinkan pada String?
   - [x] String adalah UTF-8, jadi indeks byte bisa memotong karakter
   - [ ] String tidak bisa diubah
   - [ ] Itu diizinkan
   > Pakai `chars().nth(0)` sebagai gantinya.
3. Apa yang dikembalikan `"a,b,,c".split(',').count()`?
   - [ ] 3
   - [x] 4
   - [ ] 5
   > Potongan kosong di antara pemisah tetap dihitung.
<!-- /quiz -->

<!-- task -->
## Inisial dan huruf kapital

Baca nama lengkap (kata dipisahkan satu spasi atau lebih). Cetak nama dalam title case (huruf pertama setiap kata kapital, sisanya kecil) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let words: Vec<&str> = input.split_whitespace().collect();
    // tulis kodemu di sini
    println!("{}", words.len());
}
```

```rust solution
use std::io;

fn title(word: &str) -> String {
    let mut chars = word.chars();
    match chars.next() {
        Some(first) => first.to_uppercase().collect::<String>() + &chars.as_str().to_lowercase(),
        None => String::new(),
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let words: Vec<&str> = input.split_whitespace().collect();
    let titled: Vec<String> = words.iter().map(|w| title(w)).collect();
    println!("{}", titled.join(" "));
    let initials: String = titled
        .iter()
        .map(|w| format!("{}.", w.chars().next().unwrap()))
        .collect();
    println!("{initials}");
}
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
élise
out:
Élise
É.
```

<!-- explain -->
**Teori.** `split_whitespace` mengabaikan deretan spasi dan newline di akhir. `char::to_uppercase` mengembalikan iterator karena sebagian karakter menjadi beberapa karakter (`ß` menjadi `SS`), jadi di-collect ke `String`. `chars.as_str()` memberi sisa kata setelah karakter pertama.

**Praktik.** Meng-collect iterator berisi `String` ke dalam `String` akan menyambungnya.
<!-- /task -->

<!-- task -->
## Cek palindrom

Setiap baris adalah sebuah frasa. Abaikan semua kecuali huruf dan angka, dan abaikan besar kecil huruf. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        // tulis kodemu di sini
        println!("{line}");
    }
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let clean: Vec<char> = line
            .chars()
            .filter(|c| c.is_alphanumeric())
            .flat_map(|c| c.to_lowercase())
            .collect();
        let same = clean.iter().eq(clean.iter().rev());
        println!("{}", if same { "yes" } else { "no" });
    }
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Teori.** Membandingkan karakter, bukan byte, menjaga huruf non-ASCII tetap utuh. `is_alphanumeric` mempertahankan huruf dan angka dari aksara apa pun. `iter().eq(iter().rev())` membandingkan dua iterator elemen demi elemen tanpa membuat salinan terbalik.

**Praktik.** `flat_map(|c| c.to_lowercase())` meratakan iterator yang dihasilkan setiap karakter.
<!-- /task -->
