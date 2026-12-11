---
title: Konkurensi dan async
level: advanced
minutes: 30
summary: Thread dengan spawn dan join, memindahkan data ke thread, channel, Arc dan Mutex, scoped thread, Send dan Sync, serta posisi async.
---

## Konkurensi tanpa rasa takut

Aturan kepemilikan dan peminjaman dari pelajaran sebelumnya juga berlaku lintas thread, sehingga data race menjadi error kompilasi, bukan bug langka di produksi. Dua marker trait membawa hal ini: sebuah tipe adalah `Send` jika bisa dipindahkan ke thread lain, dan `Sync` jika referensinya bisa dibagi antar thread. `Rc` dan `RefCell` bukan keduanya; `Arc` dan `Mutex` adalah keduanya.

Halaman ini menjalankan Rust sebagai WebAssembly di browser, yang hanya punya **satu thread**: `thread::spawn` tidak bisa berjalan di sini. Contoh yang ditandai sebagai kode untuk dibaca bisa dijalankan dengan `cargo run`; contoh yang bisa dijalankan menunjukkan channel dan lock, yang berperilaku sama di satu thread.

<!-- diagram: event-loop -->

```rust
use std::thread;

fn main() {
    let words = vec!["alpha", "beta", "gamma"];
    let mut handles = Vec::new();
    for (i, w) in words.into_iter().enumerate() {
        // `move` gives each thread its own data
        handles.push(thread::spawn(move || format!("worker {i}: {}", w.len())));
    }
    for h in handles {
        println!("{}", h.join().unwrap()); // join waits and returns the closure's value
    }
}
```

Thread selesai dalam urutan sembarang, tetapi melakukan join pada handle dalam urutan tetap membuat keluarannya bisa ditebak. Tanpa `move`, closure akan meminjam `i` dan `w`, dan compiler akan menolaknya karena thread bisa hidup lebih lama dari keduanya.

## Channel

Channel mengirim nilai dari produsen ke konsumen: `mpsc::channel()` mengembalikan `Sender` (clone untuk produsen tambahan) dan `Receiver`. Mengirim memindahkan nilainya, sehingga pengirim tidak bisa menyentuhnya lagi. Ketika semua `Sender` di-drop, loop penerima berakhir.

```rust run
use std::sync::mpsc;

fn producer(id: u32, tx: mpsc::Sender<String>) {
    for n in 1..=2 {
        tx.send(format!("job {id}.{n}")).unwrap();
    }
} // tx dropped here

fn main() {
    let (tx, rx) = mpsc::channel();
    producer(1, tx.clone());
    producer(2, tx);
    for msg in rx {
        println!("{msg}");
    }
    println!("all senders gone");

    let (tx, rx) = mpsc::channel::<i32>();
    drop(tx);
    println!("{:?}", rx.recv());
}
```
```output
job 1.1
job 1.2
job 2.1
job 2.2
all senders gone
Err(RecvError)
```

Dengan thread sungguhan, setiap pemanggilan `producer` akan berada di dalam `thread::spawn(move || producer(1, tx1))`, dan pesan dari kedua produsen bisa saling menyela.

## State bersama: Arc dan Mutex

Ketika beberapa thread harus memperbarui nilai yang sama, bungkus dengan `Mutex<T>` (satu pemegang pada satu waktu) dan bagikan mutex-nya dengan `Arc<T>` (`Rc` yang dihitung secara atomik). `lock()` mengembalikan guard; lock dilepas ketika guard di-drop, jadi kamu tidak mungkin lupa membukanya.

```rust run
use std::collections::BTreeMap;
use std::sync::{Arc, Mutex};

fn record(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str) {
    let mut map = stats.lock().unwrap();
    *map.entry(page.to_string()).or_insert(0) += 1;
} // guard dropped: lock released

fn main() {
    let stats = Arc::new(Mutex::new(BTreeMap::new()));
    let worker = Arc::clone(&stats);
    for page in ["/home", "/shop", "/home"] {
        record(&worker, page);
    }
    println!(
        "{:?} refs={}",
        stats.lock().unwrap(),
        Arc::strong_count(&stats)
    );
    let guard = stats.lock().unwrap();
    println!("{:?}", stats.try_lock().is_err());
    drop(guard);
    println!("{:?}", stats.try_lock().is_ok());
}
```
```output
{"/home": 2, "/shop": 1} refs=2
true
true
```

`try_lock` gagal selama guard masih hidup, yang menunjukkan lock sedang dipegang. Di kode ber-thread, memanggil `lock()` dua kali di thread yang sama akan menunggu selamanya (deadlock), jadi buat guard berumur pendek.

## Scoped thread dan async

`thread::scope` membuat thread bisa meminjam data lokal, karena scope menjamin semua thread selesai sebelum ia kembali. Untuk ribuan tugas jaringan yang sedang menunggu, **async** lebih cocok: `async fn` mengembalikan future, dan runtime seperti Tokio menggerakkan banyak future di beberapa thread saja. Async butuh crate eksternal, jadi di sini hanya ditampilkan sebagai kode untuk dibaca.

```rust
use std::thread;

fn main() {
    let data = vec![1, 2, 3, 4, 5, 6];
    let (left, right) = data.split_at(3);
    let (a, b) = thread::scope(|s| {
        let ha = s.spawn(|| left.iter().sum::<i32>()); // borrows `left`, no move needed
        let hb = s.spawn(|| right.iter().sum::<i32>());
        (ha.join().unwrap(), hb.join().unwrap())
    });
    println!("{a} + {b} = {}", a + b); // 6 + 15 = 21
}
```

```rust
// Cargo.toml: tokio = { version = "1", features = ["full"] }
#[tokio::main]
async fn main() {
    let (a, b) = tokio::join!(fetch("a"), fetch("b")); // both wait at the same time
    println!("{a} {b}");
}

async fn fetch(name: &str) -> String {
    tokio::time::sleep(std::time::Duration::from_millis(100)).await;
    format!("{name} done")
}
```

<!-- quiz -->
1. Mengapa `thread::spawn` biasanya butuh closure `move`?
   - [x] Thread bisa hidup lebih lama dari variabel lokal
   - [ ] Demi kecepatan
   - [ ] Tidak butuh
   > thread::scope adalah pengecualiannya.
2. Kapan `for msg in rx` berhenti?
   - [ ] Setelah satu pesan
   - [x] Ketika semua Sender sudah di-drop
   - [ ] Tidak pernah
   > Men-drop sender menutup channel.
3. Mengapa memakai `Arc` dan bukan `Rc` antar thread?
   - [x] Arc menghitung secara atomik, jadi ia Send dan Sync
   - [ ] Arc lebih cepat
   - [ ] Rc tidak bisa menyimpan vector
   > Compiler menolak Rc di spawn.
4. Kapan lock Mutex dilepas?
   - [ ] Ketika kamu memanggil unlock()
   - [x] Ketika guard yang dikembalikan lock() di-drop
   - [ ] Saat program keluar
   > Tidak ada method unlock.
<!-- /quiz -->
