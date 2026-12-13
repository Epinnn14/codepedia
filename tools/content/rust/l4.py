import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from rsutil import RS
L = 'rust'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('Result and Option instead of exceptions, the ? operator, your own error enum with Display, converting errors with From, Box<dyn Error>, and panics for bugs.',
   'Result dan Option sebagai pengganti exception, operator ?, enum error buatan sendiri dengan Display, mengonversi error dengan From, Box<dyn Error>, dan panic untuk bug.'),
  30, [
  M('''
  ## Result instead of exceptions

  Rust has no exceptions. A function that can fail returns `Result<T, E>`: either `Ok(value)` or `Err(error)`. A value that may be absent is an `Option<T>`: `Some(value)` or `None`. The compiler will not let you use the `T` inside without handling the other case, so a forgotten error check is a compile error rather than a crash in production.
  ''', '''
  ## Result sebagai pengganti exception

  Rust tidak punya exception. Fungsi yang bisa gagal mengembalikan `Result<T, E>`: `Ok(nilai)` atau `Err(error)`. Nilai yang mungkin tidak ada adalah `Option<T>`: `Some(nilai)` atau `None`. Compiler tidak mengizinkanmu memakai `T` di dalamnya tanpa menangani kasus lainnya, sehingga lupa memeriksa error menjadi error kompilasi, bukan crash di produksi.
  '''),
  D('exception-flow'),
  R(RS('''
  fn parse_age(text: &str) -> Result<u32, String> {
      let n: u32 = match text.trim().parse() {
          Ok(n) => n,
          Err(e) => return Err(format!("age {text:?}: {e}")),
      };
      if n > 150 {
          return Err(format!("age {n} out of range"));
      }
      Ok(n)
  }

  fn main() {
      for input in ["42", "abc", "200", "-3"] {
          match parse_age(input) {
              Ok(age) => println!("ok {age}"),
              Err(msg) => println!("error: {msg}"),
          }
      }
      println!("{}", parse_age("x").unwrap_or(0));
      println!("{}", parse_age("7").is_ok());
  }
  ''')),
  M('''
  ## The ? operator

  Writing `match` around every call gets long. `expr?` means: if `expr` is `Ok(v)` (or `Some(v)`), continue with `v`; otherwise return the error from the current function right now. The function must itself return a `Result` (or `Option`) for `?` to work.
  ''', '''
  ## Operator ?

  Menulis `match` di sekitar setiap pemanggilan menjadi panjang. `expr?` berarti: jika `expr` adalah `Ok(v)` (atau `Some(v)`), lanjutkan dengan `v`; jika tidak, kembalikan error-nya dari fungsi saat ini juga. Fungsinya sendiri harus mengembalikan `Result` (atau `Option`) agar `?` bekerja.
  '''),
  R(RS('''
  use std::num::ParseIntError;

  fn sum_line(line: &str) -> Result<i64, ParseIntError> {
      let mut total = 0;
      for part in line.split(',') {
          total += part.trim().parse::<i64>()?;
      }
      Ok(total)
  }

  fn first_even(values: &[i64]) -> Option<i64> {
      let v = values.iter().find(|v| *v % 2 == 0)?;
      Some(v * 10)
  }

  fn main() {
      println!("{:?}", sum_line("1, 2, 3"));
      println!("{:?}", sum_line("1, two, 3"));
      println!("{:?} {:?}", first_even(&[3, 4, 5]), first_even(&[1, 3]));
  }
  ''')),
  M('''
  ## Your own error type

  A `String` error is fine for small programs, but callers cannot tell kinds of failure apart. An `enum` lists each kind, can carry details, and implements `Display` (for the message) and `std::error::Error`. Implementing `From<OtherError>` lets `?` convert library errors into yours automatically.
  ''', '''
  ## Tipe error buatan sendiri

  Error berupa `String` cukup untuk program kecil, tetapi pemanggil tidak bisa membedakan jenis kegagalan. Sebuah `enum` mendaftar setiap jenis, bisa membawa detail, dan mengimplementasikan `Display` (untuk pesannya) serta `std::error::Error`. Mengimplementasikan `From<ErrorLain>` membuat `?` otomatis mengonversi error pustaka menjadi error milikmu.
  '''),
  R(RS('''
  use std::fmt;
  use std::num::ParseIntError;

  #[derive(Debug)]
  enum OrderError {
      BadQuantity(ParseIntError),
      OutOfStock { item: String, left: u32 },
  }

  impl fmt::Display for OrderError {
      fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
          match self {
              OrderError::BadQuantity(e) => write!(f, "bad quantity: {e}"),
              OrderError::OutOfStock { item, left } => write!(f, "only {left} {item} left"),
          }
      }
  }

  impl std::error::Error for OrderError {}

  impl From<ParseIntError> for OrderError {
      fn from(e: ParseIntError) -> Self {
          OrderError::BadQuantity(e)
      }
  }

  fn order(item: &str, qty_text: &str, stock: u32) -> Result<u32, OrderError> {
      let qty: u32 = qty_text.parse()?;
      if qty > stock {
          return Err(OrderError::OutOfStock { item: item.to_string(), left: stock });
      }
      Ok(stock - qty)
  }

  fn main() {
      for (item, qty) in [("rice", "3"), ("rice", "x"), ("salt", "9")] {
          match order(item, qty, 5) {
              Ok(left) => println!("{item}: {left} left"),
              Err(OrderError::OutOfStock { left, .. }) if left == 0 => println!("sold out"),
              Err(e) => println!("{item}: {e}"),
          }
      }
  }
  ''')),
  M('''
  The `match` can single out one kind of error (with a guard, here) and print the rest through `Display`.

  ## Box<dyn Error> for applications

  When you only need to report an error, not inspect it, return `Result<T, Box<dyn std::error::Error>>`. Any error type converts into it with `?`, and `"text".into()` makes one from a string. `main` may return such a `Result` too; an `Err` is printed to stderr and the program exits with code 1.
  ''', '''
  `match` bisa memilih satu jenis error (di sini dengan guard) dan mencetak sisanya lewat `Display`.

  ## Box<dyn Error> untuk aplikasi

  Ketika kamu hanya perlu melaporkan error, bukan memeriksanya, kembalikan `Result<T, Box<dyn std::error::Error>>`. Tipe error apa pun terkonversi ke sana dengan `?`, dan `"teks".into()` membuatnya dari string. `main` juga boleh mengembalikan `Result` seperti itu; `Err` dicetak ke stderr dan program keluar dengan kode 1.
  '''),
  R(RS('''
  use std::error::Error;

  fn average(text: &str) -> Result<f64, Box<dyn Error>> {
      let mut nums = Vec::new();
      for part in text.split_whitespace() {
          nums.push(part.parse::<f64>()?);
      }
      if nums.is_empty() {
          return Err("no numbers".into());
      }
      Ok(nums.iter().sum::<f64>() / nums.len() as f64)
  }

  fn main() {
      for text in ["4 8 9", "", "1 x"] {
          match average(text) {
              Ok(avg) => println!("{avg:.2}"),
              Err(e) => println!("error: {e}"),
          }
      }
  }
  ''')),
  M('''
  ## Panics are for bugs

  `panic!` stops the program with a message: use it for situations that mean the code itself is wrong. `unwrap()` and `expect("why")` panic on `Err`/`None`; they are fine in quick scripts and tests, or where failure truly cannot happen, and `expect` documents why. Index out of range, integer overflow in debug builds and division by zero also panic.
  ''', '''
  ## Panic untuk bug

  `panic!` menghentikan program dengan sebuah pesan: pakai untuk situasi yang berarti kodenya sendiri salah. `unwrap()` dan `expect("alasan")` panic pada `Err`/`None`; keduanya wajar di skrip singkat dan tes, atau ketika kegagalan memang tidak mungkin terjadi, dan `expect` mendokumentasikan alasannya. Indeks di luar jangkauan, overflow bilangan bulat di build debug, dan pembagian dengan nol juga panic.
  '''),
  R(RS('''
  fn main() {
      let port: u16 = "8080".parse().expect("port is a constant");
      println!("port {port}");
      let scores = vec![90, 75];
      println!("before");
      let third = scores[2];
      println!("never printed {third}");
  }
  ''')),
  M('''
  The panic message goes to stderr and names the file and line. Prefer `get(2)` or a `Result` when the input comes from outside your program.
  ''', '''
  Pesan panic masuk ke stderr dan menyebut file serta barisnya. Utamakan `get(2)` atau `Result` ketika masukannya berasal dari luar programmu.
  '''),
], [
  Q(('What does `value?` do when value is `Err(e)`?', 'Apa yang dilakukan `value?` ketika value berisi `Err(e)`?'),
    [('Panics', 'Panic'), ('Returns the error from the current function', 'Mengembalikan error dari fungsi saat ini'), ('Ignores it', 'Mengabaikannya')], 1,
    ('It converts the error with From if needed.', 'Ia mengonversi error-nya dengan From bila perlu.')),
  Q(('Why implement `From<ParseIntError>` for your error enum?', 'Mengapa mengimplementasikan `From<ParseIntError>` untuk enum error-mu?'),
    [('So `?` converts parse errors automatically', 'Agar `?` mengonversi error parse secara otomatis'), ('To print it', 'Untuk mencetaknya'), ('It is required for every enum', 'Wajib untuk setiap enum')], 0,
    ('Display handles printing.', 'Display menangani pencetakan.')),
  Q(('When is `panic!` the right tool?', 'Kapan `panic!` alat yang tepat?'),
    [('For bad user input', 'Untuk masukan pengguna yang salah'), ('For a bug, a state the code should never reach', 'Untuk bug, keadaan yang seharusnya tidak pernah dicapai kode'), ('For every error', 'Untuk setiap error')], 1,
    ('Expected failures return Result.', 'Kegagalan yang bisa diduga mengembalikan Result.')),
  Q(('What does `Box<dyn Error>` let a function return?', 'Apa yang bisa dikembalikan fungsi dengan `Box<dyn Error>`?'),
    [('Any error type', 'Tipe error apa pun'), ('Only strings', 'Hanya string'), ('Only IO errors', 'Hanya error IO')], 0,
    ('Good for applications that just report errors.', 'Cocok untuk aplikasi yang hanya melaporkan error.')),
])

