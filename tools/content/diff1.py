# Difference page data: per concept a note on what differs, a fun fact, and one cell per language.
L = ['python','javascript','typescript','go','java','rust','c','cpp','csharp','kotlin','php','ruby']
D = {}
def d(cid, label, cells, note, fact):
    assert len(cells) == 12, cid
    D[cid] = {'label': {'en': label[0], 'id': label[1]}, 'table': dict(zip(L, cells)),
              'note': {'en': note[0], 'id': note[1]}, 'fact': {'en': fact[0], 'id': fact[1]}}

d('hello', ('Print a line', 'Mencetak satu baris'),
  ['print("hi")', 'console.log("hi")', 'console.log("hi")', 'fmt.Println("hi")', 'System.out.println("hi");', 'println!("hi");',
   'printf("hi\\n");', 'std::cout << "hi\\n";', 'Console.WriteLine("hi");', 'println("hi")', 'echo "hi\\n";', 'puts "hi"'],
  ('Python, JavaScript, PHP and Ruby run a file from the top. Go, Java, Rust, C, C++ and Kotlin start at a function named `main`; C# can too, or use top-level statements. Most print functions add the line break for you, but C\'s `printf`, C++\'s `cout` and PHP\'s `echo` print exactly what you give them, so you write `\\n` yourself.',
   'Python, JavaScript, PHP, dan Ruby menjalankan file dari atas. Go, Java, Rust, C, C++, dan Kotlin mulai dari fungsi bernama `main`; C# juga bisa, atau memakai top-level statement. Kebanyakan fungsi cetak menambahkan baris baru otomatis, tetapi `printf` di C, `cout` di C++, dan `echo` di PHP mencetak persis apa yang diberikan, jadi `\\n` harus kamu tulis sendiri.'),
  ('The "hello, world" tradition comes from Brian Kernighan\'s 1972 tutorial for the B language and became famous through the book The C Programming Language (1978).',
   'Tradisi "hello, world" berasal dari tutorial bahasa B karya Brian Kernighan tahun 1972 dan menjadi terkenal lewat buku The C Programming Language (1978).'))

d('comment', ('Line comment', 'Komentar satu baris'),
  ['# note', '// note', '// note', '// note', '// note', '// note  /// doc', '/* note */  // note', '// note', '// note  /// doc', '// note', '// note  # note', '# note'],
  ('There are two families: `#` (Python, Ruby, and PHP also accepts it) and `//` with `/* */` from the C family. Documentation comments are a separate syntax that tools read: Python docstrings are real strings stored on the function, while Rust `///`, Java `/** */` and C# `///` turn into generated documentation.',
   'Ada dua keluarga: `#` (Python, Ruby, dan PHP juga menerimanya) dan `//` bersama `/* */` dari keluarga C. Komentar dokumentasi punya sintaks sendiri yang dibaca oleh alat: docstring Python adalah string sungguhan yang disimpan di fungsinya, sedangkan `///` di Rust, `/** */` di Java, dan `///` di C# diubah menjadi dokumentasi.'),
  ('C only got `//` line comments in C99. Before that, every comment was `/* ... */`. The `//` style came from BCPL, the ancestor of C, and returned through C++.',
   'C baru mendapat komentar satu baris `//` di C99. Sebelumnya, semua komentar ditulis `/* ... */`. Gaya `//` berasal dari BCPL, leluhur C, lalu kembali lewat C++.'))

d('variable', ('Declare a variable', 'Mendeklarasikan variabel'),
  ['x = 1', 'let x = 1;', 'let x: number = 1;', 'x := 1', 'int x = 1;', 'let mut x = 1;', 'int x = 1;', 'auto x = 1;', 'var x = 1;', 'var x = 1', '$x = 1;', 'x = 1'],
  ('Python, Ruby and PHP create a variable on its first assignment (PHP marks every variable with `$`). The others need a keyword or a type. Rust is the odd one out: a variable cannot change unless you write `mut`. Go, Rust, C#, Kotlin, C++ (`auto`) and Java (`var`) can infer the type from the value.',
   'Python, Ruby, dan PHP membuat variabel saat pertama kali diberi nilai (PHP menandai setiap variabel dengan `$`). Bahasa lain butuh kata kunci atau tipe. Rust berbeda sendiri: variabel tidak bisa berubah kecuali kamu menulis `mut`. Go, Rust, C#, Kotlin, C++ (`auto`), dan Java (`var`) bisa menebak tipe dari nilainya.'),
  ('In Go, a local variable that is declared and never used is a compile error, not a warning. So is an unused import.',
   'Di Go, variabel lokal yang dideklarasikan tetapi tidak pernah dipakai adalah error kompilasi, bukan sekadar peringatan. Begitu juga import yang tidak dipakai.'))

