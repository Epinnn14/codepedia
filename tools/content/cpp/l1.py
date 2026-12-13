import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What C++ is for, main and std::cout, std::format, compiling before running, reading compiler errors, and how the standard library guards against some mistakes.',
   'Untuk apa C++ dibuat, main dan std::cout, std::format, mengompilasi sebelum menjalankan, membaca error compiler, dan cara pustaka standar menjaga dari sebagian kesalahan.'),
  15, [
  M('''
  ## What C++ is

  C++ grew out of C in the 1980s and adds classes, templates, a large standard library and automatic resource management, while keeping C's speed and direct access to memory. It powers game engines (Unreal), browsers (Chrome, Firefox), databases, trading systems, compilers and much of the software where performance matters. Modern C++ (C++11 and later) looks quite different from old C++: you rarely write `new` and `delete` by hand.

  On this page your program is compiled as C++20 by the real `clang` compiler built for WebAssembly. Two features are switched off here to keep programs small: **exceptions** and run-time type information. Lesson 13 shows how errors are handled with and without exceptions.
  ''', '''
  ## Apa itu C++

  C++ tumbuh dari C pada tahun 1980-an dan menambahkan class, template, pustaka standar yang besar, serta pengelolaan sumber daya otomatis, sambil mempertahankan kecepatan C dan akses langsung ke memori. C++ menggerakkan game engine (Unreal), browser (Chrome, Firefox), database, sistem trading, compiler, dan banyak perangkat lunak yang mementingkan performa. C++ modern (C++11 ke atas) terlihat cukup berbeda dari C++ lama: kamu jarang menulis `new` dan `delete` secara manual.

  Di halaman ini programmu dikompilasi sebagai C++20 oleh compiler `clang` sungguhan yang dibangun untuk WebAssembly. Dua fitur dimatikan di sini agar program tetap kecil: **exception** dan informasi tipe saat berjalan (RTTI). Pelajaran 13 menunjukkan cara menangani error dengan dan tanpa exception.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  A C++ program starts in `int main()`. `#include <iostream>` brings in the stream library; `std::cout << value` sends values to standard output, and `<<` can be chained. `std::` is the namespace of the standard library. `'\\n'` ends the line. Since C++20, `std::format` from `<format>` builds text with `{}` placeholders, like Python's `format`.
  ''', '''
  ## Program pertamamu

  Program C++ dimulai di `int main()`. `#include <iostream>` membawa pustaka stream; `std::cout << nilai` mengirim nilai ke standard output, dan `<<` bisa dirangkai. `std::` adalah namespace pustaka standar. `'\\n'` mengakhiri baris. Sejak C++20, `std::format` dari `<format>` menyusun teks dengan placeholder `{}`, seperti `format` di Python.
  '''),
  R(X(r'''
  #include <format>
  #include <iostream>

  int main() {
      std::cout << "hello what can we build now?\n";
      int year = 2026;
      std::cout << 20 << " lessons in " << year << '\n';
      std::cout << std::format("{} lessons in {}\n", 20, year);
      std::cout << "no newline, ";
      std::cout << "then one" << std::endl; // endl also flushes the output
      return 0;
  }
  ''')),
  M('''
  Returning `0` from `main` means success; `main` is the only function where the `return` may be left out. Prefer `'\\n'` over `std::endl`, which also flushes the buffer and is slower in loops.

  ## Comments and compile errors

  `//` comments run to the end of the line and `/* … */` can span lines. C++ is compiled to machine code before it runs: the compiler checks syntax and types, and when it refuses it prints the file, line and column, the problem and often a hint.
  ''', '''
  Mengembalikan `0` dari `main` berarti berhasil; `main` adalah satu-satunya fungsi yang `return`-nya boleh dihilangkan. Utamakan `'\\n'` daripada `std::endl`, yang juga mengosongkan buffer dan lebih lambat di dalam loop.

  ## Komentar dan error kompilasi

  Komentar `//` berlaku sampai akhir baris dan `/* … */` bisa membentang beberapa baris. C++ dikompilasi menjadi kode mesin sebelum berjalan: compiler memeriksa sintaks dan tipe, dan ketika menolak ia mencetak file, baris, dan kolom, masalahnya, serta sering kali sebuah petunjuk.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  // Adds 11% tax to a price in rupiah.
  int with_tax(int price) {
      return price + price * 11 / 100;
  }

  int main() {
      std::cout << "start\n";
      std::string price = "12500";
      int total = with_tax(price);
      std::cout << total << '\n';
  }
  ''')),
  M('''
  The compiler explains that no conversion turns a `std::string` into an `int`, and points at the argument. Nothing runs, so `start` is not printed. Template-heavy code can produce long messages: read the **first** error first, since later ones are often consequences of it.

  ## Safety nets and undefined behaviour

  Like C, C++ does not check most mistakes at run time: reading past the end of an array with `[]` is undefined behaviour. The standard library offers checked alternatives: `v.at(i)` checks the index. Normally it throws an exception; here, with exceptions off, it stops the program with a message instead, which is still far better than silently reading garbage.
  ''', '''
  Compiler menjelaskan bahwa tidak ada konversi yang mengubah `std::string` menjadi `int`, lalu menunjuk argumennya. Tidak ada yang berjalan, jadi `start` tidak tercetak. Kode yang banyak memakai template bisa menghasilkan pesan panjang: baca error **pertama** lebih dulu, karena error berikutnya sering hanya akibat dari yang pertama.

  ## Jaring pengaman dan undefined behaviour

  Seperti C, C++ tidak memeriksa sebagian besar kesalahan saat berjalan: membaca melewati akhir array dengan `[]` adalah undefined behaviour. Pustaka standar menawarkan alternatif yang diperiksa: `v.at(i)` memeriksa indeksnya. Biasanya ia melempar exception; di sini, dengan exception dimatikan, ia menghentikan program dengan pesan, yang tetap jauh lebih baik daripada diam-diam membaca sampah.
  '''),
  R(X(r'''
  #include <iostream>
  #include <vector>

  int main() {
      std::vector<int> scores = {90, 75};
      std::cout << "first " << scores.at(0) << ", size " << scores.size() << '\n';
      std::cout << "before\n";
      std::cout << scores.at(2) << '\n'; // index 2 does not exist
      std::cout << "never printed\n";
  }
  ''')),
  M('''
  The message names the problem (`out_of_range`) and the program stops. On a normal desktop build the same line throws an exception you could catch.
  ''', '''
  Pesannya menyebut masalahnya (`out_of_range`) dan program berhenti. Pada build desktop biasa, baris yang sama melempar exception yang bisa ditangkap.
  '''),
], [
  Q(('Where does a C++ program start?', 'Di mana program C++ dimulai?'),
    [('At `int main()`', 'Di `int main()`'), ('At the first class', 'Di class pertama'), ('At `#include`', 'Di `#include`')], 0,
    ('main may omit its return statement.', 'main boleh tidak menulis pernyataan return.')),
  Q(('What does `std::` mean in `std::cout`?', 'Apa arti `std::` di `std::cout`?'),
    [('The standard library namespace', 'Namespace pustaka standar'), ('A type', 'Sebuah tipe'), ('A comment', 'Komentar')], 0,
    ('Names are grouped in namespaces.', 'Nama dikelompokkan dalam namespace.')),
  Q(('What does `v.at(i)` add over `v[i]`?', 'Apa tambahan `v.at(i)` dibanding `v[i]`?'),
    [('A bounds check', 'Pemeriksaan batas'), ('Speed', 'Kecepatan'), ('Nothing', 'Tidak ada')], 0,
    ('[] does not check.', '[] tidak memeriksa.')),
  Q(('Which error should you read first in a long compiler message?', 'Error mana yang sebaiknya dibaca lebih dulu dalam pesan compiler yang panjang?'),
    [('The last one', 'Yang terakhir'), ('The first one', 'Yang pertama'), ('Any', 'Yang mana saja')], 1,
    ('Later errors are often follow-ups.', 'Error berikutnya sering hanya lanjutan.')),
])

