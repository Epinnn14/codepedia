import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from rsutil import RS
L = 'rust'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('Formatting with println! and format specifiers, reading lines from stdin, parsing safely, reading until the input ends, and writing to stderr.',
   'Memformat dengan println! dan format specifier, membaca baris dari stdin, mengurai dengan aman, membaca sampai input habis, dan menulis ke stderr.'),
  20, [
  M('''
  ## Output

  `println!` and `print!` write to standard output, `eprintln!` to standard error. Format specifiers go inside the braces: `{:>10}` right-aligns in 10 characters, `{:<10}` left-aligns, `{:.2}` shows two decimals, `{:?}` uses the Debug form, `{:#?}` pretty-prints it.
  ''', '''
  ## Output

  `println!` dan `print!` menulis ke standard output, `eprintln!` ke standard error. Format specifier ditulis di dalam kurung kurawal: `{:>10}` rata kanan dalam 10 karakter, `{:<10}` rata kiri, `{:.2}` menampilkan dua desimal, `{:?}` memakai bentuk Debug, `{:#?}` mencetaknya dengan rapi.
  '''),
  R(RS('''
  fn main() {
      let items = [("Coffee", 18000), ("Croissant", 22500), ("Water", 5000)];
      let mut total = 0;
      for (name, price) in items {
          println!("{name:<10}{price:>8}");
          total += price;
      }
      println!("{:<10}{:>8}", "Total", total);
      println!("{:?}", items[0]);
      println!("{:.1}%", 11.0);
  }
  ''')),
  M('''
  ## Reading a line

  `std::io::stdin().read_line(&mut buffer)` appends the next line (including its newline) to a `String` and returns how many bytes it read: `0` means the input has ended. The call returns a `Result`, so it is followed by `.unwrap()` or `?` (lesson 13). Trim the newline before parsing.
  ''', '''
  ## Membaca satu baris

  `std::io::stdin().read_line(&mut buffer)` menambahkan baris berikutnya (termasuk karakter baris barunya) ke sebuah `String` dan mengembalikan berapa byte yang dibaca: `0` berarti input sudah habis. Pemanggilannya mengembalikan `Result`, jadi diikuti `.unwrap()` atau `?` (pelajaran 13). Pangkas karakter baris barunya sebelum mengurai.
  '''),
  R(RS('''
  use std::io;

  fn main() {
      let mut name = String::new();
      io::stdin().read_line(&mut name).unwrap();
      let name = name.trim();

      let mut age = String::new();
      io::stdin().read_line(&mut age).unwrap();
      match age.trim().parse::<u32>() {
          Ok(age) => println!("Hi {name}, next year you will be {}", age + 1),
          Err(_) => println!("Hi {name}, '{}' is not an age", age.trim()),
      }
  }
  '''), 'Sari\n24\n'),
  M('''
  `match` on the `Result` handles both outcomes: a valid number, or an error for anything else. Shadowing (`let name = name.trim();`) keeps one clean name for the trimmed text.

  ## Reading until the input ends

  `io::stdin().lines()` is an iterator over all lines, each a `Result<String>`. The loop ends when the input does. For speed with large inputs, `io::stdin().lock()` avoids re-locking on every line, and `read_to_string` reads everything at once.
  ''', '''
  `match` pada `Result` menangani kedua hasil: angka yang sah, atau error untuk lainnya. Shadowing (`let name = name.trim();`) menyimpan satu nama yang rapi untuk teks yang sudah dipangkas.

  ## Membaca sampai input habis

  `io::stdin().lines()` adalah iterator atas semua baris, masing-masing berupa `Result<String>`. Loop berakhir ketika inputnya habis. Untuk kecepatan dengan input besar, `io::stdin().lock()` menghindari penguncian ulang di setiap baris, dan `read_to_string` membaca semuanya sekaligus.
  '''),
  R(RS('''
  use std::io;

  fn main() {
      let mut sum = 0;
      let mut count = 0;
      for line in io::stdin().lines() {
          let line = line.unwrap();
          for word in line.split_whitespace() {
              if let Ok(n) = word.parse::<i64>() {
                  sum += n;
                  count += 1;
              }
          }
      }
      let average = if count > 0 { sum as f64 / count as f64 } else { 0.0 };
      println!("{count} numbers, sum {sum}, average {average:.2}");
  }
  '''), '4 8 15\n16 23\nforty-two 42\n'),
  M('''
  `if let Ok(n) = …` runs the block only when parsing succeeded, a compact way to skip bad words.

  ## Reporting problems

  `eprintln!` writes to standard error, which stays visible when the normal output is redirected to a file. On this page it appears after the normal output.
  ''', '''
  `if let Ok(n) = …` menjalankan bloknya hanya ketika penguraian berhasil, cara ringkas untuk melewati kata yang salah.

  ## Melaporkan masalah

  `eprintln!` menulis ke standard error, yang tetap terlihat ketika output normal dialihkan ke file. Di halaman ini ia muncul setelah output normal.
  '''),
  R(RS('''
  use std::io::{self, Read};

  fn main() {
      let mut input = String::new();
      io::stdin().read_to_string(&mut input).unwrap();
      for line in input.lines() {
          let mut parts = line.split_whitespace();
          let Some(name) = parts.next() else { continue };
          let scores: Result<Vec<u32>, _> = parts.map(|p| p.parse::<u32>()).collect();
          match scores {
              Ok(s) if !s.is_empty() => {
                  let avg = s.iter().sum::<u32>() as f64 / s.len() as f64;
                  println!("{name}: {avg:.1}");
              }
              _ => eprintln!("skipping {name}: not all scores are numbers"),
          }
      }
  }
  '''), 'Sari 85 92 78\nBudi 70 x\nCici 100\n'),
  M('''
  Collecting an iterator of `Result`s into `Result<Vec<_>, _>` stops at the first error, so one bad score rejects the whole line. `let … else` (Rust 1.65) binds a value or leaves the loop iteration.
  ''', '''
  Mengumpulkan iterator berisi `Result` menjadi `Result<Vec<_>, _>` berhenti di error pertama, sehingga satu skor yang salah menolak seluruh baris. `let … else` (Rust 1.65) mengikat sebuah nilai atau meninggalkan putaran loop itu.
  '''),
], [
  Q(('What does `read_line` return at the end of the input?', 'Apa yang dikembalikan `read_line` di akhir input?'),
    [('An error', 'Error'), ('Ok(0)', 'Ok(0)'), ('Ok("")', 'Ok("")')], 1,
    ('Zero bytes read means end of input.', 'Nol byte terbaca berarti input habis.')),
  Q(('Why trim before parsing a line?', 'Mengapa memangkas sebelum mengurai sebuah baris?'),
    [('read_line keeps the newline', 'read_line menyimpan karakter baris baru'), ('For speed', 'Agar cepat'), ('parse requires uppercase', 'parse butuh huruf besar')], 0,
    ('"42\\n" does not parse as a number.', '"42\\n" tidak bisa diurai sebagai angka.')),
  Q(('Which macro writes to standard error?', 'Macro mana yang menulis ke standard error?'),
    [('`println!`', '`println!`'), ('`eprintln!`', '`eprintln!`'), ('`panic!`', '`panic!`')], 1,
    ('Use it for diagnostics.', 'Pakai untuk pesan diagnostik.')),
  Q(('What does `{:>10}` do?', 'Apa yang dilakukan `{:>10}`?'),
    [('Right-aligns in 10 characters', 'Rata kanan dalam 10 karakter'), ('Shows 10 decimals', 'Menampilkan 10 desimal'), ('Prints 10 times', 'Mencetak 10 kali')], 0,
    ('`<` left, `^` centre.', '`<` kiri, `^` tengah.')),
])

