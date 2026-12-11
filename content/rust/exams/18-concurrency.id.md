---
title: Ujian: Konkurensi dan async
---

<!-- quiz -->
1. Mengapa `Rc` tidak bisa dikirim ke thread lain?
   - [x] Penghitung referensinya tidak atomik, jadi ia bukan `Send`
   - [ ] Terlalu besar
   - [ ] Bisa, dengan bebas
   > Pakai Arc antar thread.
2. Apa yang dikembalikan `rx.recv()` setelah semua sender di-drop dan antreannya kosong?
   - [ ] Menunggu selamanya
   - [x] `Err(RecvError)`
   - [ ] `None`
   > Begitulah loop `for msg in rx` tahu kapan berhenti.
3. Apa yang diizinkan `thread::scope` tetapi tidak oleh `thread::spawn`?
   - [x] Meminjam variabel lokal tanpa `move`
   - [ ] Berjalan lebih cepat
   - [ ] Melewatkan join
   > Semua scoped thread selesai sebelum scope kembali.
<!-- /quiz -->

<!-- task -->
## Antrean pekerja

Simulasikan pekerja dengan channel. Setiap baris masukan adalah tugas `<pekerja> <angka>`. Untuk setiap baris, fungsi produsen `fn submit(tx: &Sender<(String, u64)>, …)` mengirim tugasnya. Setelah semuanya terkirim, drop sender-nya lalu biarkan konsumen menerima setiap tugas, sambil menghitung jumlah digit angkanya. Cetak `<pekerja>: <angka> -> <jumlah digit>` per tugas sesuai urutan kedatangan, lalu `jobs <n>, total <jumlah semua jumlah digit>`.

```rust starter
use std::io;
use std::sync::mpsc::{self, Sender};

fn submit(tx: &Sender<(String, u64)>, worker: &str, n: u64) {
    // tulis kodemu di sini
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let (tx, rx) = mpsc::channel::<(String, u64)>();
    for line in input.lines() {
        let (w, n) = line.split_once(' ').unwrap();
        submit(&tx, w, n.trim().parse().unwrap());
    }
    drop(tx);
    println!("{}", rx.iter().count());
}
```

```rust solution
use std::io;
use std::sync::mpsc::{self, Sender};

fn submit(tx: &Sender<(String, u64)>, worker: &str, n: u64) {
    tx.send((worker.to_string(), n)).unwrap();
}

fn digit_sum(mut n: u64) -> u64 {
    let mut s = 0;
    while n > 0 {
        s += n % 10;
        n /= 10;
    }
    s
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let (tx, rx) = mpsc::channel::<(String, u64)>();
    for line in input.lines() {
        let (w, n) = line.split_once(' ').unwrap();
        submit(&tx, w, n.trim().parse().unwrap());
    }
    drop(tx);
    let (mut jobs, mut total) = (0, 0);
    for (worker, n) in rx {
        let s = digit_sum(n);
        println!("{worker}: {n} -> {s}");
        jobs += 1;
        total += s;
    }
    println!("jobs {jobs}, total {total}");
}
```

```tests
in:
w1 123
w2 99
out:
w1: 123 -> 6
w2: 99 -> 18
jobs 2, total 24
---
in:
solo 0
out:
solo: 0 -> 0
jobs 1, total 0
---
in:
a 1000000007
b 5
a 11
out:
a: 1000000007 -> 8
b: 5 -> 5
a: 11 -> 2
jobs 3, total 15
```

<!-- explain -->
**Teori.** Channel adalah antrean: `send` memindahkan nilai ke dalamnya, dan penerima mendapat nilai sesuai urutan pengirimannya. `for (worker, n) in rx` terus menerima sampai semua `Sender` hilang, jadi `drop(tx)` itulah yang membuat loop-nya berakhir; melupakannya akan membuat program ber-thread menunggu selamanya. Dengan thread sungguhan, setiap `submit` akan berjalan di dalam `thread::spawn(move || …)` dengan `tx.clone()` miliknya sendiri.

**Praktik.** `send` mengembalikan `Result` karena penerimanya mungkin sudah tidak ada.
<!-- /task -->

<!-- task -->
## Penghitung bersama dengan lock

Sebuah web server menghitung kunjungan di `Arc<Mutex<BTreeMap<String, u32>>>`. Setiap baris masukan adalah path halaman; serahkan setiap baris ke fungsi penangan `fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str)` yang memegang clone `Arc` miliknya sendiri. Lalu cetak setiap halaman beserta jumlahnya (terurut), `distinct <n>`, dan `busiest <halaman>` (yang pertama menurut abjad bila seri), atau `no visits` untuk masukan kosong.

```rust starter
use std::collections::BTreeMap;
use std::io;
use std::sync::{Arc, Mutex};

fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str) {
    // tulis kodemu di sini
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let stats = Arc::new(Mutex::new(BTreeMap::new()));
    for line in input.lines() {
        visit(&Arc::clone(&stats), line.trim());
    }
    println!("{:?}", stats.lock().unwrap());
}
```

```rust solution
use std::collections::BTreeMap;
use std::io;
use std::sync::{Arc, Mutex};

fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str) {
    let mut map = stats.lock().unwrap();
    *map.entry(page.to_string()).or_insert(0) += 1;
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let stats = Arc::new(Mutex::new(BTreeMap::new()));
    for line in input.lines() {
        visit(&Arc::clone(&stats), line.trim());
    }
    let map = stats.lock().unwrap();
    if map.is_empty() {
        println!("no visits");
        return;
    }
    for (page, n) in map.iter() {
        println!("{page} {n}");
    }
    println!("distinct {}", map.len());
    let best = map.iter().rev().max_by_key(|(_, n)| **n).unwrap();
    println!("busiest {}", best.0);
}
```

```tests
in:
/home
/shop
/home
out:
/home 2
/shop 1
distinct 2
busiest /home
---
in:
/b
/a
out:
/a 1
/b 1
distinct 2
busiest /a
---
in:
out:
no visits
```

<!-- explain -->
**Teori.** `Mutex` hanya mengizinkan satu pemegang mengubah map pada satu waktu, dan `Arc` membagikan mutex-nya ke para penangan (thread, di server sungguhan). `lock()` mengembalikan guard; ketika guard keluar dari cakupan di akhir `visit`, lock dilepas otomatis, jadi tidak ada unlock yang bisa terlupa.

**Praktik.** Map-nya sudah terurut, jadi beriterasi terbalik lalu mengambil `max_by_key` (yang mempertahankan maksimum terakhir) memilih halaman yang pertama menurut abjad di antara yang seri.
<!-- /task -->
