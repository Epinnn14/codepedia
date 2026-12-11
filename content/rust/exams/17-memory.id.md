---
title: Ujian: Memori, referensi, dan penyalinan
---

<!-- quiz -->
1. Apa yang terjadi pada `String` yang dikirim sebagai nilai ke sebuah fungsi?
   - [ ] Disalin
   - [x] Kepemilikannya pindah ke fungsi
   - [ ] Dipinjam
   > Kirim `&s` untuk meminjamkannya.
2. Tipe mana yang disalin alih-alih dipindahkan?
   - [x] Tipe yang mengimplementasikan `Copy`, seperti bilangan bulat dan bool
   - [ ] Semua tipe
   - [ ] Vec dan String
   > Tipe yang memiliki data heap dipindahkan.
3. Apa yang dilakukan `RefCell::borrow_mut` jika ada pinjaman lain yang aktif?
   - [ ] Menunggu
   - [x] Panic saat berjalan
   - [ ] Mengembalikan salinan
   > RefCell memeriksa pinjaman saat berjalan.
<!-- /quiz -->

<!-- task -->
## Pinjam, jangan pindahkan

Implementasikan `fn longest<'a>(words: &'a [String]) -> Option<&'a str>` (yang terpanjang pertama bila seri) dan `fn shout_all(words: &mut Vec<String>)` yang mengubah setiap kata menjadi huruf kapital di tempat. Baca kata dari masukan, cetak yang terpanjang (atau `none`), panggil `shout_all`, lalu cetak kata-katanya digabung spasi dan terakhir jumlah kata. Vector-nya tidak boleh di-clone.

```rust starter
use std::io;

fn longest<'a>(words: &'a [String]) -> Option<&'a str> {
    // tulis kodemu di sini
    None
}

fn shout_all(words: &mut Vec<String>) {}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut words: Vec<String> = input.split_whitespace().map(String::from).collect();
    println!("{:?}", longest(&words));
    shout_all(&mut words);
    println!("{}", words.len());
}
```

```rust solution
use std::io;

fn longest<'a>(words: &'a [String]) -> Option<&'a str> {
    let mut best: Option<&'a str> = None;
    for w in words {
        if best.map_or(true, |b| w.chars().count() > b.chars().count()) {
            best = Some(w);
        }
    }
    best
}

fn shout_all(words: &mut Vec<String>) {
    for w in words.iter_mut() {
        *w = w.to_uppercase();
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut words: Vec<String> = input.split_whitespace().map(String::from).collect();
    match longest(&words) {
        Some(w) => println!("{w}"),
        None => println!("none"),
    }
    shout_all(&mut words);
    println!("{}", words.join(" "));
    println!("{}", words.len());
}
```

```tests
in:
nasi goreng spesial
out:
spesial
NASI GORENG SPESIAL
3
---
in:
ab cd
ef
out:
ab
AB CD EF
3
---
in:
out:
none

0
```

<!-- explain -->
**Teori.** `longest` hanya membaca, jadi ia meminjam `&[String]`; lifetime `'a` menyatakan bahwa `&str` yang dikembalikan menunjuk ke dalam slice itu. Pinjamannya berakhir setelah `match` memakainya, itulah sebabnya `shout_all(&mut words)` diizinkan sesudahnya: pinjaman bersama dan pinjaman mutable tidak pernah tumpang tindih. `iter_mut` memberi `&mut String`, dan `*w = …` mengganti setiap nilai di tempat.

**Praktik.** Memakai `>` (bukan `>=`) mempertahankan kata pertama bila seri.
<!-- /task -->

<!-- task -->
## Playlist bersama

Dua pengguna berbagi satu playlist melalui `Rc<RefCell<Vec<String>>>`. Setiap baris masukan berupa `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show`, dengan user `a` atau `b`; setiap pengguna memegang clone `Rc` miliknya sendiri. `remove` menghapus kecocokan pertama atau mencetak `not found`. `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Di akhir cetak `owners <n>` dengan strong count-nya.

```rust starter
use std::cell::RefCell;
use std::io;
use std::rc::Rc;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let playlist = Rc::new(RefCell::new(Vec::<String>::new()));
    // tulis kodemu di sini
    println!("owners {}", Rc::strong_count(&playlist));
}
```

```rust solution
use std::cell::RefCell;
use std::io;
use std::rc::Rc;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let playlist = Rc::new(RefCell::new(Vec::<String>::new()));
    let a = Rc::clone(&playlist);
    let b = Rc::clone(&playlist);
    for line in input.lines() {
        let mut parts = line.splitn(3, ' ');
        let user = parts.next().unwrap();
        let cmd = parts.next().unwrap_or("");
        let song = parts.next().unwrap_or("").to_string();
        let list = if user == "a" { &a } else { &b };
        match cmd {
            "add" => list.borrow_mut().push(song),
            "remove" => {
                let mut songs = list.borrow_mut();
                match songs.iter().position(|s| *s == song) {
                    Some(i) => {
                        songs.remove(i);
                    }
                    None => println!("not found"),
                }
            }
            _ => {
                let songs = list.borrow();
                if songs.is_empty() {
                    println!("{user}: empty");
                } else {
                    println!("{user}: {}", songs.join(", "));
                }
            }
        }
    }
    println!("owners {}", Rc::strong_count(&playlist));
}
```

```tests
in:
a add Bengawan Solo
b add Rayuan Pulau Kelapa
a show
out:
a: Bengawan Solo, Rayuan Pulau Kelapa
owners 3
---
in:
b show
a remove X
out:
b: empty
not found
owners 3
---
in:
a add x
b remove x
a show
b add y
b add y
a remove y
b show
out:
a: empty
b: y
owners 3
```

<!-- explain -->
**Teori.** `Rc` memberi beberapa pemilik untuk vector yang sama, dan `Rc::strong_count` menghitungnya: yang asli ditambah dua clone menjadi 3. `Rc` saja hanya mengizinkan membaca, jadi `RefCell` menambahkan kemampuan mengubah dengan pemeriksaan pinjaman saat berjalan. Setiap guard `borrow_mut()` di-drop di akhir cabangnya, sehingga perintah berikutnya bisa meminjam lagi.

**Praktik.** `splitn(3, ' ')` mempertahankan spasi di dalam judul lagu.
<!-- /task -->