lesson(L, 'conditionals', ('Making decisions', 'Percabangan'),
  ('if and else as expressions, match with literals, ranges, guards and bindings, exhaustive matching, Option, and if let and let else.',
   'if dan else sebagai ekspresi, match dengan literal, rentang, guard, dan binding, match yang menyeluruh, Option, serta if let dan let else.'),
  25, [
  M('''
  ## if and else

  Conditions need no parentheses but braces are required, and the condition must be a `bool`. `if` is an expression, so it can produce a value directly.
  ''', '''
  ## if dan else

  Kondisi tidak butuh tanda kurung tetapi kurung kurawal wajib, dan kondisinya harus `bool`. `if` adalah ekspresi, jadi bisa langsung menghasilkan nilai.
  '''),
  R(RS('''
  fn grade(score: u32) -> &'static str {
      if score >= 85 {
          "A"
      } else if score >= 70 {
          "B"
      } else if score >= 55 {
          "C"
      } else {
          "D"
      }
  }

  fn main() {
      for s in [92, 70, 54] {
          println!("{s} {}", grade(s));
      }
  }
  ''')),
  M('''
  ## match

  `match` compares a value against **patterns** from top to bottom and runs the first arm that fits. Patterns can be literals, alternatives (`|`), ranges (`1..=9`), and bindings with a guard (`n if n < 0`). The compiler requires matches to be **exhaustive**: every possible value must be covered, often by a final `_` arm.
  ''', '''
  ## match

  `match` membandingkan sebuah nilai dengan **pola** dari atas ke bawah dan menjalankan lengan pertama yang cocok. Pola bisa berupa literal, alternatif (`|`), rentang (`1..=9`), dan binding dengan guard (`n if n < 0`). Compiler mewajibkan match bersifat **menyeluruh**: setiap kemungkinan nilai harus tercakup, sering dengan lengan `_` di akhir.
  '''),
  R(RS('''
  fn describe(n: i32) -> String {
      match n {
          0 => "zero".to_string(),
          1 | 2 | 3 => "a few".to_string(),
          4..=9 => "several".to_string(),
          x if x < 0 => format!("negative ({x})"),
          _ => "many".to_string(),
      }
  }

  fn main() {
      for n in [0, 2, 7, -4, 100] {
          println!("{n}: {}", describe(n));
      }
      let day = "Sunday";
      let kind = match day {
          "Saturday" | "Sunday" => "weekend",
          _ => "weekday",
      };
      println!("{day} is a {kind}");
  }
  ''')),
  M('''
  Remove the `_` arm from `describe` and the compiler reports exactly which values are not covered (`i32::MIN..=-1` and `10..=i32::MAX`, adjusted for the guard). Exhaustiveness is what makes `match` safe to refactor.

  ## Option: a value or nothing

  Rust has no `null`. A value that may be missing has type `Option<T>`: either `Some(value)` or `None`. You must handle `None` before using the value, usually with `match`, `if let`, or methods such as `unwrap_or`.
  ''', '''
  Hapus lengan `_` dari `describe` dan compiler melaporkan dengan tepat nilai mana yang tidak tercakup (`i32::MIN..=-1` dan `10..=i32::MAX`, disesuaikan dengan guard-nya). Sifat menyeluruh inilah yang membuat `match` aman untuk direfaktor.

  ## Option: sebuah nilai atau tidak ada

  Rust tidak punya `null`. Nilai yang mungkin tidak ada bertipe `Option<T>`: entah `Some(nilai)` atau `None`. Kamu harus menangani `None` sebelum memakai nilainya, biasanya dengan `match`, `if let`, atau method seperti `unwrap_or`.
  '''),
  R(RS('''
  fn find_price(item: &str) -> Option<u32> {
      match item {
          "tea" => Some(5000),
          "cake" => Some(18000),
          _ => None,
      }
  }

  fn main() {
      for item in ["tea", "soup"] {
          match find_price(item) {
              Some(p) => println!("{item} costs {p}"),
              None => println!("no {item} today"),
          }
      }
      if let Some(p) = find_price("cake") {
          println!("cake with tax: {}", p * 111 / 100);
      }
      println!("{}", find_price("soup").unwrap_or(0));
  }
  ''')),
  M('''
  ## let else and early returns

  `let Some(x) = value else { return … };` binds the value or leaves the function. It keeps the normal path unindented, like guard clauses in other languages.
  ''', '''
  ## let else dan kembali lebih awal

  `let Some(x) = nilai else { return … };` mengikat nilainya atau meninggalkan fungsi. Ini menjaga jalur normal tanpa indentasi, seperti guard clause di bahasa lain.
  '''),
  R(RS('''
  fn shipping(zone: &str, kg: f64) -> Result<u32, String> {
      let base = match zone {
          "local" => 10_000,
          "island" => 25_000,
          other => return Err(format!("unknown zone {other}")),
      };
      if kg <= 0.0 {
          return Err("weight must be positive".to_string());
      }
      Ok(if kg > 5.0 { base + 15_000 } else { base })
  }

  fn first_word_len(text: &str) -> usize {
      let Some(word) = text.split_whitespace().next() else {
          return 0;
      };
      word.chars().count()
  }

  fn main() {
      println!("{:?} {:?} {:?}", shipping("local", 2.0), shipping("island", 8.0), shipping("moon", 1.0));
      println!("{} {}", first_word_len("hello world"), first_word_len("   "));
  }
  ''')),
], [
  Q(('What must a `match` cover?', 'Apa yang harus dicakup sebuah `match`?'),
    [('At least one case', 'Minimal satu kasus'), ('Every possible value', 'Setiap kemungkinan nilai'), ('Only the true cases', 'Hanya kasus yang benar')], 1,
    ('`_` catches everything else.', '`_` menangkap sisanya.')),
  Q(('What replaces null in Rust?', 'Apa pengganti null di Rust?'),
    [('`Option<T>`', '`Option<T>`'), ('`0`', '`0`'), ('`void`', '`void`')], 0,
    ('Some(value) or None.', 'Some(nilai) atau None.')),
  Q(('What does `n if n < 0 =>` in a match do?', 'Apa yang dilakukan `n if n < 0 =>` di sebuah match?'),
    [('Binds the value to n and matches only negatives', 'Mengikat nilainya ke n dan hanya cocok untuk negatif'), ('Creates a loop', 'Membuat loop'), ('Is invalid', 'Tidak sah')], 0,
    ('This is a guard.', 'Ini adalah guard.')),
  Q(('What does `let Some(w) = x else { return 0; };` do when x is None?', 'Apa yang dilakukan `let Some(w) = x else { return 0; };` ketika x bernilai None?'),
    [('Panics', 'Panic'), ('Runs the else block, which must leave', 'Menjalankan blok else, yang harus keluar'), ('Sets w to 0', 'Mengatur w menjadi 0')], 1,
    ('The else block must diverge (return, break, continue, panic).', 'Blok else harus keluar (return, break, continue, panic).')),
])