lesson(L, 'modules', ('Modules and packages', 'Modul dan paket'),
  ('Modules with mod, privacy with pub, paths with use, self and super, splitting into files, crates and Cargo.toml, and dependencies from crates.io.',
   'Modul dengan mod, privasi dengan pub, path dengan use, self dan super, memecah ke beberapa file, crate dan Cargo.toml, serta dependensi dari crates.io.'),
  20, [
  M('''
  ## Modules

  A `mod name { … }` block groups related code and creates a namespace. Items inside are **private** by default: only the module and its children can see them. Mark items `pub` to export them. A `pub struct` with private fields can only be built through its public functions, which is how Rust enforces invariants.
  ''', '''
  ## Modul

  Blok `mod nama { … }` mengelompokkan kode yang berkaitan dan membuat namespace. Item di dalamnya **privat** secara bawaan: hanya modul itu dan anak-anaknya yang bisa melihatnya. Tandai item dengan `pub` untuk mengekspornya. `pub struct` dengan field privat hanya bisa dibuat lewat fungsi publiknya, dan dengan cara itulah Rust menjaga invarian.
  '''),
  R(RS('''
  mod shop {
      pub mod money {
          pub fn rupiah(n: u64) -> String {
              let digits = n.to_string();
              let mut out = String::new();
              for (i, ch) in digits.chars().enumerate() {
                  if i > 0 && (digits.len() - i) % 3 == 0 {
                      out.push('.');
                  }
                  out.push(ch);
              }
              format!("Rp{out}")
          }
      }

      pub struct Cart {
          items: Vec<(String, u64)>,
      }

      impl Cart {
          pub fn new() -> Self {
              Cart { items: Vec::new() }
          }
          pub fn add(&mut self, name: &str, price: u64) {
              self.items.push((name.to_string(), price));
          }
          pub fn total(&self) -> u64 {
              self.items.iter().map(|(_, p)| p).sum()
          }
          pub fn summary(&self) -> String {
              format!("{} items, {}", self.items.len(), money::rupiah(self.total()))
          }
      }
  }

  use shop::money::rupiah;
  use shop::Cart;

  fn main() {
      let mut cart = Cart::new();
      cart.add("rice", 65_000);
      cart.add("oil", 38_500);
      println!("{}", cart.summary());
      println!("{}", rupiah(1_250_000));
      // cart.items.clear(); // error: field `items` is private
  }
  ''')),
  M('''
  ## Paths and use

  Items are named by paths: `crate::shop::Cart` from the crate root, `self::` from the current module, `super::` from the parent. `use` brings a path into scope so you can write the short name; `use std::collections::{HashMap, HashSet};` imports several at once, and `as` renames.
  ''', '''
  ## Path dan use

  Item dinamai dengan path: `crate::shop::Cart` dari akar crate, `self::` dari modul saat ini, `super::` dari induknya. `use` membawa sebuah path ke dalam cakupan sehingga kamu bisa menulis nama pendeknya; `use std::collections::{HashMap, HashSet};` mengimpor beberapa sekaligus, dan `as` mengganti nama.
  '''),
  R(RS('''
  use std::collections::BTreeMap as Sorted;
  use std::fmt::Write;

  mod grading {
      const PASS: u32 = 70;

      pub fn letter(score: u32) -> char {
          match score {
              90.. => 'A',
              80..=89 => 'B',
              s if s >= PASS => 'C',
              _ => 'D',
          }
      }

      pub mod report {
          pub fn line(name: &str, score: u32) -> String {
              format!("{name}: {} ({})", score, super::letter(score))
          }
      }
  }

  fn main() {
      let mut scores = Sorted::new();
      scores.insert("Budi", 68);
      scores.insert("Ana", 91);
      let mut out = String::new();
      for (name, score) in &scores {
          writeln!(out, "{}", grading::report::line(name, *score)).unwrap();
      }
      print!("{out}");
  }
  ''')),
  M('''
  ## Files, crates and Cargo

  In a real project each module usually lives in its own file. `mod shop;` in `main.rs` tells the compiler to read `src/shop.rs` (or `src/shop/mod.rs`). A **crate** is one compilation unit, a binary (`src/main.rs`) or a library (`src/lib.rs`); a **package** is a folder with a `Cargo.toml` that builds one or more crates.
  ''', '''
  ## File, crate, dan Cargo

  Di proyek nyata setiap modul biasanya berada di file-nya sendiri. `mod shop;` di `main.rs` memberi tahu compiler untuk membaca `src/shop.rs` (atau `src/shop/mod.rs`). **Crate** adalah satu unit kompilasi, berupa biner (`src/main.rs`) atau pustaka (`src/lib.rs`); **package** adalah folder dengan `Cargo.toml` yang membangun satu crate atau lebih.
  '''),
  S('''
  my_shop/
  ├── Cargo.toml
  └── src/
      ├── main.rs      // mod shop;  use shop::Cart;
      ├── shop.rs      // pub mod money;  pub struct Cart …
      └── shop/
          └── money.rs // pub fn rupiah(…)
  ''', 'text'),
  M('''
  Dependencies from [crates.io](https://crates.io) go in `Cargo.toml`, and `cargo add serde` writes the line for you. `cargo build`, `cargo run` and `cargo test` download, compile and run everything. The browser runner here compiles a single `main.rs` without external crates, so the examples use only the standard library.
  ''', '''
  Dependensi dari [crates.io](https://crates.io) ditulis di `Cargo.toml`, dan `cargo add serde` menuliskan barisnya untukmu. `cargo build`, `cargo run`, dan `cargo test` mengunduh, mengompilasi, dan menjalankan semuanya. Runner di browser ini mengompilasi satu `main.rs` tanpa crate eksternal, jadi contohnya hanya memakai pustaka standar.
  '''),
  S('''
  [package]
  name = "my_shop"
  version = "0.1.0"
  edition = "2021"

  [dependencies]
  serde = { version = "1", features = ["derive"] }
  ''', 'toml'),
], [
  Q(('What is the default visibility of an item inside `mod`?', 'Apa visibilitas bawaan sebuah item di dalam `mod`?'),
    [('Public', 'Publik'), ('Private to the module and its children', 'Privat bagi modul itu dan anak-anaknya'), ('Visible to the whole crate', 'Terlihat oleh seluruh crate')], 1,
    ('Use `pub` to export.', 'Pakai `pub` untuk mengekspor.')),
  Q(('What does `super::letter` refer to?', 'Apa yang dirujuk `super::letter`?'),
    [('`letter` in the parent module', '`letter` di modul induk'), ('A superclass method', 'Method superclass'), ('The crate root', 'Akar crate')], 0,
    ('`crate::` starts at the root.', '`crate::` dimulai dari akar.')),
  Q(('Where does `mod shop;` in main.rs look for code?', 'Di mana `mod shop;` di main.rs mencari kode?'),
    [('`src/shop.rs` or `src/shop/mod.rs`', '`src/shop.rs` atau `src/shop/mod.rs`'), ('crates.io', 'crates.io'), ('Cargo.toml', 'Cargo.toml')], 0,
    ('Declaring the module pulls in the file.', 'Mendeklarasikan modul menarik file-nya.')),
  Q(('Why keep struct fields private behind `pub fn`s?', 'Mengapa field struct dibuat privat di balik `pub fn`?'),
    [('Speed', 'Kecepatan'), ('So outside code cannot break the type’s invariants', 'Agar kode luar tidak bisa merusak invarian tipe itu'), ('It is required', 'Wajib')], 1,
    ('Only the module’s functions can change them.', 'Hanya fungsi modul itu yang bisa mengubahnya.')),
])

