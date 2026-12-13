import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from rsutil import RS
L = 'rust'

lesson(L, 'memory', ('Memory, references and copying', 'Memori, referensi, dan penyalinan'),
  ('Ownership and moves, Copy types, clone, borrowing with & and &mut, the one-writer rule, lifetimes in signatures, Box, Rc and RefCell, and Drop.',
   'Kepemilikan dan move, tipe Copy, clone, peminjaman dengan & dan &mut, aturan satu penulis, lifetime di signature, Box, Rc dan RefCell, serta Drop.'),
  35, [
  M('''
  ## Ownership

  Every value in Rust has exactly one **owner**, a variable. When the owner goes out of scope, the value is freed: no garbage collector and no manual `free`. Assigning a heap value such as a `String` or `Vec` to another variable, or passing it to a function, **moves** ownership; the old name can no longer be used. Small plain values (`i32`, `f64`, `bool`, `char`, tuples of them) implement `Copy` and are duplicated instead.
  ''', '''
  ## Kepemilikan

  Setiap nilai di Rust punya tepat satu **pemilik**, yaitu sebuah variabel. Ketika pemiliknya keluar dari cakupan, nilainya dibebaskan: tanpa garbage collector dan tanpa `free` manual. Memberikan nilai heap seperti `String` atau `Vec` ke variabel lain, atau mengirimnya ke fungsi, **memindahkan** kepemilikan; nama lamanya tidak bisa dipakai lagi. Nilai kecil biasa (`i32`, `f64`, `bool`, `char`, tuple berisi mereka) mengimplementasikan `Copy` dan diduplikasi sebagai gantinya.
  '''),
  D('names-objects'),
  R(RS('''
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
  ''')),
  M('''
  `clone()` is explicit on purpose: copying a large `Vec` costs time and memory, so Rust makes you write it.

  ## Borrowing

  Most functions only need to look at a value, so they **borrow** it with a reference: `&T` to read, `&mut T` to change. The compiler enforces one rule: at any moment you can have **either** any number of `&T` **or** exactly one `&mut T`. That rule is what rules out data races and iterator invalidation at compile time.
  ''', '''
  `clone()` sengaja dibuat eksplisit: menyalin `Vec` yang besar memakan waktu dan memori, jadi Rust memintamu menuliskannya.

  ## Peminjaman

  Sebagian besar fungsi hanya perlu melihat sebuah nilai, jadi mereka **meminjam**-nya dengan referensi: `&T` untuk membaca, `&mut T` untuk mengubah. Compiler menegakkan satu aturan: pada satu waktu kamu boleh punya **entah** sejumlah `&T` **atau** tepat satu `&mut T`. Aturan itulah yang mencegah data race dan iterator yang tidak valid sejak kompilasi.
  '''),
  D('shallow-copy'),
  R(RS('''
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
  ''')),
  M('''
  The commented `push` would reallocate the vector while `first` still points into it; in C++ that is a dangling pointer, in Rust it does not compile.

  ## Lifetimes

  A reference must never outlive the value it points to. Usually the compiler works this out alone. When a function returns a reference derived from several inputs, you name a **lifetime** `'a` to say which input it comes from.
  ''', '''
  `push` yang dikomentari akan mengalokasikan ulang vector selagi `first` masih menunjuk ke dalamnya; di C++ itu dangling pointer, di Rust itu tidak terkompilasi.

  ## Lifetime

  Referensi tidak boleh hidup lebih lama dari nilai yang ditunjuknya. Biasanya compiler menyimpulkannya sendiri. Ketika sebuah fungsi mengembalikan referensi yang berasal dari beberapa masukan, kamu memberi nama **lifetime** `'a` untuk menyatakan dari masukan mana referensi itu berasal.
  '''),
  R(RS('''
  fn longer<'a>(a: &'a str, b: &'a str) -> &'a str {
      if a.len() >= b.len() { a } else { b }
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
      let h = Highlight { text: "borrowed text here" };
      println!("{}", h.first_word());
  }
  ''')),
  M('''
  ## Box, Rc and RefCell

  - `Box<T>` puts one value on the heap with a single owner; needed for recursive types and trait objects.
  - `Rc<T>` allows **several owners** of read-only data; it counts references and frees the value when the last one goes. (`Arc` is the thread-safe version.)
  - `RefCell<T>` moves the borrow check to run time: `borrow_mut()` panics if another borrow is active. `Rc<RefCell<T>>` is the usual "shared and mutable" combination.

  `Drop` runs code when a value is freed, which is how files close and locks release automatically.
  ''', '''
  ## Box, Rc, dan RefCell

  - `Box<T>` menaruh satu nilai di heap dengan satu pemilik; dibutuhkan untuk tipe rekursif dan trait object.
  - `Rc<T>` mengizinkan **beberapa pemilik** untuk data yang hanya dibaca; ia menghitung referensi dan membebaskan nilainya ketika yang terakhir hilang. (`Arc` adalah versi yang aman untuk thread.)
  - `RefCell<T>` memindahkan pemeriksaan pinjaman ke saat berjalan: `borrow_mut()` panic jika ada pinjaman lain yang aktif. `Rc<RefCell<T>>` adalah kombinasi "dibagi dan bisa diubah" yang lazim.

  `Drop` menjalankan kode ketika sebuah nilai dibebaskan, dan begitulah file tertutup serta lock terlepas secara otomatis.
  '''),
  R(RS('''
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
  ''')),
  M('''
  Values are dropped in reverse order of creation at the end of their scope, so `b` goes first, then `a` after `main ends`.
  ''', '''
  Nilai di-drop dalam urutan terbalik dari pembuatannya di akhir cakupannya, jadi `b` lebih dulu, lalu `a` setelah `main ends`.
  '''),
], [
  Q(('After `let b = a;` with `a: String`, can you still use `a`?', 'Setelah `let b = a;` dengan `a: String`, apakah `a` masih bisa dipakai?'),
    [('Yes', 'Ya'), ('No, ownership moved to b', 'Tidak, kepemilikan pindah ke b'), ('Only to read', 'Hanya untuk dibaca')], 1,
    ('Use `a.clone()` or `&a` to keep it.', 'Pakai `a.clone()` atau `&a` untuk mempertahankannya.')),
  Q(('Which combination of borrows is allowed at the same time?', 'Kombinasi pinjaman mana yang boleh ada bersamaan?'),
    [('Many `&T`, or one `&mut T`', 'Banyak `&T`, atau satu `&mut T`'), ('Many `&mut T`', 'Banyak `&mut T`'), ('`&T` and `&mut T` together', '`&T` dan `&mut T` bersamaan')], 0,
    ('This rule prevents data races.', 'Aturan ini mencegah data race.')),
  Q(('What does `Rc::strong_count` report?', 'Apa yang dilaporkan `Rc::strong_count`?'),
    [('Bytes used', 'Byte yang dipakai'), ('How many Rc owners share the value', 'Berapa banyak pemilik Rc yang berbagi nilai itu'), ('Number of borrows', 'Jumlah pinjaman')], 1,
    ('The value is freed when it reaches zero.', 'Nilainya dibebaskan ketika mencapai nol.')),
  Q(("What does `'a` in `fn longer<'a>(a: &'a str, b: &'a str) -> &'a str` promise?", "Apa yang dijanjikan `'a` di `fn longer<'a>(a: &'a str, b: &'a str) -> &'a str`?"),
    [('The result lives no longer than both inputs', 'Hasilnya tidak hidup lebih lama dari kedua masukan'), ('The strings are copied', 'String-nya disalin'), ('Nothing', 'Tidak ada')], 0,
    ('Lifetimes describe, they do not extend.', 'Lifetime menggambarkan, bukan memperpanjang.')),
])