d('constant', ('Constant', 'Konstanta'),
  ['MAX = 100  # by convention', 'const MAX = 100;', 'const MAX = 100;', 'const Max = 100', 'static final int MAX = 100;', 'const MAX: u32 = 100;', '#define MAX 100', 'constexpr int MAX = 100;', 'const int Max = 100;', 'const val MAX = 100', 'const MAX = 100;', 'MAX = 100'],
  ('Python has no real constant, only the UPPER_CASE convention (a type checker can enforce `typing.Final`). Ruby only warns when you reassign an UPPER_CASE name. JavaScript\'s `const` blocks reassignment, not change: a `const` array can still grow. C\'s `#define` is plain text replacement done before compiling.',
   'Python tidak punya konstanta sungguhan, hanya kebiasaan HURUF_BESAR (pemeriksa tipe bisa menegakkan `typing.Final`). Ruby hanya memberi peringatan saat nama HURUF_BESAR diberi nilai lagi. `const` di JavaScript mencegah pemberian nilai ulang, bukan perubahan: array `const` tetap bisa bertambah. `#define` di C adalah penggantian teks biasa sebelum kompilasi.'),
  ('Java reserves the keyword `const` but never uses it: writing it is a compile error. `goto` is reserved in the same way.',
   'Java memesan kata kunci `const` tetapi tidak pernah memakainya: menuliskannya justru error kompilasi. `goto` juga dipesan dengan cara yang sama.'))

d('types', ('Whole number type', 'Tipe bilangan bulat'),
  ['int  # any size', 'number / bigint', 'number / bigint', 'int, int64', 'int, long', 'i32, i64', 'int, long', 'int, long long', 'int, long', 'Int, Long', 'int', 'Integer  # any size'],
  ('Python and Ruby integers grow as large as needed. The others have fixed sizes and overflow: Java, Go, C# and Kotlin wrap around, Rust stops with a panic in debug builds, and in C and C++ signed overflow is undefined behaviour. JavaScript uses one `number` type for whole and decimal numbers, plus `BigInt` for big whole numbers.',
   'Bilangan bulat di Python dan Ruby bisa membesar sesuai kebutuhan. Bahasa lain punya ukuran tetap dan bisa overflow: Java, Go, C#, dan Kotlin berputar balik, Rust berhenti dengan panic di build debug, dan di C serta C++ overflow bilangan bertanda adalah perilaku yang tidak terdefinisi. JavaScript memakai satu tipe `number` untuk bilangan bulat dan desimal, ditambah `BigInt` untuk bilangan bulat besar.'),
  ('In JavaScript, `typeof null` is `"object"`. It is a bug from the very first version in 1995 that can no longer be fixed without breaking existing websites.',
   'Di JavaScript, `typeof null` bernilai `"object"`. Ini bug dari versi pertama tahun 1995 yang tidak bisa diperbaiki lagi tanpa merusak situs web yang sudah ada.'))

d('convert', ('Text to number', 'Teks ke bilangan'),
  ['int("42")', 'Number("42")', 'Number("42")', 'strconv.Atoi("42")', 'Integer.parseInt("42")', '"42".parse::<i32>()', 'strtol("42", NULL, 10)', 'std::stoi("42")', 'int.Parse("42")', '"42".toInt()', '(int) "42"', '"42".to_i'],
  ('Strict languages make you deal with bad input: Go and Rust return an error value you must check, Python, Java, C# and Kotlin raise an exception (or offer `TryParse` and `toIntOrNull`). Loose ones guess: PHP\'s `(int) "12abc"` and Ruby\'s `"12abc".to_i` give 12, and JavaScript\'s `Number("12abc")` gives `NaN`.',
   'Bahasa yang ketat memaksamu menangani input yang buruk: Go dan Rust mengembalikan nilai error yang harus dicek, Python, Java, C#, dan Kotlin melempar exception (atau menyediakan `TryParse` dan `toIntOrNull`). Bahasa yang longgar menebak: `(int) "12abc"` di PHP dan `"12abc".to_i` di Ruby menghasilkan 12, dan `Number("12abc")` di JavaScript menghasilkan `NaN`.'),
  ('In JavaScript, `"5" - 2` is `3` but `"5" + 2` is `"52"`: minus only works on numbers, while plus prefers joining text.',
   'Di JavaScript, `"5" - 2` hasilnya `3` tetapi `"5" + 2` hasilnya `"52"`: tanda minus hanya bekerja untuk bilangan, sedangkan plus lebih memilih menggabungkan teks.'))

d('arithmetic', ('Whole-number division', 'Pembagian bilangan bulat'),
  ['7 // 2', 'Math.trunc(7 / 2)', 'Math.trunc(7 / 2)', '7 / 2', '7 / 2', '7 / 2', '7 / 2', '7 / 2', '7 / 2', '7 / 2', 'intdiv(7, 2)', '7 / 2'],
  ('Dividing two integers gives an integer in most languages, but in Python 3, JavaScript and PHP `7 / 2` is `3.5`. Negative results differ too: Python and Ruby round down (`-7 // 2` is `-4`), while the C family, Go, Rust, Kotlin and PHP\'s `intdiv` round toward zero (`-7 / 2` is `-3`).',
   'Membagi dua bilangan bulat menghasilkan bilangan bulat di kebanyakan bahasa, tetapi di Python 3, JavaScript, dan PHP `7 / 2` hasilnya `3.5`. Hasil negatif juga berbeda: Python dan Ruby membulatkan ke bawah (`-7 // 2` hasilnya `-4`), sedangkan keluarga C, Go, Rust, Kotlin, dan `intdiv` di PHP membulatkan ke arah nol (`-7 / 2` hasilnya `-3`).'),
  ('In Python 2, `7 / 2` gave `3`. Changing `/` to true division (PEP 238) was one of the changes that made Python 3 incompatible with Python 2.',
   'Di Python 2, `7 / 2` menghasilkan `3`. Mengubah `/` menjadi pembagian sungguhan (PEP 238) adalah salah satu perubahan yang membuat Python 3 tidak kompatibel dengan Python 2.'))