lesson(L, 'files', ('Files and data formats', 'File dan format data'),
  ('Reading and writing whole files, appending with OpenOptions, reading line by line with BufReader, handling io::Error, and parsing CSV-like text into structs.',
   'Membaca dan menulis file utuh, menambahkan dengan OpenOptions, membaca baris demi baris dengan BufReader, menangani io::Error, dan mem-parse teks mirip CSV menjadi struct.'),
  25, [
  M('''
  ## Whole files

  `std::fs::write(path, contents)` creates or replaces a file; `std::fs::read_to_string(path)` reads it back as a `String`. Both return `io::Result`, so missing files and permission problems are ordinary `Err` values.
  ''', '''
  ## File utuh

  `std::fs::write(path, isi)` membuat atau mengganti sebuah file; `std::fs::read_to_string(path)` membacanya kembali sebagai `String`. Keduanya mengembalikan `io::Result`, sehingga file yang tidak ada dan masalah izin adalah nilai `Err` biasa.
  '''),
  R(RS('''
  use std::fs;
  use std::io;

  fn main() -> io::Result<()> {
      fs::write("notes.txt", "buy rice\\ncall Budi\\n")?;
      let text = fs::read_to_string("notes.txt")?;
      print!("{text}");
      println!("{} lines, {} bytes", text.lines().count(), text.len());

      match fs::read_to_string("missing.txt") {
          Ok(_) => println!("found"),
          Err(e) => println!("{:?}", e.kind()),
      }
      fs::remove_file("notes.txt")?;
      println!("exists: {}", fs::metadata("notes.txt").is_ok());
      Ok(())
  }
  ''')),
  M('''
  `e.kind()` returns an `io::ErrorKind` such as `NotFound` or `PermissionDenied`, which is what code should match on; the full message (`{e}`) differs between operating systems.

  ## Appending and writing in pieces

  `OpenOptions` chooses how to open: `.append(true).create(true)` adds to the end and creates the file if needed. A `File` implements `Write`, so `writeln!(file, …)` works. Wrap it in a `BufWriter` when writing many small pieces, so they are sent to the disk in large batches.
  ''', '''
  `e.kind()` mengembalikan `io::ErrorKind` seperti `NotFound` atau `PermissionDenied`, dan itulah yang sebaiknya di-match oleh kode; pesan lengkapnya (`{e}`) berbeda antar sistem operasi.

  ## Menambahkan dan menulis sedikit demi sedikit

  `OpenOptions` memilih cara membuka: `.append(true).create(true)` menambahkan ke akhir dan membuat file bila perlu. `File` mengimplementasikan `Write`, jadi `writeln!(file, …)` bisa dipakai. Bungkus dengan `BufWriter` saat menulis banyak potongan kecil, agar dikirim ke disk dalam kelompok besar.
  '''),
  R(RS('''
  use std::fs::{self, File, OpenOptions};
  use std::io::{self, BufRead, BufReader, BufWriter, Write};

  fn log(line: &str) -> io::Result<()> {
      let mut file = OpenOptions::new().append(true).create(true).open("app.log")?;
      writeln!(file, "{line}")
  }

  fn main() -> io::Result<()> {
      let _ = fs::remove_file("app.log");
      log("start")?;
      log("load 3 items")?;
      log("stop")?;

      let reader = BufReader::new(File::open("app.log")?);
      for (n, line) in reader.lines().enumerate() {
          println!("{}: {}", n + 1, line?);
      }

      let mut out = BufWriter::new(File::create("squares.txt")?);
      for i in 1..=5 {
          write!(out, "{} ", i * i)?;
      }
      out.flush()?;
      println!("{}", fs::read_to_string("squares.txt")?.trim_end());
      Ok(())
  }
  ''')),
  M('''
  `BufReader::lines()` yields `io::Result<String>` for each line, without the newline, and reads the file a block at a time, so it works for files larger than memory. Call `flush()` on a `BufWriter` to surface any write error; otherwise errors at drop time are silently ignored.

  ## Parsing structured text

  Without external crates, simple formats are parsed by splitting lines and fields. For real CSV (quotes, commas inside fields) or JSON, the `csv` and `serde_json` crates are the standard choice.
  ''', '''
  `BufReader::lines()` menghasilkan `io::Result<String>` untuk setiap baris, tanpa newline, dan membaca file per blok, sehingga bisa dipakai untuk file yang lebih besar dari memori. Panggil `flush()` pada `BufWriter` agar error penulisan terlihat; jika tidak, error saat drop diabaikan begitu saja.

  ## Mem-parse teks terstruktur

  Tanpa crate eksternal, format sederhana di-parse dengan memecah baris dan field. Untuk CSV sungguhan (tanda kutip, koma di dalam field) atau JSON, crate `csv` dan `serde_json` adalah pilihan standar.
  '''),
  R(RS('''
  #[derive(Debug)]
  struct Sale {
      item: String,
      qty: u32,
      price: u64,
  }

  fn parse(text: &str) -> Result<Vec<Sale>, String> {
      let mut sales = Vec::new();
      for (n, line) in text.lines().enumerate().skip(1) {
          let fields: Vec<&str> = line.split(',').map(str::trim).collect();
          let [item, qty, price] = fields[..] else {
              return Err(format!("line {}: expected 3 fields", n + 1));
          };
          let qty = qty.parse().map_err(|_| format!("line {}: bad qty {qty:?}", n + 1))?;
          let price = price.parse().map_err(|_| format!("line {}: bad price", n + 1))?;
          sales.push(Sale { item: item.to_string(), qty, price });
      }
      Ok(sales)
  }

  fn main() {
      let csv = "item,qty,price\\ntea,2,5000\\ncake,1,18000\\nrice, 3 ,12000";
      match parse(csv) {
          Ok(sales) => {
              for s in &sales {
                  println!("{:<5}{:>3} x {:>6}", s.item, s.qty, s.price);
              }
              let total: u64 = sales.iter().map(|s| s.qty as u64 * s.price).sum();
              println!("total {total}");
          }
          Err(e) => println!("{e}"),
      }
      println!("{:?}", parse("h\\ntea,x,1").map(|v| v.len()));
      println!("{:?}", parse("h\\ntea,1").map(|v| v.len()));
  }
  ''')),
  M('''
  `let [a, b, c] = fields[..] else { … };` is a **let-else**: it destructures when the slice has exactly three items and otherwise runs the block, which must leave the function. `map_err` turns a parse error into the message we want before `?` returns it.
  ''', '''
  `let [a, b, c] = fields[..] else { … };` adalah **let-else**: ia men-destructure ketika slice-nya berisi tepat tiga item dan selain itu menjalankan bloknya, yang harus keluar dari fungsi. `map_err` mengubah error parse menjadi pesan yang kita inginkan sebelum `?` mengembalikannya.
  '''),
], [
  Q(('What does `fs::read_to_string` return?', 'Apa yang dikembalikan `fs::read_to_string`?'),
    [('`String`', '`String`'), ('`io::Result<String>`', '`io::Result<String>`'), ('`Option<String>`', '`Option<String>`')], 1,
    ('Missing files are Err values.', 'File yang tidak ada adalah nilai Err.')),
  Q(('How do you add lines to the end of an existing file?', 'Bagaimana menambahkan baris ke akhir file yang sudah ada?'),
    [('`fs::write`', '`fs::write`'), ('`OpenOptions::new().append(true)`', '`OpenOptions::new().append(true)`'), ('`File::create`', '`File::create`')], 1,
    ('write and create replace the contents.', 'write dan create mengganti isinya.')),
  Q(('Why match on `e.kind()` rather than the message?', 'Mengapa match pada `e.kind()` dan bukan pada pesannya?'),
    [('The kind is stable; the message differs between systems', 'Kind-nya stabil; pesannya berbeda antar sistem'), ('Messages are empty', 'Pesannya kosong'), ('It is faster', 'Lebih cepat')], 0,
    ('ErrorKind::NotFound is the same everywhere.', 'ErrorKind::NotFound sama di mana-mana.')),
  Q(('Why call `flush()` on a BufWriter?', 'Mengapa memanggil `flush()` pada BufWriter?'),
    [('To read the file', 'Untuk membaca file'), ('To write the buffer now and see any error', 'Untuk menulis buffer sekarang dan melihat error apa pun'), ('It deletes the file', 'Ia menghapus file')], 1,
    ('Errors during drop are ignored.', 'Error saat drop diabaikan.')),
])

