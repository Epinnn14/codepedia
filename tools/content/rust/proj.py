import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('rust', 'Rust', 'rust',
  [('**`Task`** holds one task and knows how to show itself with `line()` and `json()`. The priority is a `&\'static str` taken from the `PRIORITIES` constant, so only the three known values can appear.',
    '**`Task`** menyimpan satu tugas dan tahu cara menampilkan dirinya dengan `line()` dan `json()`. Prioritasnya berupa `&\'static str` yang diambil dari konstanta `PRIORITIES`, jadi hanya tiga nilai yang dikenal yang bisa muncul.'),
   ('**`TaskList`** owns the tasks in a `BTreeMap` keyed by id: adding, finding, removing, sorting and counting. It never prints; every operation that can fail returns `Result<_, TaskError>`.',
    '**`TaskList`** memiliki tugas-tugas dalam `BTreeMap` dengan kunci id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; setiap operasi yang bisa gagal mengembalikan `Result<_, TaskError>`.'),
   ('**`run()`** turns one command into the lines to print with a `match`. It is the only place that knows the command names.',
    '**`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak dengan sebuah `match`. Hanya di sinilah nama-nama perintah dikenal.'),
   ('**`main()`** reads standard input line by line, prints each command after `>` and its result, and turns a `TaskError` into an `error:` line.',
    '**`main()`** membaca standard input baris demi baris, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `TaskError` menjadi baris `error:`.')],
  [('`println!`, the `//!` and `///` doc comments', '`println!`, komentar dokumentasi `//!` dan `///`'),
   ('the `PRIORITIES` and `HELP` constants', 'konstanta `PRIORITIES` dan `HELP`'),
   ('the rounded percentage `(100 * done + total / 2) / total`, `\\|\\|` in `find`', 'persentase yang dibulatkan `(100 * done + total / 2) / total`, `\\|\\|` di `find`'),
   ('`format!("{:>3} …")`, `strip_prefix`, `split_whitespace`, `join`', '`format!("{:>3} …")`, `strip_prefix`, `split_whitespace`, `join`'),
   ('`io::stdin().lock().lines()` in `main()`', '`io::stdin().lock().lines()` di `main()`'),
   ('the `match` in `run()`, `if let … else if let` in `add`', '`match` di `run()`, `if let … else if let` di `add`'),
   ('`for` over words, tags and input lines', '`for` atas kata, tag, dan baris masukan'),
   ('free functions `run`, `lines`, `quote` and the generic `fail`', 'fungsi bebas `run`, `lines`, `quote`, dan `fail` yang generik'),
   ('`Vec<&str>` of words, slices `&words[1..]`, `retain`', '`Vec<&str>` berisi kata, slice `&words[1..]`, `retain`'),
   ('the `BTreeMap` of tasks and of tag counts with `entry`', '`BTreeMap` berisi tugas dan hitungan tag dengan `entry`'),
   ('the structs `Task` and `TaskList` with `impl` blocks and `#[derive(Default)]`', 'struct `Task` dan `TaskList` dengan blok `impl` dan `#[derive(Default)]`'),
   ('`Display` and `Error` implemented for `TaskError`', '`Display` dan `Error` yang diimplementasikan untuk `TaskError`'),
   ('`Result`, the `?` operator and `let … else` for missing arguments', '`Result`, operator `?`, dan `let … else` untuk argumen yang tidak ada'),
   ('`use std::collections::BTreeMap` and the other `use` lines', '`use std::collections::BTreeMap` dan baris `use` lainnya'),
   ('hand-written JSON with escaping in `json()` and `quote()`', 'JSON yang ditulis tangan dengan escaping di `json()` dan `quote()`'),
   ('iterator chains with `filter`, `map`, `flat_map` and `collect`', 'rangkaian iterator dengan `filter`, `map`, `flat_map`, dan `collect`'),
   ('`sorted()` returns borrowed `&Task`s, `remove` returns the owned `Task`', '`sorted()` mengembalikan `&Task` yang dipinjam, `remove` mengembalikan `Task` yang dimiliki'),
   ('one thread: each command finishes before the next', 'satu thread: setiap perintah selesai sebelum berikutnya'),
   ('`TaskList` never prints, so it is easy to test with `#[test]`', '`TaskList` tidak pernah mencetak, sehingga mudah diuji dengan `#[test]`'),
   ('`sort_by_key` with a tuple key, `strip_prefix(…).filter(…)`', '`sort_by_key` dengan kunci tuple, `strip_prefix(…).filter(…)`')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. Each word is checked in turn: `strip_prefix` returns `Some(rest)` only when the word starts with the prefix, and `filter` or `find` then decide whether the rest is acceptable. Anything else is part of the title.',
               '`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `strip_prefix` mengembalikan `Some(sisa)` hanya ketika kata diawali prefiks itu, lalu `filter` atau `find` memutuskan apakah sisanya bisa diterima. Selain itu menjadi bagian judul.'),
        code=('''
        const PRIORITIES: [&str; 3] = ["high", "normal", "low"];

        fn split_add<'a>(words: &[&'a str]) -> (String, Vec<String>, &'static str) {
            let (mut title, mut tags, mut priority) = (Vec::new(), Vec::new(), "normal");
            for w in words {
                if let Some(tag) = w.strip_prefix('#').filter(|t| !t.is_empty()) {
                    tags.push(tag.to_lowercase());
                } else if let Some(p) = w.strip_prefix('!').and_then(|p| PRIORITIES.iter().find(|k| **k == p)) {
                    priority = p;
                } else {
                    title.push(*w);
                }
            }
            (title.join(" "), tags, priority)
        }

        fn main() {
            let a: Vec<&str> = "Buy rice #Home !high".split(' ').collect();
            let b: Vec<&str> = "Pay 100! bill #".split(' ').collect();
            println!("{:?}", split_add(&a));
            println!("{:?}", split_add(&b));
        }
        ''', '''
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
        '''),
        after=('The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. Because `p` comes from the `PRIORITIES` array, it is a `&\'static str` and can be stored without copying.',
               'Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Karena `p` berasal dari array `PRIORITAS`, ia berupa `&\'static str` dan bisa disimpan tanpa disalin.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. A tuple compares field by field, so one `sort_by_key` with `(done, rank, id)` expresses all three rules; `false` sorts before `true`.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. Tuple dibandingkan field demi field, jadi satu `sort_by_key` dengan `(done, rank, id)` mengungkapkan ketiga aturan itu; `false` terurut sebelum `true`.'),
        code=('''
        fn main() {
            // (id, done, priority rank: 0 high, 1 normal, 2 low)
            let mut tasks = vec![(1, true, 0), (2, false, 1), (4, false, 2), (5, false, 0)];
            tasks.sort_by_key(|&(id, done, rank)| (done, rank, id));
            let ids: Vec<u32> = tasks.iter().map(|t| t.0).collect();
            println!("{ids:?}");
        }
        ''', '''
        fn main() {
            // (id, selesai, peringkat prioritas: 0 high, 1 normal, 2 low)
            let mut tugas = vec![(1, true, 0), (2, false, 1), (4, false, 2), (5, false, 0)];
            tugas.sort_by_key(|&(id, selesai, peringkat)| (selesai, peringkat, id));
            let id: Vec<u32> = tugas.iter().map(|t| t.0).collect();
            println!("{id:?}");
        }
        '''))],
  [('Add a `rename <id> <new title>` command. Reuse `get_mut`, and decide whether an empty new title should be an error.',
    'Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get_mut`, dan putuskan apakah judul baru yang kosong harus menjadi error.'),
   ('Replace the `&\'static str` priority with an `enum Priority { High, Normal, Low }` deriving `PartialOrd` and `Ord`, so the sort key no longer needs `rank()` (lessons 11 and 12).',
    'Ganti prioritas `&\'static str` dengan `enum Priority { High, Normal, Low }` yang men-derive `PartialOrd` dan `Ord`, sehingga kunci pengurutan tidak lagi butuh `rank()` (pelajaran 11 dan 12).'),
   ('Save the tasks to `tasks.json` with `serde_json` after each change and load them at start; treat a missing file as an empty list (lesson 15).',
    'Simpan tugas ke `tasks.json` dengan `serde_json` setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).'),
   ('Move `Task` and `TaskList` into `src/tasks.rs`, then add a `#[cfg(test)]` module that tests adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan `Task` dan `TaskList` ke `src/tasks.rs`, lalu tambahkan modul `#[cfg(test)]` yang menguji menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
