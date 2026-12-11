---
title: Ujian: Map, dictionary, dan set
---

<!-- quiz -->
1. Mengapa contoh memakai `BTreeMap` saat mencetak?
   - [ ] Lebih cepat
   - [x] Kuncinya keluar terurut, sehingga output bisa ditebak
   - [ ] HashMap tidak bisa dicetak
   > Urutan HashMap tidak ditentukan.
2. Apa yang diberikan `map.entry(k).or_default()` untuk kunci baru di `BTreeMap<String, Vec<u32>>`?
   - [x] Referensi yang bisa diubah ke Vec kosong yang baru
   - [ ] None
   - [ ] Panic
   > Lalu push ke dalamnya.
3. Apa isi `a.intersection(&b)`?
   - [ ] Item di salah satu set
   - [x] Item di kedua set
   - [ ] Item hanya di a
   > union berarti "salah satu", difference berarti "hanya di a".
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca seluruh teks. Hitung kata tanpa membedakan besar kecil huruf, dengan kata berupa deretan huruf (selain huruf memisahkan kata). Cetak 3 yang paling sering sebagai `<kata> <jumlah>`, seri diputus menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.

```rust starter
use std::collections::HashMap;
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut counts: HashMap<String, usize> = HashMap::new();
    // tulis kodemu di sini
    println!("{}", counts.len());
}
```

```rust solution
use std::collections::HashMap;
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut counts: HashMap<String, usize> = HashMap::new();
    for word in input
        .split(|c: char| !c.is_alphabetic())
        .filter(|w| !w.is_empty())
    {
        *counts.entry(word.to_lowercase()).or_insert(0) += 1;
    }
    let mut top: Vec<(String, usize)> = counts.into_iter().collect();
    top.sort_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(&b.0)));
    for (word, n) in top.iter().take(3) {
        println!("{word} {n}");
    }
}
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Teori.** `split` dengan closure memecah di setiap karakter yang diterima closure itu; menyaring potongan kosong membuang celah di antara pemisah yang berurutan. `HashMap` tidak punya urutan, jadi hasilnya dipindahkan ke `Vec` lalu diurutkan berdasarkan jumlah (menurun) kemudian kata.

**Praktik.** `take(3)` mencetak paling banyak tiga, dan lebih sedikit ketika list-nya lebih pendek.
<!-- /task -->

<!-- task -->
## Irisan kelas

Baris pertama mendaftar siswa di kelas A, baris kedua di kelas B (nama dipisah spasi; sebuah baris boleh kosong, nama boleh berulang). Cetak tiga baris: `both: …`, `only A: …`, `only B: …`, masing-masing berisi nama terurut yang dipisah koma dan spasi, atau `-` ketika kosong.

```rust starter
use std::collections::BTreeSet;
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let a: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    let b: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    // tulis kodemu di sini
    println!("{} {}", a.len(), b.len());
}
```

```rust solution
use std::collections::BTreeSet;
use std::io;

fn show<'a>(items: impl Iterator<Item = &'a &'a str>) -> String {
    let list: Vec<&str> = items.copied().collect();
    if list.is_empty() {
        "-".to_string()
    } else {
        list.join(", ")
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let a: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    let b: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
    println!("both: {}", show(a.intersection(&b)));
    println!("only A: {}", show(a.difference(&b)));
    println!("only B: {}", show(b.difference(&a)));
}
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Teori.** Meng-collect ke `BTreeSet` membuang pengulangan dan menjaga nama tetap terurut, jadi operasi himpunan keluar berurutan tanpa pengurutan tambahan. `intersection` dan `difference` mengembalikan iterator berisi referensi ke dalam set-nya.

**Praktik.** `unwrap_or("")` memperlakukan baris yang tidak ada sebagai kosong, dan satu fungsi bantu memformat ketiga jawaban, termasuk kasus `-`.
<!-- /task -->