lesson(L, 'functional', ('Functional programming', 'Pemrograman fungsional'),
  ('Closures and what they capture, the Fn, FnMut and FnOnce traits, iterator adapters like map, filter and fold, laziness, collect, and returning closures.',
   'Closure dan apa yang ditangkapnya, trait Fn, FnMut, dan FnOnce, adaptor iterator seperti map, filter, dan fold, sifat malas, collect, dan mengembalikan closure.'),
  30, [
  M('''
  ## Closures

  A closure `|x| x * 2` is an anonymous function that can **capture** variables from where it is written. Rust picks the least powerful capture that works: borrow, mutable borrow, or move. Each closure implements one of three traits:

  - `Fn`: only reads what it captured, callable many times.
  - `FnMut`: changes captured state, so the caller must hold it mutably.
  - `FnOnce`: consumes what it captured, callable once.

  `move |…|` forces the closure to take ownership, which is needed when it outlives the current function.
  ''', '''
  ## Closure

  Closure `|x| x * 2` adalah fungsi anonim yang bisa **menangkap** variabel dari tempat ia ditulis. Rust memilih cara tangkap paling lemah yang cukup: pinjam, pinjam untuk diubah, atau pindahkan. Setiap closure mengimplementasikan salah satu dari tiga trait:

  - `Fn`: hanya membaca yang ditangkapnya, bisa dipanggil berkali-kali.
  - `FnMut`: mengubah state yang ditangkap, sehingga pemanggil harus memegangnya secara mutable.
  - `FnOnce`: menghabiskan yang ditangkapnya, hanya bisa dipanggil sekali.

  `move |…|` memaksa closure mengambil kepemilikan, yang dibutuhkan ketika closure hidup lebih lama dari fungsi saat ini.
  '''),
  R(RS('''
  fn apply_twice(f: impl Fn(i32) -> i32, x: i32) -> i32 {
      f(f(x))
  }

  fn make_adder(n: i32) -> impl Fn(i32) -> i32 {
      move |x| x + n
  }

  fn make_counter() -> impl FnMut() -> u32 {
      let mut count = 0;
      move || {
          count += 1;
          count
      }
  }

  fn main() {
      let tax = 11;
      let with_tax = |price: i32| price + price * tax / 100;
      println!("{}", with_tax(10_000));
      println!("{}", apply_twice(|x| x * 3, 2));
      let add5 = make_adder(5);
      println!("{}", apply_twice(&add5, 1));

      let mut next = make_counter();
      println!("{} {} {}", next(), next(), next());

      let name = String::from("Rina");
      let greet = move || format!("hi {name}");
      println!("{}", greet());
  }
  ''')),
  M('''
  ## Iterator pipelines

  `iter()` borrows each element, `into_iter()` takes ownership, `iter_mut()` lends each element mutably. Adapters such as `map`, `filter`, `enumerate`, `zip`, `take`, `skip`, `chain` build a pipeline; **nothing runs** until a consumer such as `collect`, `sum`, `count`, `fold`, `for` or `any` pulls items through. The compiler turns the pipeline into a loop as fast as a hand-written one.
  ''', '''
  ## Pipeline iterator

  `iter()` meminjam setiap elemen, `into_iter()` mengambil kepemilikan, `iter_mut()` meminjamkan setiap elemen agar bisa diubah. Adaptor seperti `map`, `filter`, `enumerate`, `zip`, `take`, `skip`, `chain` membangun pipeline; **tidak ada yang berjalan** sampai konsumen seperti `collect`, `sum`, `count`, `fold`, `for`, atau `any` menarik item melewatinya. Compiler mengubah pipeline itu menjadi loop yang secepat loop yang ditulis tangan.
  '''),
  D('pipeline'),
  R(RS('''
  fn main() {
      let prices = [12_000, 5_000, 18_000, 7_500, 30_000];
      let cheap: Vec<i32> = prices.iter().copied().filter(|&p| p < 15_000).collect();
      let total: i32 = prices.iter().sum();
      let doubled: Vec<i32> = prices.iter().map(|p| p * 2).take(2).collect();
      println!("{cheap:?} {total} {doubled:?}");

      let max_pos = prices.iter().enumerate().max_by_key(|(_, p)| **p).map(|(i, _)| i);
      println!("{max_pos:?} {} {}", prices.iter().any(|&p| p > 25_000), prices.iter().all(|&p| p > 0));

      let names = ["Ana", "Budi", "Cici"];
      let ages = [21, 34, 28];
      let joined: Vec<String> = names.iter().zip(ages).map(|(n, a)| format!("{n}:{a}")).collect();
      println!("{}", joined.join(", "));

      let product = (1..=5).fold(1u64, |acc, n| acc * n);
      let evens: Vec<u32> = (1..).filter(|n| n % 2 == 0).take(4).collect();
      println!("{product} {evens:?}");
  }
  ''')),
  M('''
  `(1..)` is infinite, which is fine because `take(4)` stops pulling after four items. `max_by_key` returns the **last** maximum when there are ties; `min_by_key` returns the first minimum.

  ## Collect into anything

  `collect()` builds whichever collection the type annotation asks for: `Vec`, `String`, `HashMap`, `BTreeMap`, `HashSet`. Collecting an iterator of `Result`s into `Result<Vec<_>, _>` stops at the first error, which is a neat way to parse a whole list.
  ''', '''
  `(1..)` tidak berujung, dan itu tidak masalah karena `take(4)` berhenti menarik setelah empat item. `max_by_key` mengembalikan maksimum **terakhir** ketika ada nilai sama; `min_by_key` mengembalikan minimum pertama.

  ## Collect ke apa saja

  `collect()` membangun koleksi apa pun yang diminta anotasi tipenya: `Vec`, `String`, `HashMap`, `BTreeMap`, `HashSet`. Mengumpulkan iterator berisi `Result` ke dalam `Result<Vec<_>, _>` berhenti pada error pertama, cara yang rapi untuk mem-parse seluruh daftar.
  '''),
  R(RS('''
  use std::collections::BTreeMap;

  fn main() {
      let words = ["apple", "avocado", "banana", "blueberry", "cherry"];
      let by_letter: BTreeMap<char, usize> = words.iter().fold(BTreeMap::new(), |mut m, w| {
          *m.entry(w.chars().next().unwrap()).or_insert(0) += 1;
          m
      });
      println!("{by_letter:?}");

      let initials: String = words.iter().map(|w| w.chars().next().unwrap().to_ascii_uppercase()).collect();
      println!("{initials}");

      let good: Result<Vec<i32>, _> = "3 1 4".split(' ').map(str::parse::<i32>).collect();
      let bad: Result<Vec<i32>, _> = "3 x 4".split(' ').map(str::parse::<i32>).collect();
      println!("{good:?} {}", bad.is_err());

      let mut scores = vec![70, 85, 90];
      scores.iter_mut().for_each(|s| *s += 5);
      let (pass, fail): (Vec<i32>, Vec<i32>) = scores.into_iter().partition(|&s| s >= 80);
      println!("{pass:?} {fail:?}");
  }
  ''')),
  M('''
  ## Storing closures

  Every closure has its own unnamed type, so a collection of different closures stores them as `Box<dyn Fn(…) -> …>`. Plain functions coerce to the same type.
  ''', '''
  ## Menyimpan closure

  Setiap closure punya tipe tanpa nama miliknya sendiri, jadi koleksi berisi closure yang berbeda menyimpannya sebagai `Box<dyn Fn(…) -> …>`. Fungsi biasa juga bisa dikonversi ke tipe yang sama.
  '''),
  R(RS('''
  fn shout(s: &str) -> String {
      s.to_uppercase()
  }

  fn main() {
      let suffix = String::from("!");
      let steps: Vec<(&str, Box<dyn Fn(&str) -> String>)> = vec![
          ("trim", Box::new(|s| s.trim().to_string())),
          ("shout", Box::new(shout)),
          ("excite", Box::new(move |s| format!("{s}{suffix}"))),
      ];
      let mut text = String::from("  hello rust ");
      for (name, step) in &steps {
          text = step(&text);
          println!("{name:<6} -> {text:?}");
      }
  }
  ''')),
], [
  Q(('Which trait does a closure that changes a captured counter implement?', 'Trait apa yang diimplementasikan closure yang mengubah counter yang ditangkapnya?'),
    [('`Fn`', '`Fn`'), ('`FnMut`', '`FnMut`'), ('None', 'Tidak ada')], 1,
    ('Fn only reads.', 'Fn hanya membaca.')),
  Q(('When does `prices.iter().map(f)` call `f`?', 'Kapan `prices.iter().map(f)` memanggil `f`?'),
    [('Immediately for every item', 'Langsung untuk setiap item'), ('Only when a consumer like collect or sum pulls items', 'Hanya ketika konsumen seperti collect atau sum menarik item'), ('Never', 'Tidak pernah')], 1,
    ('Iterators are lazy.', 'Iterator bersifat malas.')),
  Q(('What does collecting `Iterator<Item = Result<i32, E>>` into `Result<Vec<i32>, E>` do on an error?', 'Apa yang terjadi saat mengumpulkan `Iterator<Item = Result<i32, E>>` ke `Result<Vec<i32>, E>` dan ada error?'),
    [('Skips it', 'Melewatinya'), ('Stops and returns that Err', 'Berhenti dan mengembalikan Err itu'), ('Panics', 'Panic')], 1,
    ('All-or-nothing parsing.', 'Parsing semua-atau-tidak-sama-sekali.')),
  Q(('Why does `make_adder` use `move |x| x + n`?', 'Mengapa `make_adder` memakai `move |x| x + n`?'),
    [('The closure outlives the function, so it must own n', 'Closure hidup lebih lama dari fungsinya, jadi harus memiliki n'), ('For speed', 'Demi kecepatan'), ('Style', 'Gaya')], 0,
    ('Borrowing a local that is gone would not compile.', 'Meminjam variabel lokal yang sudah hilang tidak akan terkompilasi.')),
])