lesson(L, 'loops', ('Loops', 'Perulangan'),
  ('loop with break values, while and while let, for over ranges and iterators, enumerate and rev, labels, and iterating collections by reference.',
   'loop dengan nilai break, while dan while let, for atas rentang dan iterator, enumerate dan rev, label, serta mengiterasi koleksi lewat referensi.'),
  20, [
  M('''
  ## loop, while, for

  - `loop { … }` repeats until `break`; `break value` makes the loop produce a value.
  - `while condition { … }` repeats while the condition holds.
  - `for x in iterable { … }` visits each item; ranges are written `0..5` (5 excluded) or `1..=5` (5 included).
  ''', '''
  ## loop, while, for

  - `loop { … }` mengulang sampai `break`; `break nilai` membuat loop menghasilkan nilai.
  - `while kondisi { … }` mengulang selama kondisinya terpenuhi.
  - `for x in iterable { … }` mengunjungi setiap item; rentang ditulis `0..5` (5 tidak termasuk) atau `1..=5` (5 termasuk).
  '''),
  R(RS('''
  fn main() {
      for i in 1..=3 {
          println!("{i} x 7 = {}", i * 7);
      }
      let evens: Vec<i32> = (0..10).step_by(2).collect();
      println!("{evens:?}");
      for i in (1..=3).rev() {
          print!("{i} ");
      }
      println!();

      let mut n: u64 = 27;
      let mut steps = 0;
      while n != 1 {
          n = if n % 2 == 0 { n / 2 } else { 3 * n + 1 };
          steps += 1;
      }
      println!("Collatz steps for 27: {steps}");

      let mut tries = 0;
      let square = loop {
          tries += 1;
          if tries * tries > 50 {
              break tries * tries;
          }
      };
      println!("first square over 50: {square}");
  }
  ''')),
  M('''
  ## Iterating collections

  `for x in &v` borrows each element (the vector stays usable afterwards), `for x in &mut v` lets you change them through `*x`, and `for x in v` **moves** the elements out, consuming the vector. `.iter().enumerate()` adds the index.
  ''', '''
  ## Mengiterasi koleksi

  `for x in &v` meminjam setiap elemen (vector-nya tetap bisa dipakai sesudahnya), `for x in &mut v` membuatmu bisa mengubahnya lewat `*x`, dan `for x in v` **memindahkan** elemen keluar, menghabiskan vector-nya. `.iter().enumerate()` menambahkan indeks.
  '''),
  R(RS('''
  fn main() {
      let fruits = vec!["mango", "salak", "durian"];
      for (i, f) in fruits.iter().enumerate() {
          println!("{} {f}", i + 1);
      }
      let mut scores = vec![70, 80];
      for s in &mut scores {
          *s += 10;
      }
      println!("{scores:?} {}", fruits.len());
      for c in "Hai!".chars() {
          print!("{c}.");
      }
      println!();
  }
  ''')),
  M('''
  ## break, continue and labels

  `break` and `continue` act on the innermost loop. Give an outer loop a **label** (`'search:`) to break out of both at once; `break 'search value` can even return a value from the labelled `loop`.
  ''', '''
  ## break, continue, dan label

  `break` dan `continue` bekerja pada loop terdalam. Beri loop luar sebuah **label** (`'search:`) untuk keluar dari keduanya sekaligus; `break 'search nilai` bahkan bisa mengembalikan nilai dari `loop` berlabel itu.
  '''),
  R(RS('''
  fn main() {
      let grid = [[3, 8, 1], [9, -2, 7], [4, 6, 5]];
      let mut found = None;
      'search: for (r, row) in grid.iter().enumerate() {
          for (c, &v) in row.iter().enumerate() {
              if v < 0 {
                  found = Some((r, c));
                  break 'search;
              }
          }
      }
      println!("first negative at {found:?}");

      for i in 1..=10 {
          if i % 3 != 0 {
              continue;
          }
          print!("{i} ");
      }
      println!();
  }
  ''')),
  M('''
  ## while let

  `while let Some(x) = stack.pop() { … }` repeats as long as the pattern matches: a neat way to drain a stack or queue.
  ''', '''
  ## while let

  `while let Some(x) = stack.pop() { … }` mengulang selama polanya cocok: cara rapi untuk menghabiskan stack atau antrean.
  '''),
  R(RS('''
  fn main() {
      let mut stack = vec![1, 2, 3];
      while let Some(top) = stack.pop() {
          print!("{top} ");
      }
      println!("empty: {}", stack.is_empty());
  }
  ''')),
], [
  Q(('Does `0..5` include 5?', 'Apakah `0..5` termasuk 5?'),
    [('Yes', 'Ya'), ('No; `0..=5` does', 'Tidak; `0..=5` yang termasuk'), ('Only in loops', 'Hanya di loop')], 1,
    ('`..` excludes the end, `..=` includes it.', '`..` tidak termasuk ujungnya, `..=` termasuk.')),
  Q(('What does `for x in v` do to the vector `v`?', 'Apa yang dilakukan `for x in v` terhadap vector `v`?'),
    [('Borrows it', 'Meminjamnya'), ('Moves it, so it cannot be used afterwards', 'Memindahkannya, sehingga tidak bisa dipakai sesudahnya'), ('Copies it', 'Menyalinnya')], 1,
    ('Use `&v` to borrow.', 'Pakai `&v` untuk meminjam.')),
  Q(('How does a `loop` return a value?', 'Bagaimana sebuah `loop` mengembalikan nilai?'),
    [('`return value`', '`return value`'), ('`break value`', '`break value`'), ('It cannot', 'Tidak bisa')], 1,
    ('`let x = loop { … break 5; };`', '`let x = loop { … break 5; };`')),
  Q(('What does `while let Some(x) = stack.pop()` do?', 'Apa yang dilakukan `while let Some(x) = stack.pop()`?'),
    [('Pops until the stack is empty', 'Mengambil sampai stack kosong'), ('Pops once', 'Mengambil sekali'), ('Loops forever', 'Mengulang selamanya')], 0,
    ('pop returns None when empty.', 'pop mengembalikan None ketika kosong.')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('fn with typed parameters and return values, expressions as results, references as parameters, tuples for several results, closures, and recursion.',
   'fn dengan parameter dan nilai kembali bertipe, ekspresi sebagai hasil, referensi sebagai parameter, tuple untuk beberapa hasil, closure, dan rekursi.'),
  25, [
  M('''
  ## Defining functions

  `fn name(param: Type) -> ReturnType { … }`. Parameter types are always written; the return type follows `->`. The last expression of the body (without a semicolon) is the result, so most functions need no `return`; use `return` for early exits.
  ''', '''
  ## Mendefinisikan fungsi

  `fn nama(param: Tipe) -> TipeKembali { … }`. Tipe parameter selalu ditulis; tipe kembali mengikuti `->`. Ekspresi terakhir di isi fungsi (tanpa titik koma) adalah hasilnya, jadi sebagian besar fungsi tidak butuh `return`; pakai `return` untuk keluar lebih awal.
  '''),
  D('call-stack'),
  R(RS('''
  fn bmi(weight_kg: f64, height_m: f64) -> f64 {
      weight_kg / (height_m * height_m)
  }

  fn divmod(a: i32, b: i32) -> (i32, i32) {
      (a / b, a % b)
  }

  fn main() {
      println!("{:.1}", bmi(60.0, 1.65));
      let (q, r) = divmod(17, 5);
      println!("{q} {r}");
  }
  ''')),
  M('''
  Returning a **tuple** is the usual way to give back several values; the caller destructures it. Rust has no default parameter values and no overloading: use different names (`new`, `with_capacity`) or an `Option` parameter.

  ## Borrowing parameters

  A parameter of type `String` or `Vec<T>` takes **ownership**: the caller cannot use the value afterwards (lesson 17). Usually a function only needs to look, so it takes a **reference** `&str` or `&[T]`; to change the caller's data it takes `&mut`.
  ''', '''
  Mengembalikan **tuple** adalah cara biasa untuk memberikan beberapa nilai; pemanggil men-destructure-nya. Rust tidak punya nilai bawaan untuk parameter dan tidak punya overloading: pakai nama berbeda (`new`, `with_capacity`) atau parameter `Option`.

  ## Meminjam parameter

  Parameter bertipe `String` atau `Vec<T>` mengambil **kepemilikan**: pemanggil tidak bisa memakai nilainya lagi sesudahnya (pelajaran 17). Biasanya fungsi hanya perlu melihat, jadi ia menerima **referensi** `&str` atau `&[T]`; untuk mengubah data milik pemanggil ia menerima `&mut`.
  '''),
  R(RS('''
  fn total(prices: &[u32]) -> u32 {
      prices.iter().sum()
  }

  fn add_rice(cart: &mut Vec<String>) {
      cart.push("rice".to_string());
  }

  fn main() {
      let prices = vec![5000, 12500, 2500];
      println!("{} {}", total(&prices), total(&prices[..2]));
      let mut cart = vec!["tea".to_string()];
      add_rice(&mut cart);
      println!("{cart:?}");
  }
  ''')),
  M('''
  `&prices[..2]` is a **slice** of the first two elements; a `&[u32]` parameter accepts a whole vector, an array, or any part of one.

  ## Closures

  A **closure** `|x| x * 2` is an anonymous function that can capture variables from its surroundings. Closures are passed to iterator methods constantly (lesson 16). Functions accept them through generic parameters with the `Fn` traits: `impl Fn(i32) -> i32`.
  ''', '''
  `&prices[..2]` adalah **slice** berisi dua elemen pertama; parameter `&[u32]` menerima seluruh vector, array, atau bagian mana pun darinya.

  ## Closure

  **Closure** `|x| x * 2` adalah fungsi tanpa nama yang bisa menangkap variabel dari sekitarnya. Closure terus-menerus dioper ke method iterator (pelajaran 16). Fungsi menerimanya lewat parameter generic dengan trait `Fn`: `impl Fn(i32) -> i32`.
  '''),
  R(RS('''
  fn apply_twice(f: impl Fn(i32) -> i32, x: i32) -> i32 {
      f(f(x))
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
      println!("{} {}", with_tax(10_000), apply_twice(|n| n * 3, 2));

      let mut next = make_counter();
      let mut other = make_counter();
      println!("{} {} {} {}", next(), next(), other(), next());
  }
  ''')),
  M('''
  `move` makes the closure take ownership of `count`, so it lives inside the closure after `make_counter` returns. `FnMut` means calling it may change its captured state.

  ## Recursion

  Functions can call themselves; each call has its own parameters on the stack and a base case ends the recursion. Deep recursion can overflow the stack, so loops are preferred for long sequences.
  ''', '''
  `move` membuat closure mengambil kepemilikan `count`, sehingga ia hidup di dalam closure setelah `make_counter` selesai. `FnMut` berarti memanggilnya boleh mengubah state yang ditangkapnya.

  ## Rekursi

  Fungsi boleh memanggil dirinya sendiri; setiap pemanggilan punya parameternya sendiri di stack dan base case mengakhiri rekursinya. Rekursi yang dalam bisa membuat stack meluap, jadi loop lebih disukai untuk barisan yang panjang.
  '''),
  R(RS('''
  fn factorial(n: u64) -> u64 {
      if n <= 1 { 1 } else { n * factorial(n - 1) }
  }

  fn digit_sum(n: u64) -> u64 {
      if n < 10 { n } else { n % 10 + digit_sum(n / 10) }
  }

  fn main() {
      println!("{} {} {}", factorial(5), factorial(20), digit_sum(98765));
  }
  ''')),
], [
  Q(('How does a Rust function usually return its result?', 'Bagaimana fungsi Rust biasanya mengembalikan hasilnya?'),
    [('With `return` always', 'Selalu dengan `return`'), ('As the last expression, without a semicolon', 'Sebagai ekspresi terakhir, tanpa titik koma'), ('Through a global', 'Lewat variabel global')], 1,
    ('`return` is for early exits.', '`return` untuk keluar lebih awal.')),
  Q(('Which parameter type lets a function read a vector without taking it?', 'Tipe parameter mana yang membuat fungsi bisa membaca vector tanpa mengambilnya?'),
    [('`Vec<u32>`', '`Vec<u32>`'), ('`&[u32]`', '`&[u32]`'), ('`Box<u32>`', '`Box<u32>`')], 1,
    ('A slice reference borrows.', 'Referensi slice meminjam.')),
  Q(('How do you return two values?', 'Bagaimana mengembalikan dua nilai?'),
    [('A tuple `(a, b)`', 'Tuple `(a, b)`'), ('Two return statements', 'Dua pernyataan return'), ('It is impossible', 'Tidak mungkin')], 0,
    ('Destructure with `let (a, b) = f();`.', 'Destructure dengan `let (a, b) = f();`.')),
  Q(('What does `move` do before a closure?', 'Apa yang dilakukan `move` sebelum sebuah closure?'),
    [('Moves the closure to another thread', 'Memindahkan closure ke thread lain'), ('Makes it take ownership of the captured variables', 'Membuatnya mengambil kepemilikan variabel yang ditangkap'), ('Nothing', 'Tidak ada')], 1,
    ('Needed when the closure outlives its scope.', 'Dibutuhkan ketika closure hidup lebih lama dari cakupannya.')),
])
