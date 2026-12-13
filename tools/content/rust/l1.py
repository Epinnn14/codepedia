import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from rsutil import RS
L = 'rust'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What Rust is for, fn main and println!, macros, how the compiler explains errors, and what a panic is.',
   'Untuk apa Rust dibuat, fn main dan println!, macro, cara compiler menjelaskan error, dan apa itu panic.'),
  15, [
  M('''
  ## What Rust is

  Rust is a compiled systems language: it is as fast as C and C++ and has no garbage collector, yet it rules out whole classes of bugs (use after free, data races, null pointer crashes) **at compile time**, through its ownership rules. It is used for browsers (parts of Firefox), operating systems, command-line tools, game engines, web back ends and WebAssembly.

  On this page your program is compiled by the real `rustc` built for WebAssembly and run in your browser. The compiler is strict, and its error messages are famously helpful: read them, they usually tell you exactly how to fix the problem.
  ''', '''
  ## Apa itu Rust

  Rust adalah bahasa sistem yang dikompilasi: secepat C dan C++ dan tanpa garbage collector, tetapi menutup sekelompok besar bug (memakai memori yang sudah dibebaskan, data race, crash karena pointer null) **saat kompilasi**, lewat aturan kepemilikannya (ownership). Rust dipakai untuk browser (sebagian Firefox), sistem operasi, alat command-line, game engine, back end web, dan WebAssembly.

  Di halaman ini programmu dikompilasi oleh `rustc` sungguhan yang dibangun untuk WebAssembly lalu dijalankan di browsermu. Compiler-nya ketat, dan pesan error-nya terkenal sangat membantu: bacalah, biasanya pesan itu memberi tahu persis cara memperbaiki masalahnya.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  A Rust program starts in `fn main()`. `println!` prints a line; the `!` means it is a **macro**, code that is expanded at compile time, which is how `println!` can check its format string. `{}` in the format string is replaced by the next argument.
  ''', '''
  ## Program pertamamu

  Program Rust dimulai di `fn main()`. `println!` mencetak satu baris; `!` berarti ia adalah **macro**, kode yang diperluas saat kompilasi, itulah sebabnya `println!` bisa memeriksa string formatnya. `{}` di string format diganti dengan argumen berikutnya.
  '''),
  R(RS('''
  fn main() {
      println!("hello what can we build now?");
      let year = 2026;
      println!("{} lessons in {}", 20, year);
      println!("{year} is also fine inside the braces");
      print!("no newline, ");
      println!("then one");
  }
  ''')),
  M('''
  Statements end with `;`. `let` creates a variable (lesson 2). Names inside the braces (`{year}`) are captured directly, which keeps long format strings readable.

  ## Comments

  `//` comments run to the end of the line. `///` above an item is a **doc comment**: `cargo doc` turns it into documentation, and code inside it can even be run as a test.

  ## Compile errors

  The compiler checks types, ownership and much more before anything runs. When it refuses, it points at the exact place and often suggests the fix.
  ''', '''
  Pernyataan diakhiri `;`. `let` membuat variabel (pelajaran 2). Nama di dalam kurung kurawal (`{year}`) langsung ditangkap, sehingga string format yang panjang tetap mudah dibaca.

  ## Komentar

  Komentar `//` berlaku sampai akhir baris. `///` di atas sebuah item adalah **doc comment**: `cargo doc` mengubahnya menjadi dokumentasi, dan kode di dalamnya bahkan bisa dijalankan sebagai tes.

  ## Error kompilasi

  Compiler memeriksa tipe, kepemilikan, dan banyak hal lain sebelum apa pun berjalan. Ketika ia menolak, ia menunjuk tempat yang persis dan sering menyarankan perbaikannya.
  '''),
  R(RS('''
  /// Adds tax to a price in rupiah.
  fn with_tax(price: u32) -> u32 {
      price + price * 11 / 100
  }

  fn main() {
      println!("start");
      let total: u32 = with_tax("12500");
      println!("{total}");
  }
  ''')),
  M('''
  Read the message from the top: the error code (`E0308`, look it up with `rustc --explain E0308`), the line and column, the conflicting types, and the hint. Notice that `start` is not printed: nothing runs until the program compiles.

  ## Panics

  Some problems are found only while running, such as indexing past the end of a vector. Rust then **panics**: it stops and prints a message with the file and line. Output printed before the panic stays.
  ''', '''
  Baca pesannya dari atas: kode error (`E0308`, cari dengan `rustc --explain E0308`), baris dan kolom, tipe yang bertentangan, dan petunjuknya. Perhatikan bahwa `start` tidak tercetak: tidak ada yang berjalan sampai programnya terkompilasi.

  ## Panic

  Beberapa masalah baru ditemukan saat berjalan, seperti mengindeks melewati ujung sebuah vector. Rust lalu **panic**: ia berhenti dan mencetak pesan beserta file dan barisnya. Output yang tercetak sebelum panic tetap ada.
  '''),
  R(RS('''
  fn main() {
      let scores = vec![90, 85];
      println!("start");
      let third = scores[2];
      println!("{third}");
  }
  ''')),
  M('''
  ## Running Rust on your computer

  Install Rust with **rustup** (rustup.rs). Then `cargo new hello` creates a project, `cargo run` builds and runs it, `cargo build --release` makes an optimised executable, `cargo fmt` formats the code and `cargo clippy` suggests improvements. Cargo is the build tool and package manager in one; libraries ("crates") come from crates.io.
  ''', '''
  ## Menjalankan Rust di komputermu

  Pasang Rust dengan **rustup** (rustup.rs). Lalu `cargo new hello` membuat proyek, `cargo run` membangun dan menjalankannya, `cargo build --release` membuat executable yang dioptimalkan, `cargo fmt` memformat kode, dan `cargo clippy` menyarankan perbaikan. Cargo adalah build tool sekaligus package manager; pustaka ("crate") berasal dari crates.io.
  '''),
], [
  Q(('What does the `!` in `println!` mean?', 'Apa arti `!` di `println!`?'),
    [('It is a macro', 'Itu macro'), ('It panics', 'Ia panic'), ('It is unsafe', 'Itu unsafe')], 0,
    ('Macros are expanded at compile time.', 'Macro diperluas saat kompilasi.')),
  Q(('Where does a Rust program start?', 'Di mana program Rust dimulai?'),
    [('In `fn main()`', 'Di `fn main()`'), ('At the first line', 'Di baris pertama'), ('In lib.rs', 'Di lib.rs')], 0,
    ('Binaries start at main.', 'Program biner dimulai di main.')),
  Q(('What happens when code panics?', 'Apa yang terjadi ketika kode panic?'),
    [('It is a compile error', 'Itu error kompilasi'), ('The program stops with a message; earlier output stays', 'Program berhenti dengan pesan; output sebelumnya tetap ada'), ('It is ignored', 'Diabaikan')], 1,
    ('Panics are for bugs and impossible states.', 'Panic untuk bug dan keadaan yang mustahil.')),
  Q(('Which tool builds, runs and manages dependencies?', 'Alat mana yang membangun, menjalankan, dan mengelola dependensi?'),
    [('rustc', 'rustc'), ('cargo', 'cargo'), ('rustfmt', 'rustfmt')], 1,
    ('cargo calls rustc for you.', 'cargo memanggil rustc untukmu.')),
])

