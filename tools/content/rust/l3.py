import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from rsutil import RS
L = 'rust'

lesson(L, 'collections', ('Lists, arrays and tuples', 'List, array, dan tuple'),
  ('Fixed arrays, Vec and its methods, slices, sorting with sort_by_key and sort_by, tuples, and indexing safely with get.',
   'Array tetap, Vec dan method-nya, slice, mengurutkan dengan sort_by_key dan sort_by, tuple, dan mengindeks dengan aman memakai get.'),
  25, [
  M('''
  ## Arrays, Vec and slices

  - An **array** `[i32; 3]` has a fixed length known at compile time and lives inline (often on the stack).
  - A **Vec** `Vec<i32>` is a growable list on the heap: `vec![…]`, `push`, `pop`, `insert`, `remove`, `len`.
  - A **slice** `&[i32]` borrows a run of elements from either; functions take slices to accept both.

  Indexing with `v[i]` panics when `i` is out of range; `v.get(i)` returns an `Option` instead.
  ''', '''
  ## Array, Vec, dan slice

  - **Array** `[i32; 3]` punya panjang tetap yang diketahui saat kompilasi dan disimpan langsung (sering di stack).
  - **Vec** `Vec<i32>` adalah list yang bisa bertambah di heap: `vec![…]`, `push`, `pop`, `insert`, `remove`, `len`.
  - **Slice** `&[i32]` meminjam sederet elemen dari keduanya; fungsi menerima slice agar bisa menerima keduanya.

  Mengindeks dengan `v[i]` panic ketika `i` di luar jangkauan; `v.get(i)` mengembalikan `Option` sebagai gantinya.
  '''),
  D('list-index'),
  R(RS('''
  fn main() {
      let week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
      println!("{} {} {:?}", week.len(), week[0], &week[5..]);

      let mut queue = vec!["Ana", "Budi", "Cici"];
      queue.push("Dedi");
      queue.insert(0, "Eka");
      let removed = queue.remove(2);
      let last = queue.pop();
      println!("{queue:?} {removed} {last:?}");
      println!("{:?} {:?} {}", queue.get(1), queue.get(10), queue.contains(&"Ana"));
      let first_two = &queue[..2];
      println!("{first_two:?}");
  }
  ''')),
  M('''
  `{:?}` prints vectors, arrays and slices in Debug form. `contains` takes a reference to the value it looks for.

  ## Sorting and searching

  `sort()` sorts in place (elements must be orderable); floats are not totally ordered, so they use `sort_by(|a, b| a.total_cmp(b))`. `sort_by_key(|x| key)` sorts by a derived key, and `sort_by` takes a comparison that returns an `Ordering`; chain tie-breakers with `then_with`. `iter().position`, `iter().max()`, `binary_search` and `dedup` cover most searches.
  ''', '''
  `{:?}` mencetak vector, array, dan slice dalam bentuk Debug. `contains` menerima referensi ke nilai yang dicarinya.

  ## Mengurutkan dan mencari

  `sort()` mengurutkan di tempat (elemennya harus bisa diurutkan); float tidak terurut secara total, jadi memakai `sort_by(|a, b| a.total_cmp(b))`. `sort_by_key(|x| kunci)` mengurutkan menurut kunci turunan, dan `sort_by` menerima pembanding yang mengembalikan `Ordering`; rangkai pemutus seri dengan `then_with`. `iter().position`, `iter().max()`, `binary_search`, dan `dedup` mencakup sebagian besar pencarian.
  '''),
  R(RS('''
  fn main() {
      let mut nums = vec![10, 9, 1, 25, 9];
      nums.sort();
      println!("{nums:?} {:?} {:?}", nums.binary_search(&25), nums.iter().max());
      nums.dedup();
      nums.reverse();
      println!("{nums:?}");

      let mut products = vec![("tea", 5000), ("cake", 18000), ("rice", 12000), ("milk", 12000)];
      products.sort_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(b.0)));
      println!("{products:?}");
      products.sort_by_key(|p| p.0.len());
      println!("{:?}", products.iter().map(|p| p.0).collect::<Vec<_>>());
      let mut prices: Vec<f64> = vec![2.5, 1.25, 3.0];
      prices.sort_by(|a, b| a.total_cmp(b));
      println!("{prices:?}");
  }
  ''')),
  M('''
  `sort_by_key` is **stable**: items with equal keys keep their previous order, which is why the earlier sort still shows among names of the same length.

  ## Tuples

  A tuple groups a fixed number of values of possibly different types: `(String, u32)`. Access fields with `.0`, `.1`, or destructure them with `let (name, age) = person;`. For anything long-lived, a struct with named fields (lesson 11) is clearer.
  ''', '''
  `sort_by_key` bersifat **stabil**: item dengan kunci sama mempertahankan urutan sebelumnya, itulah sebabnya hasil pengurutan sebelumnya masih terlihat di antara nama dengan panjang yang sama.

  ## Tuple

  Tuple mengelompokkan sejumlah nilai yang tetap dengan tipe yang boleh berbeda: `(String, u32)`. Akses field-nya dengan `.0`, `.1`, atau destructure dengan `let (nama, umur) = orang;`. Untuk apa pun yang berumur panjang, struct dengan field bernama (pelajaran 11) lebih jelas.
  '''),
  R(RS('''
  fn min_max(values: &[i32]) -> Option<(i32, i32)> {
      let first = *values.first()?;
      Some(values.iter().fold((first, first), |(lo, hi), &v| (lo.min(v), hi.max(v))))
  }

  fn main() {
      let person = ("Sari", 24);
      let (name, age) = person;
      println!("{name} {age} {}", person.0);
      println!("{:?} {:?}", min_max(&[7, 3, 9, 4]), min_max(&[]));

      let rows = 3;
      let cols = 4;
      let mut grid = vec![vec![0; cols]; rows];
      grid[1][2] = 7;
      for row in &grid {
          println!("{row:?}");
      }
  }
  ''')),
  M('''
  `vec![vec![0; cols]; rows]` clones the inner vector for each row, so every row is independent. The `?` in `min_max` returns `None` early when the slice is empty (lesson 13 covers `?`).
  ''', '''
  `vec![vec![0; cols]; rows]` meng-clone vector bagian dalam untuk setiap baris, sehingga setiap baris mandiri. `?` di `min_max` mengembalikan `None` lebih awal ketika slice-nya kosong (pelajaran 13 membahas `?`).
  '''),
], [
  Q(('What does `v.get(10)` return on a 3-element vector?', 'Apa yang dikembalikan `v.get(10)` pada vector berisi 3 elemen?'),
    [('A panic', 'Panic'), ('`None`', '`None`'), ('`0`', '`0`')], 1,
    ('`v[10]` would panic.', '`v[10]` akan panic.')),
  Q(('Which parameter type accepts arrays, vectors and parts of them?', 'Tipe parameter mana yang menerima array, vector, dan bagian-bagiannya?'),
    [('`Vec<T>`', '`Vec<T>`'), ('`&[T]`', '`&[T]`'), ('`[T; 3]`', '`[T; 3]`')], 1,
    ('Slices borrow a run of elements.', 'Slice meminjam sederet elemen.')),
  Q(('Why do floats need `sort_by(|a, b| a.total_cmp(b))`?', 'Mengapa float butuh `sort_by(|a, b| a.total_cmp(b))`?'),
    [('Floats are slow', 'Float lambat'), ('NaN makes float order partial, so `sort()` is not available', 'NaN membuat urutan float parsial, jadi `sort()` tidak tersedia'), ('It is a style rule', 'Itu aturan gaya')], 1,
    ('total_cmp defines a total order.', 'total_cmp mendefinisikan urutan total.')),
  Q(('Is `sort_by_key` stable?', 'Apakah `sort_by_key` stabil?'),
    [('Yes', 'Ya'), ('No', 'Tidak'), ('Only for numbers', 'Hanya untuk angka')], 0,
    ('Equal keys keep their order; sort_unstable is faster but not stable.', 'Kunci yang sama mempertahankan urutannya; sort_unstable lebih cepat tetapi tidak stabil.')),
])

