---
title: Catatan Tugas dalam Rust
level: intermediate
minutes: 20
summary: Program daftar tugas lengkap yang memakai sebagian besar isi dua puluh pelajaran, dengan peta dari setiap bagian kode kembali ke pelajarannya.
---

## Apa yang dilakukan program ini

Catatan Tugas adalah daftar tugas yang kamu kendalikan dengan perintah yang diketik. Program membaca satu perintah per baris, mencetak hasilnya, dan menyimpan tugas di memori. Program yang sama ada di setiap bahasa di situs ini, dengan perintah yang sama, sehingga kamu bisa membandingkan cara tiap bahasa memecahkan masalah yang sama.

Perintahnya berbahasa Inggris, seperti kebanyakan program sungguhan:

| Perintah | Fungsinya |
| --- | --- |
| `add Beli beras #rumah !high` | menambah tugas; kata yang diawali `#` adalah tag, `!high` atau `!low` mengatur prioritas |
| `list` atau `list #rumah` | menampilkan tugas, yang belum selesai lebih dulu, lalu menurut prioritas |
| `done 1`, `undo 1` | menandai tugas selesai atau belum selesai |
| `remove 1` | menghapus tugas |
| `find beras` | mencari di judul dan tag |
| `stats` | menghitung tugas menurut status dan tag |
| `export` | mencetak setiap tugas sebagai satu baris JSON |
| `help` | menampilkan daftar perintah |

Baris yang diawali `//` diabaikan, jadi kamu bisa menaruh catatan di input. Kesalahan seperti `done 9` atau perintah yang tidak dikenal mencetak baris `error:` dan program tetap berjalan.

## Cara program disusun

Program dipecah sehingga setiap bagian punya satu tugas:

1. **`Task`** menyimpan satu tugas dan tahu cara menampilkan dirinya dengan `line()` dan `json()`. Prioritasnya berupa `&'static str` yang diambil dari konstanta `PRIORITIES`, jadi hanya tiga nilai yang dikenal yang bisa muncul.
2. **`TaskList`** memiliki tugas-tugas dalam `BTreeMap` dengan kunci id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; setiap operasi yang bisa gagal mengembalikan `Result<_, TaskError>`.
3. **`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak dengan sebuah `match`. Hanya di sinilah nama-nama perintah dikenal.
4. **`main()`** membaca standard input baris demi baris, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `TaskError` menjadi baris `error:`.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `println!`, komentar dokumentasi `//!` dan `///` | [Pengenalan dan program pertama](#/rust/intro) |
| konstanta `PRIORITIES` dan `HELP` | [Variabel, nilai, dan tipe](#/rust/variables) |
| persentase yang dibulatkan `(100 * done + total / 2) / total`, `\|\|` di `find` | [Operator dan ekspresi](#/rust/operators) |
| `format!("{:>3} …")`, `strip_prefix`, `split_whitespace`, `join` | [String dan teks](#/rust/strings) |
| `io::stdin().lock().lines()` di `main()` | [Input dan output](#/rust/input-output) |
| `match` di `run()`, `if let … else if let` di `add` | [Percabangan](#/rust/conditionals) |
| `for` atas kata, tag, dan baris masukan | [Perulangan](#/rust/loops) |
| fungsi bebas `run`, `lines`, `quote`, dan `fail` yang generik | [Fungsi](#/rust/functions) |
| `Vec<&str>` berisi kata, slice `&words[1..]`, `retain` | [List, array, dan tuple](#/rust/collections) |
| `BTreeMap` berisi tugas dan hitungan tag dengan `entry` | [Map, dictionary, dan set](#/rust/maps-sets) |
| struct `Task` dan `TaskList` dengan blok `impl` dan `#[derive(Default)]` | [Class, struct, dan objek](#/rust/oop) |
| `Display` dan `Error` yang diimplementasikan untuk `TaskError` | [Interface dan generic](#/rust/interfaces) |
| `Result`, operator `?`, dan `let … else` untuk argumen yang tidak ada | [Error dan exception](#/rust/errors) |
| `use std::collections::BTreeMap` dan baris `use` lainnya | [Modul dan paket](#/rust/modules) |
| JSON yang ditulis tangan dengan escaping di `json()` dan `quote()` | [File dan format data](#/rust/files) |
| rangkaian iterator dengan `filter`, `map`, `flat_map`, dan `collect` | [Pemrograman fungsional](#/rust/functional) |
| `sorted()` mengembalikan `&Task` yang dipinjam, `remove` mengembalikan `Task` yang dimiliki | [Memori, referensi, dan penyalinan](#/rust/memory) |
| satu thread: setiap perintah selesai sebelum berikutnya | [Konkurensi dan async](#/rust/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji dengan `#[test]` | [Testing dan debugging](#/rust/testing) |
| `sort_by_key` dengan kunci tuple, `strip_prefix(…).filter(…)` | [Idiom dan gaya](#/rust/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `strip_prefix` mengembalikan `Some(sisa)` hanya ketika kata diawali prefiks itu, lalu `filter` atau `find` memutuskan apakah sisanya bisa diterima. Selain itu menjadi bagian judul.

```rust run
const PRIORITAS: [&str; 3] = ["high", "normal", "low"];

fn pisah_add<'a>(kata_kata: &[&'a str]) -> (String, Vec<String>, &'static str) {
    let (mut judul, mut tag, mut prioritas) = (Vec::new(), Vec::new(), "normal");
    for k in kata_kata {
        if let Some(t) = k.strip_prefix('#').filter(|t| !t.is_empty()) {
            tag.push(t.to_lowercase());
        } else if let Some(p) = k.strip_prefix('!').and_then(|p| PRIORITAS.iter().find(|x| **x == p)) {
            prioritas = p;
        } else {
            judul.push(*k);
        }
    }
    (judul.join(" "), tag, prioritas)
}

fn main() {
    let a: Vec<&str> = "Beli beras #Rumah !high".split(' ').collect();
    let b: Vec<&str> = "Bayar 100! tagihan #".split(' ').collect();
    println!("{:?}", pisah_add(&a));
    println!("{:?}", pisah_add(&b));
}
```
```output
("Beli beras", ["rumah"], "high")
("Bayar 100! tagihan #", [], "normal")
```

Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Karena `p` berasal dari array `PRIORITAS`, ia berupa `&'static str` dan bisa disimpan tanpa disalin.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. Tuple dibandingkan field demi field, jadi satu `sort_by_key` dengan `(done, rank, id)` mengungkapkan ketiga aturan itu; `false` terurut sebelum `true`.

```rust run
fn main() {
    // (id, selesai, peringkat prioritas: 0 high, 1 normal, 2 low)
    let mut tugas = vec![(1, true, 0), (2, false, 1), (4, false, 2), (5, false, 0)];
    tugas.sort_by_key(|&(id, selesai, peringkat)| (selesai, peringkat, id));
    let id: Vec<u32> = tugas.iter().map(|t| t.0).collect();
    println!("{id:?}");
}
```
```output
[5, 2, 4, 1]
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get_mut`, dan putuskan apakah judul baru yang kosong harus menjadi error.
2. Ganti prioritas `&'static str` dengan `enum Priority { High, Normal, Low }` yang men-derive `PartialOrd` dan `Ord`, sehingga kunci pengurutan tidak lagi butuh `rank()` (pelajaran 11 dan 12).
3. Simpan tugas ke `tasks.json` dengan `serde_json` setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).
4. Pindahkan `Task` dan `TaskList` ke `src/tasks.rs`, lalu tambahkan modul `#[cfg(test)]` yang menguji menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