lesson(L, 'variables', ('Variables, values and types', 'Variabel, nilai, dan tipe'),
  ('let and mut, shadowing, the scalar types, const, explicit conversions with as and From, and parsing text into numbers.',
   'let dan mut, shadowing, tipe skalar, const, konversi eksplisit dengan as dan From, serta mengurai teks menjadi angka.'),
  20, [
  M('''
  ## let and mut

  Variables are **immutable by default**: `let x = 5;` cannot be changed. Add `mut` to allow changes. This makes it obvious which values move and which stay fixed. Types are inferred from the value, or written after a colon.
  ''', '''
  ## let dan mut

  Variabel secara bawaan **tidak bisa diubah**: `let x = 5;` tidak bisa diganti. Tambahkan `mut` untuk mengizinkan perubahan. Ini membuat jelas nilai mana yang berubah dan mana yang tetap. Tipe disimpulkan dari nilainya, atau ditulis setelah titik dua.
  '''),
  R(RS('''
  fn main() {
      let city = "Bandung";
      let mut count = 3;
      count += 1;
      let price: f64 = 12_500.0;
      println!("{city} {count} {price}");
      count = "four";
  }
  ''')),
  M('''
  A type never changes after it is set, so assigning text to an integer variable is an error. **Shadowing** is different: a new `let` with the same name creates a new variable, which may have a new type. It is handy for transforming a value step by step.
  ''', '''
  Tipe tidak pernah berubah setelah ditetapkan, jadi memberikan teks ke variabel bilangan bulat adalah error. **Shadowing** berbeda: `let` baru dengan nama yang sama membuat variabel baru, yang boleh bertipe baru. Ini berguna untuk mengubah sebuah nilai langkah demi langkah.
  '''),
  R(RS('''
  fn main() {
      let input = "  42  ";
      let input = input.trim();
      let input: i32 = input.parse().unwrap();
      println!("{}", input * 2);

      let (x, y) = (3, 4);
      let _unused = 0; // a leading underscore silences the "unused" warning
      println!("{x} {y}");
  }
  ''')),
  M('''
  ## Scalar types

  | Type | Holds |
  | --- | --- |
  | `i8` `i16` `i32` `i64` `i128` | signed integers (`i32` is the default) |
  | `u8` `u16` `u32` `u64` `usize` | unsigned integers (`usize` for indexes and lengths) |
  | `f64`, `f32` | floating-point numbers (`f64` is the default) |
  | `bool` | `true` or `false` |
  | `char` | one Unicode scalar value, in single quotes (4 bytes) |

  Text is `&str` (a borrowed string slice) or `String` (an owned, growable string), covered in lesson 4.
  ''', '''
  ## Tipe skalar

  | Tipe | Isi |
  | --- | --- |
  | `i8` `i16` `i32` `i64` `i128` | bilangan bulat bertanda (`i32` adalah bawaannya) |
  | `u8` `u16` `u32` `u64` `usize` | bilangan bulat tanpa tanda (`usize` untuk indeks dan panjang) |
  | `f64`, `f32` | bilangan floating-point (`f64` adalah bawaannya) |
  | `bool` | `true` atau `false` |
  | `char` | satu nilai skalar Unicode, dalam tanda kutip tunggal (4 byte) |

  Teks adalah `&str` (potongan string yang dipinjam) atau `String` (string milik sendiri yang bisa bertambah), dibahas di pelajaran 4.
  '''),
  R(RS('''
  fn main() {
      let small: u8 = 255;
      let big: i64 = 10_000_000_000;
      let ratio = 7.0 / 2.0;
      let ok = big > 0;
      let letter = 'é';
      println!("{small} {big} {ratio} {ok} {letter}");
      println!("{} {} {}", i32::MAX, u8::MAX, f64::EPSILON);
  }
  ''')),
  M('''
  ## Constants

  `const NAME: Type = value;` declares a constant known at compile time; the type is required and the name is `UPPER_SNAKE_CASE`. Constants can be declared outside functions.

  ## Conversions

  Rust never converts numbers silently. `as` converts between number types (truncating floats, wrapping integers that do not fit). `From`/`into` convert only when no information can be lost, and `try_from` returns a `Result` when it might fail.
  ''', '''
  ## Konstanta

  `const NAMA: Tipe = nilai;` mendeklarasikan konstanta yang diketahui saat kompilasi; tipenya wajib dan namanya `UPPER_SNAKE_CASE`. Konstanta boleh dideklarasikan di luar fungsi.

  ## Konversi

  Rust tidak pernah mengonversi angka secara diam-diam. `as` mengonversi antartipe angka (memotong float, membungkus bilangan bulat yang tidak muat). `From`/`into` hanya mengonversi ketika tidak ada informasi yang bisa hilang, dan `try_from` mengembalikan `Result` ketika konversinya bisa gagal.
  '''),
  R(RS('''
  const TAX_RATE: f64 = 0.11;
  const MAX_ITEMS: usize = 50;

  fn main() {
      let items: u32 = 3;
      let price: f64 = 12_500.0;
      let total = price * items as f64;
      println!("{} {}", total * (1.0 + TAX_RATE), MAX_ITEMS);

      println!("{} {} {}", 7.9_f64 as i32, -1_i32 as u8, 300_i32 as u8);
      let wide: i64 = i64::from(items);
      let narrow = u8::try_from(300_i32);
      println!("{wide} {narrow:?}");
  }
  ''')),
  M('''
  `{narrow:?}` uses the **Debug** format, which prints types such as `Result` and `Option` with their contents.

  ## Parsing text

  `"42".parse::<i32>()` returns a `Result`: `Ok(42)` or `Err(…)` for text that is not a number. `unwrap()` takes the value out and panics on an error, fine for quick experiments; lesson 13 shows how to handle errors properly.
  ''', '''
  `{narrow:?}` memakai format **Debug**, yang mencetak tipe seperti `Result` dan `Option` beserta isinya.

  ## Mengurai teks

  `"42".parse::<i32>()` mengembalikan `Result`: `Ok(42)` atau `Err(…)` untuk teks yang bukan angka. `unwrap()` mengeluarkan nilainya dan panic jika error, cukup untuk percobaan cepat; pelajaran 13 menunjukkan cara menangani error dengan benar.
  '''),
  R(RS('''
  fn main() {
      let good = "42".parse::<i32>();
      let bad = "4x2".parse::<i32>();
      let float: f64 = "3.5".parse().unwrap();
      println!("{good:?} {bad:?} {}", float * 2.0);
      println!("{}", good.unwrap() + 1);
      println!("{}", "12px".parse::<i32>().unwrap_or(0));
  }
  ''')),
], [
  Q(('How do you make a variable changeable?', 'Bagaimana membuat variabel bisa diubah?'),
    [('`let var x`', '`let var x`'), ('`let mut x`', '`let mut x`'), ('Variables are always changeable', 'Variabel selalu bisa diubah')], 1,
    ('Immutable is the default.', 'Tidak bisa diubah adalah bawaannya.')),
  Q(('What is shadowing?', 'Apa itu shadowing?'),
    [('Changing a variable’s type in place', 'Mengubah tipe variabel di tempat'), ('Declaring a new variable with the same name using let', 'Mendeklarasikan variabel baru dengan nama yang sama memakai let'), ('Hiding a function', 'Menyembunyikan fungsi')], 1,
    ('The new variable may have a different type.', 'Variabel baru boleh bertipe berbeda.')),
  Q(('What does `"4x2".parse::<i32>()` return?', 'Apa yang dikembalikan `"4x2".parse::<i32>()`?'),
    [('0', '0'), ('An `Err` inside a Result', '`Err` di dalam Result'), ('A panic', 'Panic')], 1,
    ('unwrap() on it would panic.', 'unwrap() padanya akan panic.')),
  Q(('What does `300_i32 as u8` give?', 'Apa hasil `300_i32 as u8`?'),
    [('255', '255'), ('44 (it wraps)', '44 (membungkus)'), ('An error', 'Error')], 1,
    ('Use try_from to detect the overflow.', 'Pakai try_from untuk mendeteksi luapan.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic, integer overflow and the checked and wrapping methods, comparison, boolean logic, if as an expression, and why almost everything in Rust is an expression.',
   'Aritmetika, luapan bilangan bulat dan method checked serta wrapping, perbandingan, logika boolean, if sebagai ekspresi, dan mengapa hampir semua hal di Rust adalah ekspresi.'),
  15, [
  M('''
  ## Arithmetic

  `+ - * / %` need both sides of the **same type**: `i32 + i64` does not compile. Integer division truncates toward zero; `%` keeps the sign of the left side and `rem_euclid` gives a non-negative result. Floats have methods: `powi`, `sqrt`, `abs`, `round`, `floor`.
  ''', '''
  ## Aritmetika

  `+ - * / %` butuh kedua sisi dengan **tipe yang sama**: `i32 + i64` tidak terkompilasi. Pembagian bilangan bulat dipotong ke arah nol; `%` mengikuti tanda sisi kiri dan `rem_euclid` memberi hasil yang tidak negatif. Float punya method: `powi`, `sqrt`, `abs`, `round`, `floor`.
  '''),
  R(RS('''
  fn main() {
      let (a, b) = (17, 5);
      println!("{} {} {} {} {}", a + b, a - b, a * b, a / b, a % b);
      println!("{} {} {}", -17 / 5, -17 % 5, (-17_i32).rem_euclid(5));
      println!("{} {} {:.4}", 2_i32.pow(10), 2.0_f64.powi(10), 2.0_f64.sqrt());
      println!("{}", 0.1 + 0.2);
  }
  ''')),
  M('''
  `{:.4}` prints four decimals. Writing `2_i32` gives a literal its type directly.

  ## Overflow

  In debug builds (like this page), integer overflow **panics** instead of wrapping silently; release builds wrap. When overflow is possible, say what you want: `checked_add` returns an `Option` (`None` on overflow), `wrapping_add` wraps, `saturating_add` stops at the limit.
  ''', '''
  `{:.4}` mencetak empat desimal. Menulis `2_i32` memberi literal tipenya secara langsung.

  ## Luapan

  Pada build debug (seperti halaman ini), luapan bilangan bulat **panic** alih-alih membungkus diam-diam; build release membungkusnya. Ketika luapan mungkin terjadi, nyatakan apa yang kamu inginkan: `checked_add` mengembalikan `Option` (`None` saat meluap), `wrapping_add` membungkus, `saturating_add` berhenti di batasnya.
  '''),
  R(RS('''
  fn main() {
      let max: u8 = 250;
      println!("{:?} {:?}", max.checked_add(5), max.checked_add(10));
      println!("{} {}", max.wrapping_add(10), max.saturating_add(10));
      let step: u8 = 10;
      println!("{}", max + step);
  }
  ''')),
  M('''
  ## Comparison and logic

  `== != < <= > >=` compare values of the same type; strings compare by content. `&&` and `||` short-circuit, `!` negates. Conditions must be `bool`: `if count {}` does not compile for a number.

  ## Everything is an expression

  `if` and blocks produce values: the last expression without a semicolon is the result. So there is no ternary operator; `if` does the job.
  ''', '''
  ## Perbandingan dan logika

  `== != < <= > >=` membandingkan nilai dengan tipe yang sama; string dibandingkan berdasarkan isinya. `&&` dan `||` bersifat short-circuit, `!` adalah negasi. Kondisi harus `bool`: `if count {}` tidak terkompilasi untuk angka.

  ## Semuanya adalah ekspresi

  `if` dan blok menghasilkan nilai: ekspresi terakhir tanpa titik koma adalah hasilnya. Jadi tidak ada operator ternary; `if` yang mengerjakannya.
  '''),
  R(RS('''
  fn main() {
      let score = 72;
      let passed = score >= 70 && score <= 100;
      println!("{passed} {} {}", score == 72, "apple" < "banana");

      let items = 1;
      let label = if items == 1 { "item" } else { "items" };
      println!("{items} {label}");

      let shipping = {
          let base = 10_000;
          let heavy = true;
          if heavy { base * 2 } else { base }
      };
      println!("{shipping}");
  }
  ''')),
  M('''
  Both branches of an `if` used as a value must have the same type. A semicolon after the last expression turns it into a statement whose value is `()`, the empty "unit" value, a common source of type errors.

  ## Compound assignment

  `+=`, `-=`, `*=`, `/=`, `%=` update a `mut` variable. There is no `++` or `--`: write `x += 1`.
  ''', '''
  Kedua cabang `if` yang dipakai sebagai nilai harus bertipe sama. Titik koma setelah ekspresi terakhir mengubahnya menjadi pernyataan bernilai `()`, nilai "unit" yang kosong, sumber umum error tipe.

  ## Penugasan gabungan

  `+=`, `-=`, `*=`, `/=`, `%=` memperbarui variabel `mut`. Tidak ada `++` atau `--`: tulis `x += 1`.
  '''),
], [
  Q(('Does `let x: i64 = 5_i32 + 3_i64;` compile?', 'Apakah `let x: i64 = 5_i32 + 3_i64;` terkompilasi?'),
    [('Yes', 'Ya'), ('No, both sides need the same type', 'Tidak, kedua sisi butuh tipe yang sama'), ('Only in release mode', 'Hanya di mode release')], 1,
    ('Convert with `as` or `i64::from`.', 'Konversi dengan `as` atau `i64::from`.')),
  Q(('What does `250_u8.checked_add(10)` return?', 'Apa yang dikembalikan `250_u8.checked_add(10)`?'),
    [('`4`', '`4`'), ('`None`', '`None`'), ('`255`', '`255`')], 1,
    ('It is Some only when the result fits.', 'Ia Some hanya ketika hasilnya muat.')),
  Q(('How do you pick between two values in Rust?', 'Bagaimana memilih di antara dua nilai di Rust?'),
    [('`cond ? a : b`', '`cond ? a : b`'), ('`if cond { a } else { b }`', '`if cond { a } else { b }`'), ('`a or b`', '`a or b`')], 1,
    ('if is an expression.', 'if adalah ekspresi.')),
  Q(('How do you increase `x` by one?', 'Bagaimana menaikkan `x` sebanyak satu?'),
    [('`x++`', '`x++`'), ('`x += 1`', '`x += 1`'), ('`++x`', '`++x`')], 1,
    ('Rust has no increment operator.', 'Rust tidak punya operator increment.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('String and &str, UTF-8 and chars, common string methods, building text with format! and push_str, and why you cannot index a string by position.',
   'String dan &str, UTF-8 dan char, method string yang umum, membangun teks dengan format! dan push_str, dan mengapa string tidak bisa diindeks berdasarkan posisi.'),
  20, [
  M('''
  ## String and &str

  Rust has two main text types. `&str` is a **string slice**: a borrowed view of UTF-8 text owned by someone else (string literals are `&'static str`). `String` is an **owned**, growable buffer. Functions usually take `&str` (any text can be borrowed as one) and return `String` when they create new text.
  ''', '''
  ## String dan &str

  Rust punya dua tipe teks utama. `&str` adalah **string slice**: tampilan pinjaman atas teks UTF-8 milik pihak lain (literal string bertipe `&'static str`). `String` adalah buffer **milik sendiri** yang bisa bertambah. Fungsi biasanya menerima `&str` (teks apa pun bisa dipinjam sebagai `&str`) dan mengembalikan `String` ketika ia membuat teks baru.
  '''),
  R(RS('''
  fn shout(text: &str) -> String {
      format!("{}!", text.to_uppercase())
  }

  fn main() {
      let literal: &str = "hai";
      let mut owned = String::from("Sari");
      owned.push_str(" Dewi");
      owned.push('!');
      println!("{} {} {}", shout(literal), shout(&owned), owned.len());
  }
  ''')),
  M('''
  `&owned` borrows the `String` as a `&str`. `format!` works like `println!` but returns a `String`.

  ## UTF-8, bytes and chars

  Strings are UTF-8: `len()` counts **bytes**, and a character can take one to four bytes. That is why `text[0]` does not compile: a byte position may fall inside a character. Use `chars()` to walk characters, `chars().count()` to count them, and slices like `&text[0..3]` only at known character boundaries.
  ''', '''
  `&owned` meminjam `String` sebagai `&str`. `format!` bekerja seperti `println!` tetapi mengembalikan `String`.

  ## UTF-8, byte, dan char

  String adalah UTF-8: `len()` menghitung **byte**, dan satu karakter bisa memakai satu sampai empat byte. Itulah sebabnya `text[0]` tidak terkompilasi: posisi byte bisa jatuh di tengah sebuah karakter. Pakai `chars()` untuk menelusuri karakter, `chars().count()` untuk menghitungnya, dan slice seperti `&text[0..3]` hanya di batas karakter yang sudah diketahui.
  '''),
  R(RS('''
  fn main() {
      let word = "kopi☕";
      println!("{} {}", word.len(), word.chars().count());
      for (i, c) in "héllo".char_indices() {
          print!("{i}:{c} ");
      }
      println!();
      let first: char = word.chars().next().unwrap();
      let last = word.chars().last().unwrap();
      println!("{first} {last} {}", &word[0..4]);
      let reversed: String = "stressed".chars().rev().collect();
      println!("{reversed}");
  }
  ''')),
  M('''
  ## Useful methods

  | Method | What it does |
  | --- | --- |
  | `trim()`, `trim_start()`, `trim_end()` | removes surrounding whitespace |
  | `to_uppercase()`, `to_lowercase()` | changes case (returns a `String`) |
  | `contains`, `starts_with`, `ends_with` | tests for text |
  | `find(pat)` | byte position as `Option<usize>` |
  | `split(pat)`, `split_whitespace()`, `lines()` | iterators over pieces |
  | `replace(a, b)`, `repeat(n)` | new strings |
  | `parse::<T>()` | text to a number or other type |
  ''', '''
  ## Method yang berguna

  | Method | Fungsinya |
  | --- | --- |
  | `trim()`, `trim_start()`, `trim_end()` | membuang spasi di sekelilingnya |
  | `to_uppercase()`, `to_lowercase()` | mengubah huruf besar kecil (mengembalikan `String`) |
  | `contains`, `starts_with`, `ends_with` | menguji keberadaan teks |
  | `find(pola)` | posisi byte sebagai `Option<usize>` |
  | `split(pola)`, `split_whitespace()`, `lines()` | iterator atas potongan-potongan |
  | `replace(a, b)`, `repeat(n)` | string baru |
  | `parse::<T>()` | teks menjadi angka atau tipe lain |
  '''),
  R(RS('''
  fn main() {
      let raw = "  Nasi Goreng, Mie Ayam, Sate  ";
      let menu: Vec<&str> = raw.trim().split(", ").collect();
      println!("{menu:?} {}", menu.len());
      println!("{}", menu.join(" | "));
      println!("{} {:?} {:?}", raw.contains("Sate"), raw.find("Mie"), raw.find("Soto"));
      let words: Vec<&str> = "  a   b c ".split_whitespace().collect();
      println!("{words:?} {} {}", "a-b-c".replace('-', "/"), "ab".repeat(3));
  }
  ''')),
  M('''
  `collect()` gathers an iterator into a collection; the type annotation `Vec<&str>` tells it which. The pieces are `&str` slices that **borrow** from `raw`, so no text is copied.

  ## Building strings

  `format!` builds a `String` from pieces; `push_str` and `push` append to a `mut String`; `+` joins a `String` with a `&str` (consuming the left side). Format specifiers control width and alignment: `{:<8}` left, `{:>8}` right, `{:^8}` centred, `{:08.2}` zero-padded with two decimals.
  ''', '''
  `collect()` mengumpulkan iterator menjadi koleksi; anotasi tipe `Vec<&str>` memberi tahu koleksi apa. Potongan-potongannya adalah slice `&str` yang **meminjam** dari `raw`, jadi tidak ada teks yang disalin.

  ## Membangun string

  `format!` membangun `String` dari potongan-potongan; `push_str` dan `push` menambah ke `String` yang `mut`; `+` menggabungkan `String` dengan `&str` (menghabiskan sisi kirinya). Format specifier mengatur lebar dan perataan: `{:<8}` kiri, `{:>8}` kanan, `{:^8}` tengah, `{:08.2}` diisi nol dengan dua desimal.
  '''),
  R(RS('''
  fn main() {
      let mut out = String::new();
      for i in 1..=3 {
          out.push_str(&format!("row {i};"));
      }
      out += " done";
      println!("{out}");

      let name = "tea";
      let price = 4500.5;
      println!("[{name:<8}] [{price:>10.2}] [{:^7}] [{:05}]", "mid", 42);
      let greeting = String::from("Hello, ") + name + "!";
      println!("{greeting}");
  }
  ''')),
], [
  Q(('Which type should a function usually take for text it only reads?', 'Tipe apa yang biasanya diterima fungsi untuk teks yang hanya dibacanya?'),
    [('`String`', '`String`'), ('`&str`', '`&str`'), ('`Vec<char>`', '`Vec<char>`')], 1,
    ('Both String and literals can be borrowed as &str.', 'String maupun literal bisa dipinjam sebagai &str.')),
  Q(('Why does `"héllo"[1]` not compile?', 'Mengapa `"héllo"[1]` tidak terkompilasi?'),
    [('Strings are immutable', 'String tidak bisa diubah'), ('A byte position may fall inside a UTF-8 character', 'Posisi byte bisa jatuh di tengah karakter UTF-8'), ('Indexes start at 1', 'Indeks dimulai dari 1')], 1,
    ('Use chars() or char_indices().', 'Pakai chars() atau char_indices().')),
  Q(('What does `"kopi☕".len()` count?', 'Apa yang dihitung `"kopi☕".len()`?'),
    [('Characters', 'Karakter'), ('Bytes', 'Byte'), ('Words', 'Kata')], 1,
    ('chars().count() counts characters.', 'chars().count() menghitung karakter.')),
  Q(('What does `format!` return?', 'Apa yang dikembalikan `format!`?'),
    [('Nothing; it prints', 'Tidak ada; ia mencetak'), ('A `String`', 'Sebuah `String`'), ('A `&str`', 'Sebuah `&str`')], 1,
    ('It is println! without printing.', 'Ia println! tanpa mencetak.')),
])