lesson(L, 'maps-sets', ('Maps, dictionaries and sets', 'Map, dictionary, dan set'),
  ('HashMap and BTreeMap, get and the entry API, counting and grouping, HashSet and BTreeSet operations, and which keys are allowed.',
   'HashMap dan BTreeMap, get dan entry API, menghitung dan mengelompokkan, operasi HashSet dan BTreeSet, serta kunci apa yang diizinkan.'),
  25, [
  M('''
  ## HashMap and BTreeMap

  `HashMap<K, V>` stores values by key with fast lookups and **no order**; `BTreeMap<K, V>` keeps keys **sorted**. Both come from `std::collections`. `insert` adds or replaces, `get` returns an `Option<&V>`, `remove` deletes, `contains_key` tests.
  ''', '''
  ## HashMap dan BTreeMap

  `HashMap<K, V>` menyimpan nilai berdasarkan kunci dengan pencarian cepat dan **tanpa urutan**; `BTreeMap<K, V>` menjaga kunci tetap **terurut**. Keduanya berasal dari `std::collections`. `insert` menambah atau mengganti, `get` mengembalikan `Option<&V>`, `remove` menghapus, `contains_key` menguji.
  '''),
  D('hash-buckets'),
  R(RS('''
  use std::collections::{BTreeMap, HashMap};

  fn main() {
      let mut stock: BTreeMap<&str, u32> = BTreeMap::new();
      stock.insert("rice", 25);
      stock.insert("salt", 4);
      stock.insert("coffee", 7);
      if let Some(salt) = stock.get_mut("salt") {
          *salt -= 1;
      }
      println!("{stock:?} {}", stock.len());
      println!("{:?} {} {}", stock.get("tea"), stock.get("tea").copied().unwrap_or(0), stock.contains_key("rice"));
      stock.remove("rice");
      for (item, qty) in &stock {
          println!("{item} {qty}");
      }

      let prices: HashMap<&str, u32> = HashMap::from([("tea", 5000), ("cake", 18000)]);
      println!("{}", prices["tea"]);
  }
  ''')),
  M('''
  `prices["tea"]` panics if the key is missing; `get` is the safe version. Printing a `HashMap` shows its entries in an arbitrary order, so examples and tests use `BTreeMap` or sort the keys.

  ## The entry API

  `map.entry(key)` gives a handle to the slot for that key, whether it exists or not. `.or_insert(0)` returns a mutable reference to the existing value or to a freshly inserted default, which makes counting and grouping one line each.
  ''', '''
  `prices["tea"]` panic jika kuncinya tidak ada; `get` adalah versi yang aman. Mencetak `HashMap` menampilkan entrinya dalam urutan sembarang, jadi contoh dan tes memakai `BTreeMap` atau mengurutkan kuncinya.

  ## Entry API

  `map.entry(kunci)` memberi pegangan ke slot untuk kunci itu, ada atau tidak. `.or_insert(0)` mengembalikan referensi yang bisa diubah ke nilai yang sudah ada atau ke nilai bawaan yang baru dimasukkan, sehingga menghitung dan mengelompokkan masing-masing cukup satu baris.
  '''),
  R(RS('''
  use std::collections::BTreeMap;

  fn main() {
      let text = "the cat and the hat and the bat";
      let mut counts: BTreeMap<&str, usize> = BTreeMap::new();
      for word in text.split_whitespace() {
          *counts.entry(word).or_insert(0) += 1;
      }
      println!("{counts:?}");

      let mut by_letter: BTreeMap<char, Vec<&str>> = BTreeMap::new();
      for word in text.split_whitespace() {
          by_letter.entry(word.chars().next().unwrap()).or_default().push(word);
      }
      println!("{by_letter:?}");

      let mut top: Vec<(&str, usize)> = counts.into_iter().collect();
      top.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0)));
      println!("{:?}", &top[..2]);
  }
  ''')),
  M('''
  `or_default()` inserts the type's default (`0`, an empty `Vec`, …). `into_iter()` consumes the map and yields owned `(key, value)` pairs.

  ## Sets

  `HashSet<T>` and `BTreeSet<T>` hold unique values. `insert` returns `false` when the value was already present. Set algebra returns iterators: `intersection`, `union`, `difference`, `symmetric_difference`; `is_subset` answers inclusion.
  ''', '''
  `or_default()` memasukkan nilai bawaan tipenya (`0`, `Vec` kosong, …). `into_iter()` menghabiskan map-nya dan menghasilkan pasangan `(kunci, nilai)` milik sendiri.

  ## Set

  `HashSet<T>` dan `BTreeSet<T>` menyimpan nilai unik. `insert` mengembalikan `false` ketika nilainya sudah ada. Aljabar himpunan mengembalikan iterator: `intersection`, `union`, `difference`, `symmetric_difference`; `is_subset` menjawab soal keterkandungan.
  '''),
  R(RS('''
  use std::collections::BTreeSet;

  fn main() {
      let morning: BTreeSet<&str> = ["Ana", "Budi", "Cici"].into_iter().collect();
      let evening: BTreeSet<&str> = ["Cici", "Dedi"].into_iter().collect();
      let mut seen = BTreeSet::new();
      println!("{} {}", seen.insert("Ana"), seen.insert("Ana"));

      let both: Vec<_> = morning.intersection(&evening).collect();
      let all: Vec<_> = morning.union(&evening).collect();
      let only_morning: Vec<_> = morning.difference(&evening).collect();
      println!("{both:?} {all:?} {only_morning:?}");

      let mut unique = vec![3, 1, 3, 2, 1];
      unique.sort();
      unique.dedup();
      println!("{unique:?}");
  }
  ''')),
  M('''
  ## What can be a key

  `HashMap` keys must implement `Eq` and `Hash`; `BTreeMap` keys must implement `Ord`. Integers, strings, chars, bools and tuples of them qualify, and your own structs do once you add `#[derive(PartialEq, Eq, Hash)]` (or `PartialOrd, Ord`). Floats do not implement `Eq`, so they cannot be keys directly.
  ''', '''
  ## Apa yang bisa menjadi kunci

  Kunci `HashMap` harus mengimplementasikan `Eq` dan `Hash`; kunci `BTreeMap` harus mengimplementasikan `Ord`. Bilangan bulat, string, char, bool, dan tuple berisi mereka memenuhi syarat, begitu pula struct buatanmu setelah kamu menambahkan `#[derive(PartialEq, Eq, Hash)]` (atau `PartialOrd, Ord`). Float tidak mengimplementasikan `Eq`, jadi tidak bisa langsung menjadi kunci.
  '''),
  R(RS('''
  use std::collections::HashMap;

  #[derive(Debug, PartialEq, Eq, Hash, Clone, Copy)]
  struct Cell {
      row: u8,
      col: u8,
  }

  fn main() {
      let mut board = HashMap::new();
      board.insert(Cell { row: 0, col: 0 }, 'X');
      board.insert(Cell { row: 1, col: 1 }, 'O');
      println!("{:?} {:?} {}", board.get(&Cell { row: 1, col: 1 }), board.get(&Cell { row: 2, col: 2 }), board.len());
  }
  ''')),
], [
  Q(('Which map keeps its keys sorted?', 'Map mana yang menjaga kuncinya terurut?'),
    [('`HashMap`', '`HashMap`'), ('`BTreeMap`', '`BTreeMap`'), ('Both', 'Keduanya')], 1,
    ('HashMap has no defined order.', 'HashMap tidak punya urutan yang ditentukan.')),
  Q(('What does `*map.entry(w).or_insert(0) += 1` do?', 'Apa yang dilakukan `*map.entry(w).or_insert(0) += 1`?'),
    [('Counts w, starting at 0 for a new key', 'Menghitung w, dimulai dari 0 untuk kunci baru'), ('Replaces the map', 'Mengganti map-nya'), ('Panics on new keys', 'Panic pada kunci baru')], 0,
    ('or_insert returns a mutable reference to the value.', 'or_insert mengembalikan referensi yang bisa diubah ke nilainya.')),
  Q(('What does `set.insert(x)` return when x is already there?', 'Apa yang dikembalikan `set.insert(x)` ketika x sudah ada?'),
    [('`true`', '`true`'), ('`false`', '`false`'), ('A panic', 'Panic')], 1,
    ('Useful to detect duplicates.', 'Berguna untuk mendeteksi duplikat.')),
  Q(('Why can’t `f64` be a HashMap key?', 'Mengapa `f64` tidak bisa menjadi kunci HashMap?'),
    [('It is too big', 'Terlalu besar'), ('It does not implement Eq and Hash (because of NaN)', 'Ia tidak mengimplementasikan Eq dan Hash (karena NaN)'), ('Only strings can be keys', 'Hanya string yang bisa menjadi kunci')], 1,
    ('Round or wrap the value first.', 'Bulatkan atau bungkus nilainya dulu.')),
])