lesson(L, 'variables', ('Variables, values and types', 'Variabel, nilai, dan tipe'),
  ('Declaring variables, int, double, char, bool and std::string, auto, brace initialisation and narrowing, const and constexpr, sizes, and static_cast.',
   'Mendeklarasikan variabel, int, double, char, bool, dan std::string, auto, inisialisasi kurung kurawal dan narrowing, const dan constexpr, ukuran, serta static_cast.'),
  20, [
  M('''
  ## Declaring variables

  A variable has a type and a name: `int count = 3;`. Common types: `int` (whole numbers), `double` (decimals), `char` (one character), `bool` (`true`/`false`) and `std::string` (text, from `<string>`). `auto` lets the compiler deduce the type from the initial value; the variable still has one fixed type. Local variables of built-in types are **not** initialised automatically, so always give a value.

  **Brace initialisation** `int n{3};` works for every type and refuses **narrowing** conversions that lose information, such as putting `2.7` into an `int`.
  ''', '''
  ## Mendeklarasikan variabel

  Variabel punya tipe dan nama: `int count = 3;`. Tipe yang umum: `int` (bilangan bulat), `double` (desimal), `char` (satu karakter), `bool` (`true`/`false`), dan `std::string` (teks, dari `<string>`). `auto` membiarkan compiler menyimpulkan tipe dari nilai awalnya; variabelnya tetap punya satu tipe yang tetap. Variabel lokal bertipe bawaan **tidak** diinisialisasi otomatis, jadi selalu beri nilai.

  **Inisialisasi kurung kurawal** `int n{3};` bekerja untuk setiap tipe dan menolak konversi **narrowing** yang kehilangan informasi, seperti memasukkan `2.7` ke `int`.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  int main() {
      int count = 3;
      count += 1;
      double price{12500.5};
      char grade = 'A';
      bool paid = true;
      std::string name = "Sari";
      auto city = std::string("Bandung"); // auto: std::string
      auto items = 4;                      // auto: int
      std::cout << count << ' ' << price << ' ' << grade << ' ' << paid << ' ' << name << ' ' << city << ' ' << items << '\n';
      std::cout << std::boolalpha << paid << ' ' << name.size() << '\n';
  }
  ''')),
  M('''
  `bool` prints as `1` unless you send `std::boolalpha` to the stream. `name.size()` asks the string for its length: `std::string` is a class with methods, unlike C's character arrays.
  ''', '''
  `bool` tercetak sebagai `1` kecuali kamu mengirim `std::boolalpha` ke stream. `name.size()` menanyakan panjang string itu: `std::string` adalah class yang punya method, tidak seperti array karakter di C.
  '''),
  R(X(r'''
  #include <iostream>

  int main() {
      int whole{2.7}; // narrowing: rejected by brace initialisation
      std::cout << whole << '\n';
  }
  ''')),
  M('''
  With `int whole = 2.7;` the fraction would be dropped silently; the braces turn that into a compile error.

  ## Constants and sizes

  `const` makes a variable read-only. `constexpr` goes further: the value must be known at compile time, so it can size arrays and be used in other constant expressions. `sizeof` gives the size in bytes; `<cstdint>` offers exact sizes such as `std::int64_t`, and `std::numeric_limits<T>` reports the range of a type.

  ## Conversions

  Mixing types converts silently (an `int` meeting a `double` becomes a `double`). Write conversions you mean with `static_cast<T>(value)`: it is easy to search for and refuses unrelated conversions that a C-style cast would allow.
  ''', '''
  Dengan `int whole = 2.7;` pecahannya akan dibuang diam-diam; kurung kurawal mengubahnya menjadi error kompilasi.

  ## Konstanta dan ukuran

  `const` membuat variabel hanya-baca. `constexpr` lebih jauh lagi: nilainya harus diketahui saat kompilasi, sehingga bisa menentukan ukuran array dan dipakai di ekspresi konstan lain. `sizeof` memberi ukuran dalam byte; `<cstdint>` menawarkan ukuran pasti seperti `std::int64_t`, dan `std::numeric_limits<T>` melaporkan rentang sebuah tipe.

  ## Konversi

  Mencampur tipe mengonversi diam-diam (`int` yang bertemu `double` menjadi `double`). Tulis konversi yang kamu maksud dengan `static_cast<T>(nilai)`: mudah dicari dan menolak konversi tak berkaitan yang masih diizinkan cast gaya C.
  '''),
  R(X(r'''
  #include <cstdint>
  #include <iostream>
  #include <limits>

  constexpr double TAX_RATE = 0.11;
  constexpr int DAYS = 7;

  int main() {
      const int max_users = 100;
      int week[DAYS] = {}; // constexpr can size an array
      std::cout << max_users << ' ' << TAX_RATE << ' ' << sizeof week / sizeof week[0] << '\n';
      std::cout << sizeof(int) << ' ' << sizeof(long long) << ' ' << sizeof(double) << '\n';
      std::cout << std::numeric_limits<int>::max() << '\n';
      std::int64_t population = 8'100'000'000; // ' separates digits
      std::cout << population << '\n';

      int total = 7, people = 2;
      std::cout << total / people << ' ' << static_cast<double>(total) / people << '\n';
      std::cout << static_cast<int>(9.99) << ' ' << static_cast<char>(65) << '\n';
  }
  ''')),
  M('''
  `7 / 2` is `3` because both operands are `int`; casting one of them to `double` gives `3.5`. Digit separators (`8'100'000'000`) make long numbers readable.
  ''', '''
  `7 / 2` bernilai `3` karena kedua operannya `int`; meng-cast salah satunya ke `double` memberi `3.5`. Pemisah digit (`8'100'000'000`) membuat angka panjang mudah dibaca.
  '''),
], [
  Q(('What does `auto x = 4;` make x?', 'Menjadi apa x pada `auto x = 4;`?'),
    [('An int', 'Sebuah int'), ('Any type, changeable later', 'Tipe apa saja, bisa diubah nanti'), ('A string', 'Sebuah string')], 0,
    ('The type is fixed once deduced.', 'Tipenya tetap setelah disimpulkan.')),
  Q(('Why does `int n{2.7};` fail to compile?', 'Mengapa `int n{2.7};` gagal dikompilasi?'),
    [('Braces reject narrowing conversions', 'Kurung kurawal menolak konversi narrowing'), ('2.7 is too large', '2.7 terlalu besar'), ('Braces are only for arrays', 'Kurung kurawal hanya untuk array')], 0,
    ('= would drop the fraction silently.', '= akan membuang pecahan diam-diam.')),
  Q(('What is the difference between `const` and `constexpr`?', 'Apa beda `const` dan `constexpr`?'),
    [('constexpr must be known at compile time', 'constexpr harus diketahui saat kompilasi'), ('None', 'Tidak ada'), ('const is faster', 'const lebih cepat')], 0,
    ('constexpr can size arrays.', 'constexpr bisa menentukan ukuran array.')),
  Q(('Which cast should you use to turn an int into a double explicitly?', 'Cast mana yang sebaiknya dipakai untuk mengubah int menjadi double secara eksplisit?'),
    [('`static_cast<double>(n)`', '`static_cast<double>(n)`'), ('`(double)n` only', 'Hanya `(double)n`'), ('`reinterpret_cast`', '`reinterpret_cast`')], 0,
    ('It is checked and searchable.', 'Ia diperiksa dan mudah dicari.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic and integer division, %, increment and compound assignment, comparisons and logic with short-circuiting, bitwise operators, overflow, and <cmath>.',
   'Aritmetika dan pembagian bilangan bulat, %, increment dan assignment gabungan, perbandingan dan logika dengan short-circuit, operator bitwise, overflow, dan <cmath>.'),
  20, [
  M('''
  ## Arithmetic

  `+ - * /` follow the usual precedence; dividing two integers truncates toward zero, and `%` gives the remainder with the sign of the left operand. `x += 5` updates in place and `++x` adds one. `<cmath>` provides `std::pow`, `std::sqrt`, `std::round`, `std::abs` and friends for `double`.
  ''', '''
  ## Aritmetika

  `+ - * /` mengikuti prioritas yang biasa; membagi dua bilangan bulat memotong ke arah nol, dan `%` memberi sisa bagi dengan tanda operan kirinya. `x += 5` memperbarui di tempat dan `++x` menambah satu. `<cmath>` menyediakan `std::pow`, `std::sqrt`, `std::round`, `std::abs`, dan kawan-kawannya untuk `double`.
  '''),
  R(X(r'''
  #include <cmath>
  #include <format>
  #include <iostream>

  int main() {
      std::cout << 17 + 5 << ' ' << 17 - 5 << ' ' << 17 * 5 << ' ' << 17 / 5 << ' ' << 17 % 5 << '\n';
      std::cout << -7 / 2 << ' ' << -7 % 2 << ' ' << 17 / 5.0 << '\n';
      std::cout << std::pow(2, 10) << ' ' << std::sqrt(81.0) << ' ' << std::round(2.5) << ' ' << std::abs(-4) << '\n';
      int stock = 10;
      stock -= 3;
      stock *= 2;
      ++stock;
      std::cout << stock << '\n';
      int seconds = 3725;
      std::cout << std::format("{}:{:02}:{:02}\n", seconds / 3600, seconds % 3600 / 60, seconds % 60);
  }
  ''')),
  M('''
  `std::round(2.5)` rounds halves away from zero, giving 3. `{:02}` in `std::format` pads to two digits with zeros.

  ## Comparison and logic

  Comparisons give a `bool`. `&&`, `||` and `!` combine them and **short-circuit**: the right side of `a && b` is not evaluated when `a` is false, which makes guards like `n != 0 && total / n > 10` safe. C++20 adds the three-way comparison `<=>` (lesson 11).
  ''', '''
  `std::round(2.5)` membulatkan setengah menjauhi nol, menghasilkan 3. `{:02}` di `std::format` mengisi nol sampai dua digit.

  ## Perbandingan dan logika

  Perbandingan menghasilkan `bool`. `&&`, `||`, dan `!` menggabungkannya dan melakukan **short-circuit**: sisi kanan `a && b` tidak dievaluasi ketika `a` salah, sehingga penjaga seperti `n != 0 && total / n > 10` aman. C++20 menambahkan perbandingan tiga arah `<=>` (pelajaran 11).
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  int main() {
      int age = 20, n = 0, total = 50;
      std::cout << std::boolalpha;
      std::cout << (age >= 18) << ' ' << (age == 21) << ' ' << (age != 21) << '\n';
      std::cout << (age > 18 && age < 30) << ' ' << (age < 13 || age > 60) << ' ' << !(age > 18) << '\n';
      if (n != 0 && total / n > 10) {
          std::cout << "high average\n";
      } else {
          std::cout << "no average\n";
      }
      std::string a = "apple", b = "banana";
      std::cout << (a < b) << ' ' << (a == "apple") << '\n'; // strings compare by content
  }
  ''')),
  M('''
  Unlike C strings, `std::string` compares by content with `==` and `<`.

  ## Bits and overflow

  `& | ^ ~ << >>` work on individual bits, useful for flags. Unsigned types wrap around on overflow; signed overflow is undefined behaviour, so check before computing when values can grow. `std::numeric_limits<int>::max()` tells you the limit.
  ''', '''
  Berbeda dengan string C, `std::string` dibandingkan berdasarkan isinya dengan `==` dan `<`.

  ## Bit dan overflow

  `& | ^ ~ << >>` bekerja pada bit-bit individual, berguna untuk flag. Tipe unsigned berputar saat overflow; overflow bertanda adalah undefined behaviour, jadi periksa sebelum menghitung ketika nilainya bisa membesar. `std::numeric_limits<int>::max()` memberi tahu batasnya.
  '''),
  R(X(r'''
  #include <cstdint>
  #include <iostream>
  #include <limits>

  enum Permission : unsigned { READ = 1, WRITE = 2, EXEC = 4 };

  int main() {
      unsigned perms = READ | WRITE;
      std::cout << perms << ' ' << ((perms & WRITE) != 0) << ' ' << ((perms & EXEC) != 0) << '\n';
      perms &= ~WRITE;
      std::cout << perms << ' ' << (1 << 10) << ' ' << (0x2A ^ 0xFF) << '\n';

      std::uint8_t level = 255;
      ++level;
      std::cout << "wrapped to " << static_cast<int>(level) << '\n';

      int big = std::numeric_limits<int>::max() - 5, step = 10;
      if (big > std::numeric_limits<int>::max() - step) {
          std::cout << "adding " << step << " would overflow\n";
      }
  }
  ''')),
  M('''
  `std::uint8_t` is a character type, so `static_cast<int>` is needed to print it as a number.
  ''', '''
  `std::uint8_t` adalah tipe karakter, jadi `static_cast<int>` dibutuhkan untuk mencetaknya sebagai angka.
  '''),
], [
  Q(('What is `17 / 5` in C++?', 'Berapa `17 / 5` di C++?'),
    [('3.4', '3.4'), ('3', '3'), ('4', '4')], 1,
    ('Both operands are ints.', 'Kedua operan int.')),
  Q(('Why is `n != 0 && total / n > 10` safe for n = 0?', 'Mengapa `n != 0 && total / n > 10` aman untuk n = 0?'),
    [('&& short-circuits', '&& melakukan short-circuit'), ('Division by zero returns 0', 'Pembagian dengan nol mengembalikan 0'), ('It is not', 'Tidak aman')], 0,
    ('The division never runs.', 'Pembagiannya tidak pernah berjalan.')),
  Q(('How does `std::string` compare with `==`?', 'Bagaimana `std::string` dibandingkan dengan `==`?'),
    [('By content', 'Berdasarkan isi'), ('By address', 'Berdasarkan alamat'), ('It cannot', 'Tidak bisa')], 0,
    ('Unlike C char arrays.', 'Tidak seperti array char di C.')),
  Q(('Is signed integer overflow defined?', 'Apakah overflow integer bertanda terdefinisi?'),
    [('Yes, it wraps', 'Ya, berputar'), ('No, it is undefined behaviour', 'Tidak, itu undefined behaviour'), ('It throws', 'Melempar exception')], 1,
    ('Unsigned wraps.', 'Unsigned berputar.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('std::string basics, size, substr, find and replace, concatenation and comparison, std::string_view, looping over characters, changing case, and std::format.',
   'Dasar std::string, size, substr, find dan replace, penggabungan dan perbandingan, std::string_view, menelusuri karakter, mengubah besar kecil huruf, dan std::format.'),
  25, [
  M('''
  ## std::string

  `std::string` owns its characters and manages memory for you: it grows as you append, copies when you copy it, and frees itself when it goes out of scope. Useful members: `size()`, `empty()`, `substr(pos, len)`, `find(text)` (returns `std::string::npos` when missing), `replace`, `starts_with` and `ends_with` (C++20), `+` and `+=` to join. Indexing with `[i]` gives a `char`; `at(i)` checks the index.
  ''', '''
  ## std::string

  `std::string` memiliki karakter-karakternya dan mengelola memori untukmu: membesar saat kamu menambahkan, menyalin saat kamu menyalinnya, dan membebaskan dirinya ketika keluar dari cakupan. Member yang berguna: `size()`, `empty()`, `substr(pos, len)`, `find(teks)` (mengembalikan `std::string::npos` jika tidak ada), `replace`, `starts_with` dan `ends_with` (C++20), `+` dan `+=` untuk menggabungkan. Mengindeks dengan `[i]` memberi sebuah `char`; `at(i)` memeriksa indeksnya.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  int main() {
      std::string email = "sari.dewi@example.com";
      auto at = email.find('@');
      std::cout << email.size() << ' ' << at << '\n';
      std::cout << email.substr(0, at) << " | " << email.substr(at + 1) << '\n';
      std::cout << std::boolalpha << email.ends_with(".com") << ' ' << (email.find("xyz") == std::string::npos) << '\n';

      std::string greeting = "Hello";
      greeting += ", ";
      greeting = greeting + "World";
      greeting.replace(0, 5, "Halo");
      std::cout << greeting << ' ' << greeting[0] << ' ' << greeting.back() << '\n';

      std::string copy = greeting; // an independent copy
      copy[0] = 'h';
      std::cout << greeting << " / " << copy << '\n';
  }
  ''')),
  M('''
  Copying a `std::string` copies its characters, so changing `copy` leaves `greeting` alone. Positions are `std::size_t` values counted from 0.

  ## Looping and changing case

  A range-based `for` visits each character. `<cctype>` functions such as `std::toupper` and `std::isdigit` work on single characters (cast to `unsigned char` first), and `<algorithm>` applies them to the whole string with `std::transform`. Like C, these work byte by byte, so UTF-8 letters such as `é` take two bytes.
  ''', '''
  Menyalin `std::string` menyalin karakter-karakternya, jadi mengubah `copy` tidak menyentuh `greeting`. Posisi berupa nilai `std::size_t` yang dihitung dari 0.

  ## Menelusuri dan mengubah besar kecil huruf

  `for` berbasis rentang mengunjungi setiap karakter. Fungsi `<cctype>` seperti `std::toupper` dan `std::isdigit` bekerja pada karakter tunggal (cast ke `unsigned char` dulu), dan `<algorithm>` menerapkannya ke seluruh string dengan `std::transform`. Seperti C, fungsi-fungsi ini bekerja per byte, jadi huruf UTF-8 seperti `é` memakai dua byte.
  '''),
  R(X(r'''
  #include <algorithm>
  #include <cctype>
  #include <iostream>
  #include <string>

  int main() {
      std::string text = "Halo, Dunia 2026";
      int digits = 0;
      for (char c : text) {
          if (std::isdigit(static_cast<unsigned char>(c))) {
              ++digits;
          }
      }
      std::string upper = text;
      std::transform(upper.begin(), upper.end(), upper.begin(),
                     [](unsigned char c) { return static_cast<char>(std::toupper(c)); });
      std::string reversed(text.rbegin(), text.rend());
      std::cout << upper << ", " << digits << " digits\n" << reversed << '\n';
      std::cout << std::string(10, '-') << '\n';
      std::cout << std::string("café").size() << " bytes\n";
  }
  ''')),
  M('''
  `std::string(text.rbegin(), text.rend())` builds a string from a reversed range of characters, and `std::string(10, '-')` repeats a character. The lambda `[](unsigned char c) { … }` is a small inline function (lesson 16).

  ## string_view and format

  `std::string_view` is a lightweight **view** of characters owned by someone else: no copy, no allocation. Use it for function parameters that only read text; it accepts `std::string`, literals and parts of strings. Never keep a `string_view` longer than the text it points to. `std::format` builds strings with width, alignment and precision: `{:<8}` left-aligns in 8 columns, `{:>6.2f}` right-aligns a number with 2 decimals.
  ''', '''
  `std::string(text.rbegin(), text.rend())` membangun string dari rentang karakter yang terbalik, dan `std::string(10, '-')` mengulang sebuah karakter. Lambda `[](unsigned char c) { … }` adalah fungsi kecil sebaris (pelajaran 16).

  ## string_view dan format

  `std::string_view` adalah **tampilan** ringan atas karakter yang dimiliki pihak lain: tanpa salinan, tanpa alokasi. Pakai untuk parameter fungsi yang hanya membaca teks; ia menerima `std::string`, literal, dan bagian dari string. Jangan pernah menyimpan `string_view` lebih lama dari teks yang ditunjuknya. `std::format` menyusun string dengan lebar, perataan, dan presisi: `{:<8}` rata kiri dalam 8 kolom, `{:>6.2f}` rata kanan untuk angka dengan 2 desimal.
  '''),
  R(X(r'''
  #include <format>
  #include <iostream>
  #include <string>
  #include <string_view>

  int count_char(std::string_view text, char wanted) {
      int n = 0;
      for (char c : text) {
          n += c == wanted;
      }
      return n;
  }

  int main() {
      std::string sentence = "banana bread";
      std::cout << count_char(sentence, 'a') << ' ' << count_char("abracadabra", 'a') << '\n';
      std::string_view first_word = std::string_view(sentence).substr(0, 6);
      std::cout << first_word << ' ' << first_word.size() << '\n';

      std::cout << std::format("{:<8}|{:>6.2f}|{:^7}|{:x}\n", "tea", 4.5, "mid", 255);
      std::string label = std::format("order-{:03}", 7);
      std::cout << label << '\n';
  }
  ''')),
], [
  Q(('What does `s.find("x")` return when "x" is not in s?', 'Apa yang dikembalikan `s.find("x")` ketika "x" tidak ada di s?'),
    [('-1', '-1'), ('`std::string::npos`', '`std::string::npos`'), ('0', '0')], 1,
    ('Compare the result with npos.', 'Bandingkan hasilnya dengan npos.')),
  Q(('What happens to `a` when you change `b` after `std::string b = a;`?', 'Apa yang terjadi pada `a` ketika kamu mengubah `b` setelah `std::string b = a;`?'),
    [('a changes too', 'a ikut berubah'), ('Nothing, b is a separate copy', 'Tidak ada, b adalah salinan terpisah'), ('Compile error', 'Error kompilasi')], 1,
    ('std::string has value semantics.', 'std::string punya semantik nilai.')),
  Q(('When is `std::string_view` a good parameter type?', 'Kapan `std::string_view` menjadi tipe parameter yang baik?'),
    [('When the function only reads the text', 'Ketika fungsi hanya membaca teks'), ('When it stores the text for later', 'Ketika ia menyimpan teks untuk nanti'), ('Never', 'Tidak pernah')], 0,
    ('A view must not outlive the text.', 'Sebuah view tidak boleh hidup lebih lama dari teksnya.')),
  Q(('What does `{:>6.2f}` do in std::format?', 'Apa yang dilakukan `{:>6.2f}` di std::format?'),
    [('Right-aligns in 6 columns with 2 decimals', 'Rata kanan dalam 6 kolom dengan 2 desimal'), ('Prints 6 decimals', 'Mencetak 6 desimal'), ('Left-aligns', 'Rata kiri')], 0,
    ('Alignment, width, precision, type.', 'Perataan, lebar, presisi, tipe.')),
])