lesson(L, 'concurrency', ('Concurrency and async', 'Konkurensi dan async'),
  ('Threads with spawn and join, moving data into threads, channels, Arc and Mutex, scoped threads, Send and Sync, and where async fits.',
   'Thread dengan spawn dan join, memindahkan data ke thread, channel, Arc dan Mutex, scoped thread, Send dan Sync, serta posisi async.'),
  30, [
  M('''
  ## Fearless concurrency

  The ownership and borrowing rules from the previous lesson also apply across threads, so a data race is a compile error rather than a rare bug in production. Two marker traits carry this: a type is `Send` if it can move to another thread, and `Sync` if references to it can be shared between threads. `Rc` and `RefCell` are neither; `Arc` and `Mutex` are.

  This page runs Rust as WebAssembly in the browser, which has **one thread**: `thread::spawn` cannot run here. The examples marked as code to read work with `cargo run`; the runnable ones show channels and locks, which behave the same on one thread.
  ''', '''
  ## Konkurensi tanpa rasa takut

  Aturan kepemilikan dan peminjaman dari pelajaran sebelumnya juga berlaku lintas thread, sehingga data race menjadi error kompilasi, bukan bug langka di produksi. Dua marker trait membawa hal ini: sebuah tipe adalah `Send` jika bisa dipindahkan ke thread lain, dan `Sync` jika referensinya bisa dibagi antar thread. `Rc` dan `RefCell` bukan keduanya; `Arc` dan `Mutex` adalah keduanya.

  Halaman ini menjalankan Rust sebagai WebAssembly di browser, yang hanya punya **satu thread**: `thread::spawn` tidak bisa berjalan di sini. Contoh yang ditandai sebagai kode untuk dibaca bisa dijalankan dengan `cargo run`; contoh yang bisa dijalankan menunjukkan channel dan lock, yang berperilaku sama di satu thread.
  '''),
  D('event-loop'),
  S(RS('''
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
  ''')),
  M('''
  Threads finish in any order, but joining the handles in a fixed order makes the output predictable. Without `move`, the closure would borrow `i` and `w`, and the compiler would reject it because the thread could outlive them.

  ## Channels

  A channel passes values from producers to a consumer: `mpsc::channel()` returns a `Sender` (clone it for more producers) and a `Receiver`. Sending moves the value, so the sender cannot touch it afterwards. When every `Sender` is dropped, the receiver's loop ends.
  ''', '''
  Thread selesai dalam urutan sembarang, tetapi melakukan join pada handle dalam urutan tetap membuat keluarannya bisa ditebak. Tanpa `move`, closure akan meminjam `i` dan `w`, dan compiler akan menolaknya karena thread bisa hidup lebih lama dari keduanya.

  ## Channel

  Channel mengirim nilai dari produsen ke konsumen: `mpsc::channel()` mengembalikan `Sender` (clone untuk produsen tambahan) dan `Receiver`. Mengirim memindahkan nilainya, sehingga pengirim tidak bisa menyentuhnya lagi. Ketika semua `Sender` di-drop, loop penerima berakhir.
  '''),
  R(RS('''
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
  ''')),
  M('''
  With real threads, each `producer` call would be inside `thread::spawn(move || producer(1, tx1))`, and the messages from the two producers could interleave.

  ## Shared state: Arc and Mutex

  When several threads must update the same value, wrap it in `Mutex<T>` (one holder at a time) and share the mutex with `Arc<T>` (an atomically counted `Rc`). `lock()` returns a guard; the lock is released when the guard is dropped, so you cannot forget to unlock.
  ''', '''
  Dengan thread sungguhan, setiap pemanggilan `producer` akan berada di dalam `thread::spawn(move || producer(1, tx1))`, dan pesan dari kedua produsen bisa saling menyela.

  ## State bersama: Arc dan Mutex

  Ketika beberapa thread harus memperbarui nilai yang sama, bungkus dengan `Mutex<T>` (satu pemegang pada satu waktu) dan bagikan mutex-nya dengan `Arc<T>` (`Rc` yang dihitung secara atomik). `lock()` mengembalikan guard; lock dilepas ketika guard di-drop, jadi kamu tidak mungkin lupa membukanya.
  '''),
  R(RS('''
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
      println!("{:?} refs={}", stats.lock().unwrap(), Arc::strong_count(&stats));
      let guard = stats.lock().unwrap();
      println!("{:?}", stats.try_lock().is_err());
      drop(guard);
      println!("{:?}", stats.try_lock().is_ok());
  }
  ''')),
  M('''
  `try_lock` fails while the guard is alive, which shows the lock is held. In threaded code, calling `lock()` twice on the same thread would block forever (a deadlock), so keep guards short-lived.

  ## Scoped threads and async

  `thread::scope` lets threads borrow local data, because the scope guarantees they all finish before it returns. For thousands of waiting network tasks, **async** is the better fit: `async fn` returns a future, and a runtime such as Tokio drives many futures on a few threads. Async needs an external crate, so it is shown here only as code to read.
  ''', '''
  `try_lock` gagal selama guard masih hidup, yang menunjukkan lock sedang dipegang. Di kode ber-thread, memanggil `lock()` dua kali di thread yang sama akan menunggu selamanya (deadlock), jadi buat guard berumur pendek.

  ## Scoped thread dan async

  `thread::scope` membuat thread bisa meminjam data lokal, karena scope menjamin semua thread selesai sebelum ia kembali. Untuk ribuan tugas jaringan yang sedang menunggu, **async** lebih cocok: `async fn` mengembalikan future, dan runtime seperti Tokio menggerakkan banyak future di beberapa thread saja. Async butuh crate eksternal, jadi di sini hanya ditampilkan sebagai kode untuk dibaca.
  '''),
  S(RS('''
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
  ''')),
  S('''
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
  '''),
], [
  Q(('Why does `thread::spawn` usually need a `move` closure?', 'Mengapa `thread::spawn` biasanya butuh closure `move`?'),
    [('The thread may outlive the local variables', 'Thread bisa hidup lebih lama dari variabel lokal'), ('For speed', 'Demi kecepatan'), ('It does not', 'Tidak butuh')], 0,
    ('thread::scope is the exception.', 'thread::scope adalah pengecualiannya.')),
  Q(('When does `for msg in rx` stop?', 'Kapan `for msg in rx` berhenti?'),
    [('After one message', 'Setelah satu pesan'), ('When every Sender has been dropped', 'Ketika semua Sender sudah di-drop'), ('Never', 'Tidak pernah')], 1,
    ('Dropping senders closes the channel.', 'Men-drop sender menutup channel.')),
  Q(('Why use `Arc` instead of `Rc` between threads?', 'Mengapa memakai `Arc` dan bukan `Rc` antar thread?'),
    [('Arc counts atomically, so it is Send and Sync', 'Arc menghitung secara atomik, jadi ia Send dan Sync'), ('Arc is faster', 'Arc lebih cepat'), ('Rc cannot hold vectors', 'Rc tidak bisa menyimpan vector')], 0,
    ('The compiler rejects Rc in spawn.', 'Compiler menolak Rc di spawn.')),
  Q(('When is a Mutex lock released?', 'Kapan lock Mutex dilepas?'),
    [('When you call unlock()', 'Ketika kamu memanggil unlock()'), ('When the guard returned by lock() is dropped', 'Ketika guard yang dikembalikan lock() di-drop'), ('At program exit', 'Saat program keluar')], 1,
    ('There is no unlock method.', 'Tidak ada method unlock.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('Unit tests with #[test] and cargo test, assert!, assert_eq! and assert_ne!, tests that return Result, should_panic, debugging with dbg! and {:#?}, and reading compiler errors.',
   'Unit test dengan #[test] dan cargo test, assert!, assert_eq!, dan assert_ne!, test yang mengembalikan Result, should_panic, debugging dengan dbg! dan {:#?}, serta membaca error compiler.'),
  25, [
  M('''
  ## Tests live next to the code

  Rust's test runner is built into Cargo. A test is a function marked `#[test]`, usually inside a `#[cfg(test)] mod tests` block at the bottom of the same file; `cfg(test)` means the block is compiled only for `cargo test`. Because the module is a child, tests can reach private functions with `use super::*;`.
  ''', '''
  ## Tes tinggal di samping kodenya

  Test runner Rust sudah ada di dalam Cargo. Sebuah tes adalah fungsi bertanda `#[test]`, biasanya di dalam blok `#[cfg(test)] mod tests` di bagian bawah file yang sama; `cfg(test)` berarti blok itu hanya dikompilasi untuk `cargo test`. Karena modul itu adalah anak, tes bisa menjangkau fungsi privat dengan `use super::*;`.
  '''),
  S(RS('''
  pub fn discount(price: u64, percent: u64) -> u64 {
      price - price * percent / 100
  }

  #[cfg(test)]
  mod tests {
      use super::*;

      #[test]
      fn ten_percent() {
          assert_eq!(discount(50_000, 10), 45_000);
      }

      #[test]
      fn zero_percent_keeps_price() {
          assert_eq!(discount(1_000, 0), 1_000, "no discount should change nothing");
      }

      #[test]
      #[should_panic(expected = "subtract with overflow")]
      fn over_one_hundred_panics() {
          discount(100, 150);
      }
  }
  ''')),
  S('''
  $ cargo test
  running 3 tests
  test tests::ten_percent ... ok
  test tests::zero_percent_keeps_price ... ok
  test tests::over_one_hundred_panics - should panic ... ok

  test result: ok. 3 passed; 0 failed; 0 ignored
  ''', 'text'),
  M('''
  `assert_eq!(left, right)` prints both values when they differ, which is why it beats `assert!(a == b)`. An optional extra argument adds a message. `cargo test discount` runs only tests whose name contains "discount".

  ## Tests that return Result

  A test may return `Result<(), E>`; returning `Err` fails it. Then `?` works inside the test, which keeps parsing-heavy tests short. The browser runner has no `cargo test`, so the runnable example calls the test functions from `main` and reports the same way.
  ''', '''
  `assert_eq!(kiri, kanan)` mencetak kedua nilai ketika berbeda, itulah sebabnya ia lebih baik daripada `assert!(a == b)`. Argumen tambahan opsional menambahkan pesan. `cargo test discount` hanya menjalankan tes yang namanya mengandung "discount".

  ## Tes yang mengembalikan Result

  Tes boleh mengembalikan `Result<(), E>`; mengembalikan `Err` membuatnya gagal. Dengan begitu `?` bisa dipakai di dalam tes, sehingga tes yang banyak mem-parse tetap pendek. Runner di browser tidak punya `cargo test`, jadi contoh yang bisa dijalankan memanggil fungsi-fungsi tesnya dari `main` dan melapor dengan cara yang sama.
  '''),
  R(RS('''
  fn parse_rgb(hex: &str) -> Result<(u8, u8, u8), String> {
      let h = hex.strip_prefix('#').ok_or("missing #")?;
      if h.len() != 6 {
          return Err(format!("expected 6 digits, got {}", h.len()));
      }
      let part = |i: usize| u8::from_str_radix(&h[i..i + 2], 16).map_err(|e| e.to_string());
      Ok((part(0)?, part(2)?, part(4)?))
  }

  fn parses_white() -> Result<(), String> {
      let rgb = parse_rgb("#ffffff")?;
      if rgb != (255, 255, 255) {
          return Err(format!("got {rgb:?}"));
      }
      Ok(())
  }

  fn rejects_short() -> Result<(), String> {
      match parse_rgb("#fff") {
          Err(e) if e.contains("6 digits") => Ok(()),
          other => Err(format!("expected a length error, got {other:?}")),
      }
  }

  fn parses_teal() -> Result<(), String> {
      let rgb = parse_rgb("#008080")?;
      if rgb != (0, 128, 129) {
          return Err(format!("left: {rgb:?}, right: (0, 128, 129)"));
      }
      Ok(())
  }

  fn main() {
      let tests: [(&str, fn() -> Result<(), String>); 3] =
          [("parses_white", parses_white), ("rejects_short", rejects_short), ("parses_teal", parses_teal)];
      let mut failed = 0;
      for (name, test) in tests {
          match test() {
              Ok(()) => println!("test {name} ... ok"),
              Err(e) => {
                  failed += 1;
                  println!("test {name} ... FAILED: {e}");
              }
          }
      }
      println!("{} passed; {failed} failed", tests.len() - failed);
  }
  ''')),
  M('''
  `parses_teal` fails on purpose: the expected value has a typo (129 instead of 128). A failing test means either the code or the test is wrong, and reading the two values side by side tells you which.

  ## Debugging

  - `dbg!(expr)` prints the file, line, expression and value to stderr, then returns the value, so it can wrap any sub-expression.
  - `{:#?}` pretty-prints a Debug value over several lines.
  - Compiler errors have codes such as `E0382`; `rustc --explain E0382` prints a full explanation with examples.
  ''', '''
  `parses_teal` sengaja gagal: nilai yang diharapkan punya salah ketik (129 alih-alih 128). Tes yang gagal berarti kodenya atau tesnya yang salah, dan membaca kedua nilai berdampingan memberi tahu yang mana.

  ## Debugging

  - `dbg!(expr)` mencetak file, baris, ekspresi, dan nilainya ke stderr, lalu mengembalikan nilainya, sehingga bisa membungkus sub-ekspresi apa pun.
  - `{:#?}` mencetak nilai Debug dengan rapi dalam beberapa baris.
  - Error compiler punya kode seperti `E0382`; `rustc --explain E0382` mencetak penjelasan lengkap beserta contohnya.
  '''),
  R(RS('''
  #[derive(Debug)]
  struct Order {
      id: u32,
      items: Vec<&'static str>,
  }

  fn main() {
      let qty = 3;
      let total = dbg!(qty * 12_000) + 2_000;
      println!("total {total}");
      let order = Order { id: 7, items: vec!["tea", "cake"] };
      println!("{order:#?}");
  }
  ''')),
  M('''
  `dbg!` output goes to stderr, so it appears after the normal output here; remove it before committing, just like a stray print.
  ''', '''
  Keluaran `dbg!` masuk ke stderr, jadi di sini muncul setelah keluaran biasa; hapus sebelum commit, sama seperti print yang tertinggal.
  '''),
], [
  Q(('What does `#[cfg(test)]` on the tests module do?', 'Apa yang dilakukan `#[cfg(test)]` pada modul tes?'),
    [('Compiles it only for `cargo test`', 'Hanya mengompilasinya untuk `cargo test`'), ('Runs it at startup', 'Menjalankannya saat program mulai'), ('Hides it from Git', 'Menyembunyikannya dari Git')], 0,
    ('Release builds do not include tests.', 'Build rilis tidak menyertakan tes.')),
  Q(('Why prefer `assert_eq!(a, b)` over `assert!(a == b)`?', 'Mengapa lebih memilih `assert_eq!(a, b)` daripada `assert!(a == b)`?'),
    [('It prints both values when they differ', 'Ia mencetak kedua nilai ketika berbeda'), ('It is faster', 'Lebih cepat'), ('It never fails', 'Tidak pernah gagal')], 0,
    ('You see the actual value immediately.', 'Kamu langsung melihat nilai sebenarnya.')),
  Q(('What lets you use `?` inside a test?', 'Apa yang membuatmu bisa memakai `?` di dalam tes?'),
    [('Returning `Result<(), E>` from the test', 'Mengembalikan `Result<(), E>` dari tes'), ('#[should_panic]', '#[should_panic]'), ('Nothing, it is not allowed', 'Tidak ada, itu tidak diizinkan')], 0,
    ('An Err fails the test.', 'Err membuat tes gagal.')),
  Q(('Where does `dbg!` print?', 'Ke mana `dbg!` mencetak?'),
    [('stdout', 'stdout'), ('stderr, with file and line', 'stderr, dengan file dan baris'), ('A log file', 'File log')], 1,
    ('And it returns the value.', 'Dan ia mengembalikan nilainya.')),
])

lesson(L, 'idioms', ('Idioms and style', 'Idiom dan gaya'),
  ('Option and Result combinators, if let and let-else, matches!, struct update syntax with Default, From and Into, newtypes, iterators instead of index loops, rustfmt and clippy.',
   'Kombinator Option dan Result, if let dan let-else, matches!, sintaks struct update dengan Default, From dan Into, newtype, iterator sebagai ganti loop indeks, rustfmt dan clippy.'),
  25, [
  M('''
  ## Option and Result combinators

  Instead of nesting `match`, chain small methods: `map` transforms the inside value, `and_then` chains another fallible step, `unwrap_or` / `unwrap_or_else` give a fallback, `ok_or` turns an `Option` into a `Result`, and `filter` keeps a value only if it passes a test. `if let` handles one case; `let … else` handles the other case and leaves early.
  ''', '''
  ## Kombinator Option dan Result

  Alih-alih menumpuk `match`, rangkai method-method kecil: `map` mengubah nilai di dalamnya, `and_then` merangkai langkah lain yang bisa gagal, `unwrap_or` / `unwrap_or_else` memberi nilai cadangan, `ok_or` mengubah `Option` menjadi `Result`, dan `filter` mempertahankan nilai hanya jika lolos uji. `if let` menangani satu kasus; `let … else` menangani kasus lainnya dan keluar lebih awal.
  '''),
  R(RS('''
  use std::collections::HashMap;

  fn discount_for(code: &str) -> Option<u32> {
      let codes = HashMap::from([("HEMAT10", 10), ("MERDEKA", 17)]);
      codes.get(code.trim().to_uppercase().as_str()).copied()
  }

  fn final_price(price: u32, code: Option<&str>) -> u32 {
      let pct = code.and_then(discount_for).unwrap_or(0);
      price - price * pct / 100
  }

  fn first_word_len(text: &str) -> Result<usize, String> {
      let Some(word) = text.split_whitespace().next() else {
          return Err("empty text".to_string());
      };
      Ok(word.len())
  }

  fn main() {
      println!("{} {} {}", final_price(100_000, Some(" hemat10")), final_price(100_000, Some("X")), final_price(100_000, None));
      println!("{:?} {:?}", first_word_len("  sate ayam"), first_word_len("   "));
      let age = "17".parse::<u32>().ok().filter(|a| *a >= 18).map(|a| a * 2);
      println!("{age:?}");
      if let Some(p) = discount_for("merdeka") {
          println!("{p}%");
      }
      let ch = 'x';
      println!("{}", matches!(ch, 'a'..='z' | '_'));
  }
  ''')),
  M('''
  `code.and_then(discount_for)` passes a function by name where a closure is expected: if the code is present, look it up; either step may produce `None`.

  ## Constructing values

  Implement or derive `Default` for sensible defaults, then use **struct update syntax** `..Default::default()` to set only what differs. Implement `From<X> for Y` and you get `x.into()` for free. A **newtype** (`struct Rupiah(u64);`) gives a plain number its own type, so you cannot pass a quantity where a price is expected.
  ''', '''
  `code.and_then(discount_for)` mengirim fungsi berdasarkan namanya di tempat yang mengharapkan closure: jika kodenya ada, cari; kedua langkah bisa menghasilkan `None`.

  ## Membangun nilai

  Implementasikan atau derive `Default` untuk nilai bawaan yang masuk akal, lalu pakai **sintaks struct update** `..Default::default()` untuk mengatur hanya yang berbeda. Implementasikan `From<X> for Y` dan kamu mendapat `x.into()` secara gratis. **Newtype** (`struct Rupiah(u64);`) memberi angka biasa tipenya sendiri, sehingga kamu tidak bisa mengirim jumlah barang di tempat yang mengharapkan harga.
  '''),
  R(RS('''
  use std::fmt;

  #[derive(Debug, Clone, Copy, PartialEq, PartialOrd)]
  struct Rupiah(u64);

  impl From<u64> for Rupiah {
      fn from(n: u64) -> Self {
          Rupiah(n)
      }
  }

  impl fmt::Display for Rupiah {
      fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
          write!(f, "Rp{}", self.0)
      }
  }

  #[derive(Debug)]
  struct Config {
      host: String,
      port: u16,
      retries: u8,
      verbose: bool,
  }

  impl Default for Config {
      fn default() -> Self {
          Config { host: "localhost".into(), port: 8080, retries: 3, verbose: false }
      }
  }

  fn charge(amount: Rupiah) -> String {
      format!("charged {amount}")
  }

  fn main() {
      let c = Config { verbose: true, port: 9000, ..Default::default() };
      println!("{c:?}");
      let price: Rupiah = 25_000.into();
      println!("{} {}", charge(price), price > Rupiah(20_000));
      // charge(3); // error: expected `Rupiah`, found integer
  }
  ''')),
  M('''
  ## Iterators over index loops

  `for i in 0..v.len() { v[i] … }` checks bounds on every access and hides intent. Iterate directly (`for x in &v`), use `enumerate` when you need the position, `windows(2)` for neighbours, `chunks(n)` for groups, and `zip` to walk two lists together.
  ''', '''
  ## Iterator sebagai ganti loop indeks

  `for i in 0..v.len() { v[i] … }` memeriksa batas di setiap akses dan menyembunyikan maksud. Iterasi langsung (`for x in &v`), pakai `enumerate` ketika butuh posisinya, `windows(2)` untuk tetangga, `chunks(n)` untuk kelompok, dan `zip` untuk menelusuri dua list bersamaan.
  '''),
  R(RS('''
  fn main() {
      let temps = [29, 31, 30, 33, 35, 34];
      let rises = temps.windows(2).filter(|w| w[1] > w[0]).count();
      println!("rises: {rises}");
      for (day, pair) in temps.chunks(2).enumerate() {
          println!("day {}: {:?}", day + 1, pair);
      }
      let hottest = temps.iter().enumerate().max_by_key(|&(_, t)| t).map(|(i, _)| i + 1);
      println!("hottest reading #{}", hottest.unwrap());

      let label = if temps.iter().all(|&t| t < 36) { "no heat alert" } else { "heat alert" };
      println!("{label}");
      let s: String = ["a", "b", "c"].join("-");
      println!("{s}");
  }
  ''')),
  M('''
  ## Tooling sets the style

  - `cargo fmt` (rustfmt) formats everything the same way, so style is never a code-review topic.
  - `cargo clippy` adds hundreds of lints that catch non-idiomatic code: needless `clone`, `len() == 0` instead of `is_empty()`, manual loops that could be iterators.
  - Names: `snake_case` for functions and variables, `CamelCase` for types and traits, `SCREAMING_SNAKE_CASE` for constants.
  - Return `Result` for expected failures, keep `unwrap` for tests and impossible cases, and prefer borrowing (`&str`, `&[T]`) in parameters.
  ''', '''
  ## Perkakas menentukan gaya

  - `cargo fmt` (rustfmt) memformat semuanya dengan cara yang sama, sehingga gaya tidak pernah menjadi topik code review.
  - `cargo clippy` menambahkan ratusan lint yang menangkap kode yang tidak idiomatis: `clone` yang tidak perlu, `len() == 0` alih-alih `is_empty()`, loop manual yang bisa menjadi iterator.
  - Penamaan: `snake_case` untuk fungsi dan variabel, `CamelCase` untuk tipe dan trait, `SCREAMING_SNAKE_CASE` untuk konstanta.
  - Kembalikan `Result` untuk kegagalan yang bisa diduga, simpan `unwrap` untuk tes dan kasus yang mustahil, dan utamakan peminjaman (`&str`, `&[T]`) di parameter.
  '''),
], [
  Q(('What does `opt.and_then(f)` do when opt is `Some(x)`?', 'Apa yang dilakukan `opt.and_then(f)` ketika opt berisi `Some(x)`?'),
    [('Returns f(x), which is itself an Option', 'Mengembalikan f(x), yang juga sebuah Option'), ('Always returns Some', 'Selalu mengembalikan Some'), ('Panics', 'Panic')], 0,
    ('map would wrap the result again.', 'map akan membungkus hasilnya lagi.')),
  Q(('What does `..Default::default()` in a struct literal do?', 'Apa yang dilakukan `..Default::default()` di literal struct?'),
    [('Fills every field not written with its default', 'Mengisi setiap field yang tidak ditulis dengan nilai bawaannya'), ('Resets the struct', 'Mengatur ulang struct'), ('Nothing', 'Tidak ada')], 0,
    ('Struct update syntax.', 'Sintaks struct update.')),
  Q(('Why wrap a price in `struct Rupiah(u64)`?', 'Mengapa membungkus harga dalam `struct Rupiah(u64)`?'),
    [('To make it faster', 'Agar lebih cepat'), ('So the type system stops mixing prices with other numbers', 'Agar sistem tipe mencegah tercampurnya harga dengan angka lain'), ('Required by Display', 'Diwajibkan oleh Display')], 1,
    ('The newtype costs nothing at run time.', 'Newtype tidak berbiaya saat berjalan.')),
  Q(('Which tool points out non-idiomatic Rust?', 'Perkakas mana yang menunjukkan kode Rust yang tidak idiomatis?'),
    [('cargo fmt', 'cargo fmt'), ('cargo clippy', 'cargo clippy'), ('cargo doc', 'cargo doc')], 1,
    ('fmt only formats.', 'fmt hanya memformat.')),
])