lesson(L, 'oop', ('Classes, structs and objects', 'Class, struct, dan objek'),
  ('Structs and impl blocks, methods with &self and &mut self, associated functions like new, privacy with pub, enums that carry data, and deriving Debug and Display.',
   'Struct dan blok impl, method dengan &self dan &mut self, fungsi terkait seperti new, privasi dengan pub, enum yang membawa data, serta derive Debug dan Display.'),
  30, [
  M('''
  ## Structs and impl

  Rust has no classes. A `struct` holds named fields; behaviour goes in an `impl` block. Methods take `&self` to read, `&mut self` to change, or `self` to consume the value. **Associated functions** without `self`, by convention `new`, act as constructors and are called with `Type::new(…)`.
  ''', '''
  ## Struct dan impl

  Rust tidak punya class. `struct` menyimpan field bernama; perilaku ditaruh di blok `impl`. Method menerima `&self` untuk membaca, `&mut self` untuk mengubah, atau `self` untuk menghabiskan nilainya. **Fungsi terkait** tanpa `self`, menurut konvensi bernama `new`, berperan sebagai konstruktor dan dipanggil dengan `Tipe::new(…)`.
  '''),
  D('class-instances'),
  R(RS('''
  #[derive(Debug)]
  struct Account {
      owner: String,
      balance: u64,
  }

  impl Account {
      fn new(owner: &str) -> Self {
          Account { owner: owner.to_string(), balance: 0 }
      }

      fn deposit(&mut self, amount: u64) {
          self.balance += amount;
      }

      fn withdraw(&mut self, amount: u64) -> Result<(), String> {
          if amount > self.balance {
              return Err(format!("only {} available", self.balance));
          }
          self.balance -= amount;
          Ok(())
      }

      fn balance(&self) -> u64 {
          self.balance
      }
  }

  fn main() {
      let mut a = Account::new("Nina");
      a.deposit(75_000);
      println!("{:?}", a.withdraw(100_000));
      println!("{:?} {}", a.withdraw(25_000), a.balance());
      println!("{} {a:?}", a.owner);
  }
  ''')),
  M('''
  `#[derive(Debug)]` generates the code to print the struct with `{:?}`. `Self` inside an `impl` means the type being implemented.

  ## Privacy

  Everything is private to its **module** unless marked `pub`. Within one file (as here) all fields are visible, but in a library you make the struct `pub` and keep fields private, so `deposit` and `withdraw` are the only way to change the balance.

  ## Enums carry data

  Rust's `enum` lists alternatives, and each variant can hold its own data. With `match` this models "one of several shapes" precisely, where other languages would use a class hierarchy.
  ''', '''
  `#[derive(Debug)]` menghasilkan kode untuk mencetak struct dengan `{:?}`. `Self` di dalam `impl` berarti tipe yang sedang diimplementasikan.

  ## Privasi

  Semuanya privat bagi **modul**-nya kecuali ditandai `pub`. Di dalam satu file (seperti di sini) semua field terlihat, tetapi di sebuah pustaka kamu menjadikan struct-nya `pub` dan menjaga field-nya privat, sehingga `deposit` dan `withdraw` adalah satu-satunya cara mengubah saldo.

  ## Enum membawa data

  `enum` di Rust mendaftar alternatif, dan setiap varian boleh menyimpan datanya sendiri. Bersama `match`, ini memodelkan "salah satu dari beberapa bentuk" dengan tepat, di tempat bahasa lain memakai hierarki class.
  '''),
  R(RS('''
  enum Shape {
      Circle { r: f64 },
      Rect { w: f64, h: f64 },
      Square(f64),
  }

  impl Shape {
      fn area(&self) -> f64 {
          match self {
              Shape::Circle { r } => std::f64::consts::PI * r * r,
              Shape::Rect { w, h } => w * h,
              Shape::Square(s) => s * s,
          }
      }

      fn name(&self) -> &'static str {
          match self {
              Shape::Circle { .. } => "circle",
              Shape::Rect { .. } => "rect",
              Shape::Square(_) => "square",
          }
      }
  }

  fn main() {
      let shapes = [Shape::Circle { r: 1.0 }, Shape::Rect { w: 2.0, h: 3.0 }, Shape::Square(4.0)];
      for s in &shapes {
          println!("{} {:.2}", s.name(), s.area());
      }
  }
  ''')),
  M('''
  ## Display: printing for people

  `Debug` (`{:?}`) is for developers. To print a value nicely with `{}`, implement the `Display` trait (traits are the next lesson). Its `fmt` method writes to a formatter with `write!`.
  ''', '''
  ## Display: mencetak untuk manusia

  `Debug` (`{:?}`) ditujukan untuk developer. Untuk mencetak nilai dengan rapi memakai `{}`, implementasikan trait `Display` (trait dibahas di pelajaran berikutnya). Method `fmt`-nya menulis ke formatter dengan `write!`.
  '''),
  R(RS('''
  use std::fmt;

  #[derive(Debug, Clone, Copy, PartialEq)]
  struct Temperature {
      celsius: f64,
  }

  impl Temperature {
      fn from_fahrenheit(f: f64) -> Self {
          Temperature { celsius: (f - 32.0) * 5.0 / 9.0 }
      }
  }

  impl fmt::Display for Temperature {
      fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
          write!(f, "{:.1}°C", self.celsius)
      }
  }

  fn main() {
      let a = Temperature { celsius: 30.0 };
      let b = Temperature::from_fahrenheit(98.6);
      println!("{a} and {b}");
      println!("{a:?} {}", a == Temperature { celsius: 30.0 });
      let copy = a; // Copy: `a` is still usable
      println!("{copy} {a}");
  }
  ''')),
  M('''
  `#[derive(Clone, Copy, PartialEq)]` adds copying and `==` for a small plain-data struct. Types without `Copy` are **moved** when assigned, as lesson 17 explains.
  ''', '''
  `#[derive(Clone, Copy, PartialEq)]` menambahkan penyalinan dan `==` untuk struct data biasa yang kecil. Tipe tanpa `Copy` **dipindahkan** ketika diberikan, seperti yang dijelaskan pelajaran 17.
  '''),
], [
  Q(('Which receiver does a method that changes the struct need?', 'Receiver apa yang dibutuhkan method yang mengubah struct?'),
    [('`&self`', '`&self`'), ('`&mut self`', '`&mut self`'), ('None', 'Tidak ada')], 1,
    ('`&self` is read-only.', '`&self` hanya untuk membaca.')),
  Q(('How is a constructor usually written in Rust?', 'Bagaimana konstruktor biasanya ditulis di Rust?'),
    [('`fn new(…) -> Self` in an impl block', '`fn new(…) -> Self` di blok impl'), ('`constructor()`', '`constructor()`'), ('`new Type()`', '`new Type()`')], 0,
    ('It is an ordinary associated function.', 'Itu fungsi terkait biasa.')),
  Q(('What can an enum variant hold?', 'Apa yang bisa disimpan varian enum?'),
    [('Nothing', 'Tidak ada'), ('Its own data, like fields or a tuple', 'Datanya sendiri, seperti field atau tuple'), ('Only integers', 'Hanya bilangan bulat')], 1,
    ('match then extracts the data.', 'match lalu mengeluarkan datanya.')),
  Q(('What is needed to print a value with `{}`?', 'Apa yang dibutuhkan untuk mencetak nilai dengan `{}`?'),
    [('`#[derive(Debug)]`', '`#[derive(Debug)]`'), ('An implementation of `Display`', 'Implementasi `Display`'), ('Nothing', 'Tidak ada')], 1,
    ('Debug is for `{:?}`.', 'Debug untuk `{:?}`.')),
])

