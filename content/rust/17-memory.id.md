---
title: Memori, referensi, dan penyalinan
level: advanced
minutes: 35
summary: Kepemilikan dan move, tipe Copy, clone, peminjaman dengan & dan &mut, aturan satu penulis, lifetime di signature, Box, Rc dan RefCell, serta Drop.
---

## Kepemilikan

Setiap nilai di Rust punya tepat satu **pemilik**, yaitu sebuah variabel. Ketika pemiliknya keluar dari cakupan, nilainya dibebaskan: tanpa garbage collector dan tanpa `free` manual. Memberikan nilai heap seperti `String` atau `Vec` ke variabel lain, atau mengirimnya ke fungsi, **memindahkan** kepemilikan; nama lamanya tidak bisa dipakai lagi. Nilai kecil biasa (`i32`, `f64`, `bool`, `char`, tuple berisi mereka) mengimplementasikan `Copy` dan diduplikasi sebagai gantinya.

<!-- diagram: names-objects -->

```rust run
fn shout(s: String) -> String {
    s.to_uppercase()
}

fn main() {
    let a = 5;
    let b = a; // Copy: both usable
    println!("{a} {b}");

    let name = String::from("dewi");
    let moved = name; // move: `name` is no longer valid
                      // println!("{name}"); // error[E0382]: borrow of moved value
    println!("{moved}");

    let loud = shout(moved.clone()); // clone: a deep copy, both stay usable
    println!("{moved} {loud}");
    let gone = shout(moved); // moved into the function
    println!("{gone}");
}
```
```output
5 5
dewi
dewi DEWI
DEWI
```

`clone()` sengaja dibuat eksplisit: menyalin `Vec` yang besar memakan waktu dan memori, jadi Rust memintamu menuliskannya.

## Peminjaman

Sebagian besar fungsi hanya perlu melihat sebuah nilai, jadi mereka **meminjam**-nya dengan referensi: `&T` untuk membaca, `&mut T` untuk mengubah. Compiler menegakkan satu aturan: pada satu waktu kamu boleh punya **entah** sejumlah `&T` **atau** tepat satu `&mut T`. Aturan itulah yang mencegah data race dan iterator yang tidak valid sejak kompilasi.

<!-- diagram: shallow-copy -->

```rust run
fn total(items: &[u32]) -> u32 {
    items.iter().sum()
}

fn add_bonus(items: &mut Vec<u32>, bonus: u32) {
    for x in items.iter_mut() {
        *x += bonus;
    }
    items.push(bonus);
}

fn main() {
    let mut scores = vec![70, 80];
    let r1 = &scores;
    let r2 = &scores;
    println!("{} {}", total(r1), r2.len());

    add_bonus(&mut scores, 5);
    println!("{scores:?}");

    let first = &scores[0];
    // scores.push(1); // error[E0502]: cannot borrow as mutable while `first` is in use
    println!("{first}");
    scores.push(1); // fine: `first` is no longer used
    println!("{scores:?}");
}
```
```output
150 2
[75, 85, 5]
75
[75, 85, 5, 1]
```

`push` yang dikomentari akan mengalokasikan ulang vector selagi `first` masih menunjuk ke dalamnya; di C++ itu dangling pointer, di Rust itu tidak terkompilasi.

## Lifetime

Referensi tidak boleh hidup lebih lama dari nilai yang ditunjuknya. Biasanya compiler menyimpulkannya sendiri. Ketika sebuah fungsi mengembalikan referensi yang berasal dari beberapa masukan, kamu memberi nama **lifetime** `'a` untuk menyatakan dari masukan mana referensi itu berasal.

```rust run
fn longer<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() {
        a
    } else {
        b
    }
}

struct Highlight<'t> {
    text: &'t str,
}

impl<'t> Highlight<'t> {
    fn first_word(&self) -> &'t str {
        self.text.split_whitespace().next().unwrap_or("")
    }
}

fn main() {
    let city = String::from("Yogyakarta");
    let result;
    {
        let other = String::from("Solo");
        println!("{}", longer(&city, &other));
        result = longer(&city, "Bandung");
    }
    println!("{result}");
    let h = Highlight {
        text: "borrowed text here",
    };
    println!("{}", h.first_word());
}
```
```output
Yogyakarta
Yogyakarta
borrowed
```

## Box, Rc, dan RefCell

- `Box<T>` menaruh satu nilai di heap dengan satu pemilik; dibutuhkan untuk tipe rekursif dan trait object.
- `Rc<T>` mengizinkan **beberapa pemilik** untuk data yang hanya dibaca; ia menghitung referensi dan membebaskan nilainya ketika yang terakhir hilang. (`Arc` adalah versi yang aman untuk thread.)
- `RefCell<T>` memindahkan pemeriksaan pinjaman ke saat berjalan: `borrow_mut()` panic jika ada pinjaman lain yang aktif. `Rc<RefCell<T>>` adalah kombinasi "dibagi dan bisa diubah" yang lazim.

`Drop` menjalankan kode ketika sebuah nilai dibebaskan, dan begitulah file tertutup serta lock terlepas secara otomatis.

```rust run
use std::cell::RefCell;
use std::rc::Rc;

#[derive(Debug)]
enum List {
    Node(i32, Box<List>),
    End,
}

struct Noisy(&'static str);

impl Drop for Noisy {
    fn drop(&mut self) {
        println!("drop {}", self.0);
    }
}

fn main() {
    let list = List::Node(1, Box::new(List::Node(2, Box::new(List::End))));
    println!("{list:?}");

    let cart = Rc::new(RefCell::new(vec!["rice"]));
    let alias = Rc::clone(&cart);
    alias.borrow_mut().push("tea");
    println!("{:?} owners={}", cart.borrow(), Rc::strong_count(&cart));
    drop(alias);
    println!("owners={}", Rc::strong_count(&cart));

    let _a = Noisy("a");
    {
        let _b = Noisy("b");
        println!("inner scope ends");
    }
    println!("main ends");
}
```
```output
Node(1, Node(2, End))
["rice", "tea"] owners=2
owners=1
inner scope ends
drop b
main ends
drop a
```

Nilai di-drop dalam urutan terbalik dari pembuatannya di akhir cakupannya, jadi `b` lebih dulu, lalu `a` setelah `main ends`.

<!-- quiz -->
1. Setelah `let b = a;` dengan `a: String`, apakah `a` masih bisa dipakai?
   - [ ] Ya
   - [x] Tidak, kepemilikan pindah ke b
   - [ ] Hanya untuk dibaca
   > Pakai `a.clone()` atau `&a` untuk mempertahankannya.
2. Kombinasi pinjaman mana yang boleh ada bersamaan?
   - [x] Banyak `&T`, atau satu `&mut T`
   - [ ] Banyak `&mut T`
   - [ ] `&T` dan `&mut T` bersamaan
   > Aturan ini mencegah data race.
3. Apa yang dilaporkan `Rc::strong_count`?
   - [ ] Byte yang dipakai
   - [x] Berapa banyak pemilik Rc yang berbagi nilai itu
   - [ ] Jumlah pinjaman
   > Nilainya dibebaskan ketika mencapai nol.
4. Apa yang dijanjikan `'a` di `fn longer<'a>(a: &'a str, b: &'a str) -> &'a str`?
   - [x] Hasilnya tidak hidup lebih lama dari kedua masukan
   - [ ] String-nya disalin
   - [ ] Tidak ada
   > Lifetime menggambarkan, bukan memperpanjang.
<!-- /quiz -->