lesson(L, 'interfaces', ('Interfaces and generics', 'Interface dan generic'),
  ('Traits as interfaces, default methods, generic functions with trait bounds, impl Trait, trait objects with dyn, and deriving common traits.',
   'Trait sebagai interface, default method, fungsi generic dengan trait bound, impl Trait, trait object dengan dyn, dan derive trait yang umum.'),
  30, [
  M('''
  ## Traits

  A **trait** describes behaviour that types can implement: `trait Shape { fn area(&self) -> f64; }`. A type opts in with `impl Shape for Circle { … }`. Traits may provide **default methods** built on the required ones. Most of Rust's standard behaviour is traits: `Display`, `Clone`, `PartialEq`, `Iterator`, `From`.
  ''', '''
  ## Trait

  **Trait** menggambarkan perilaku yang bisa diimplementasikan tipe: `trait Shape { fn area(&self) -> f64; }`. Sebuah tipe ikut serta dengan `impl Shape for Circle { … }`. Trait boleh menyediakan **default method** yang dibangun di atas method yang diwajibkan. Sebagian besar perilaku standar Rust adalah trait: `Display`, `Clone`, `PartialEq`, `Iterator`, `From`.
  '''),
  R(RS('''
  trait Shape {
      fn area(&self) -> f64;
      fn name(&self) -> String;
      fn describe(&self) -> String {
          format!("{} with area {:.2}", self.name(), self.area())
      }
  }

  struct Circle {
      r: f64,
  }
  struct Rect {
      w: f64,
      h: f64,
  }

  impl Shape for Circle {
      fn area(&self) -> f64 {
          std::f64::consts::PI * self.r * self.r
      }
      fn name(&self) -> String {
          "circle".into()
      }
  }

  impl Shape for Rect {
      fn area(&self) -> f64 {
          self.w * self.h
      }
      fn name(&self) -> String {
          "rect".into()
      }
      fn describe(&self) -> String {
          format!("{}x{} rect", self.w, self.h)
      }
  }

  fn main() {
      println!("{}", Circle { r: 1.0 }.describe());
      println!("{}", Rect { w: 2.0, h: 3.0 }.describe());
  }
  ''')),
  M('''
  ## Generics with trait bounds

  A generic function `fn largest<T: PartialOrd>(items: &[T]) -> &T` works for any `T` that satisfies the **bound**. The compiler generates a specialised copy for each type used (**monomorphisation**), so generics cost nothing at run time. `impl Trait` in argument position is a shorter way to write the same thing; `where` clauses keep long bounds readable.
  ''', '''
  ## Generic dengan trait bound

  Fungsi generic `fn largest<T: PartialOrd>(items: &[T]) -> &T` bekerja untuk `T` apa pun yang memenuhi **bound**-nya. Compiler membuat salinan khusus untuk setiap tipe yang dipakai (**monomorfisasi**), sehingga generic tidak memakan biaya saat berjalan. `impl Trait` di posisi argumen adalah cara lebih pendek menulis hal yang sama; klausa `where` menjaga bound yang panjang tetap mudah dibaca.
  '''),
  R(RS('''
  use std::fmt::Display;

  fn largest<T: PartialOrd>(items: &[T]) -> Option<&T> {
      let mut best = items.first()?;
      for item in items {
          if item > best {
              best = item;
          }
      }
      Some(best)
  }

  fn show_all(items: &[impl Display]) -> String {
      items.iter().map(|i| format!("[{i}]")).collect()
  }

  fn pair_up<A, B>(a: A, b: B) -> (A, B)
  where
      A: Clone,
      B: Clone,
  {
      (a, b)
  }

  fn main() {
      println!("{:?} {:?} {:?}", largest(&[3, 9, 4]), largest(&["kiwi", "apple"]), largest::<f64>(&[]));
      println!("{}", show_all(&[1, 2, 3]));
      println!("{:?}", pair_up("age", 30));
  }
  ''')),
  M('''
  ## Generic types

  Structs and enums take type parameters too. `Option<T>` and `Result<T, E>` are generic enums from the standard library. An `impl<T> Stack<T>` block provides methods for every `T`.
  ''', '''
  ## Tipe generic

  Struct dan enum juga bisa menerima parameter tipe. `Option<T>` dan `Result<T, E>` adalah enum generic dari pustaka standar. Blok `impl<T> Stack<T>` menyediakan method untuk setiap `T`.
  '''),
  R(RS('''
  #[derive(Debug, Default)]
  struct Stack<T> {
      items: Vec<T>,
  }

  impl<T> Stack<T> {
      fn push(&mut self, item: T) {
          self.items.push(item);
      }
      fn pop(&mut self) -> Option<T> {
          self.items.pop()
      }
      fn peek(&self) -> Option<&T> {
          self.items.last()
      }
      fn len(&self) -> usize {
          self.items.len()
      }
  }

  fn main() {
      let mut s: Stack<&str> = Stack::default();
      s.push("a");
      s.push("b");
      println!("{:?} {}", s.peek(), s.len());
      println!("{:?} {}", s.pop(), s.len());
      println!("{:?} {:?}", s.pop(), s.pop());
  }
  ''')),
  M('''
  ## Trait objects

  Generics need the concrete type at compile time. To keep **different** types in one collection, use a **trait object**: `Box<dyn Shape>` or `&dyn Shape`. Calls then go through a table of function pointers chosen at run time (**dynamic dispatch**).
  ''', '''
  ## Trait object

  Generic butuh tipe konkret saat kompilasi. Untuk menyimpan tipe yang **berbeda-beda** dalam satu koleksi, pakai **trait object**: `Box<dyn Shape>` atau `&dyn Shape`. Pemanggilan lalu melewati tabel pointer fungsi yang dipilih saat berjalan (**dynamic dispatch**).
  '''),
  R(RS('''
  trait Payment {
      fn amount(&self) -> u64;
      fn fee(&self) -> u64 {
          0
      }
      fn label(&self) -> String;
  }

  struct Cash(u64);
  struct Card {
      amount: u64,
      last4: String,
  }

  impl Payment for Cash {
      fn amount(&self) -> u64 {
          self.0
      }
      fn label(&self) -> String {
          "cash".into()
      }
  }

  impl Payment for Card {
      fn amount(&self) -> u64 {
          self.amount
      }
      fn fee(&self) -> u64 {
          self.amount * 2 / 100
      }
      fn label(&self) -> String {
          format!("card ****{}", self.last4)
      }
  }

  fn main() {
      let payments: Vec<Box<dyn Payment>> = vec![
          Box::new(Cash(50_000)),
          Box::new(Card { amount: 120_000, last4: "4242".into() }),
      ];
      let mut fees = 0;
      for p in &payments {
          println!("{} {} fee {}", p.label(), p.amount(), p.fee());
          fees += p.fee();
      }
      println!("fees {fees}");
  }
  ''')),
  M('''
  When the set of variants is fixed and known, an `enum` with `match` (lesson 11) is often simpler and faster than trait objects; when others must be able to add new types, traits are the tool.

  ## Deriving traits

  `#[derive(Debug, Clone, PartialEq, Eq, Hash, PartialOrd, Ord, Default)]` asks the compiler to implement these traits field by field. Derive what your type genuinely supports; for example `Copy` only for small plain-data types.
  ''', '''
  Ketika kumpulan variannya tetap dan sudah diketahui, `enum` dengan `match` (pelajaran 11) sering lebih sederhana dan lebih cepat daripada trait object; ketika pihak lain harus bisa menambah tipe baru, trait adalah alatnya.

  ## Derive trait

  `#[derive(Debug, Clone, PartialEq, Eq, Hash, PartialOrd, Ord, Default)]` meminta compiler mengimplementasikan trait-trait ini field demi field. Derive hanya yang memang didukung tipemu; misalnya `Copy` hanya untuk tipe data biasa yang kecil.
  '''),
], [
  Q(('How does a type implement a trait?', 'Bagaimana sebuah tipe mengimplementasikan trait?'),
    [('`impl Trait for Type { … }`', '`impl Trait for Type { … }`'), ('`class Type implements Trait`', '`class Type implements Trait`'), ('Automatically', 'Otomatis')], 0,
    ('Implementations are explicit in Rust.', 'Implementasi bersifat eksplisit di Rust.')),
  Q(('What does `T: PartialOrd` in `fn largest<T: PartialOrd>` allow?', 'Apa yang diizinkan `T: PartialOrd` di `fn largest<T: PartialOrd>`?'),
    [('Comparing T values with `>`', 'Membandingkan nilai T dengan `>`'), ('Printing T', 'Mencetak T'), ('Cloning T', 'Meng-clone T')], 0,
    ('The bound unlocks the operation.', 'Bound-nya membuka operasi itu.')),
  Q(('When do you need `Box<dyn Trait>`?', 'Kapan kamu butuh `Box<dyn Trait>`?'),
    [('To store different types behind one trait in one collection', 'Untuk menyimpan tipe berbeda di balik satu trait dalam satu koleksi'), ('For every generic function', 'Untuk setiap fungsi generic'), ('Never', 'Tidak pernah')], 0,
    ('Generics need one concrete type per use.', 'Generic butuh satu tipe konkret per pemakaian.')),
  Q(('What is monomorphisation?', 'Apa itu monomorfisasi?'),
    [('Run-time type checks', 'Pemeriksaan tipe saat berjalan'), ('Generating a specialised copy of generic code per type', 'Membuat salinan khusus kode generic per tipe'), ('A memory leak', 'Kebocoran memori')], 1,
    ('It is why generics have no run-time cost.', 'Itulah sebabnya generic tidak berbiaya saat berjalan.')),
])
