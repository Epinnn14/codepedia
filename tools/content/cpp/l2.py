import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('Reading with std::cin >> and checking the stream, reading lines with std::getline, parsing with std::istringstream and std::from_chars, formatting with iomanip and std::format, and std::cerr.',
   'Membaca dengan std::cin >> dan memeriksa stream, membaca baris dengan std::getline, mem-parse dengan std::istringstream dan std::from_chars, memformat dengan iomanip dan std::format, serta std::cerr.'),
  25, [
  M('''
  ## Reading values

  `std::cin >> x` skips whitespace and reads one value of `x`'s type. The expression returns the stream, which converts to `false` when reading failed (end of input or text that is not a number), so `while (std::cin >> x)` reads values until there are none left. After a failure the stream stays in a failed state until you call `std::cin.clear()`.
  ''', '''
  ## Membaca nilai

  `std::cin >> x` melewati whitespace lalu membaca satu nilai bertipe `x`. Ekspresinya mengembalikan stream, yang berubah menjadi `false` ketika pembacaan gagal (input habis atau teks yang bukan angka), sehingga `while (std::cin >> x)` membaca nilai sampai tidak ada lagi. Setelah gagal, stream tetap dalam keadaan gagal sampai kamu memanggil `std::cin.clear()`.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  int main() {
      std::string name;
      int age;
      if (!(std::cin >> name >> age)) {
          std::cout << "expected a name and an age\n";
          return 1;
      }
      std::cout << name << " will be " << age + 1 << " next year\n";

      double value, sum = 0;
      int count = 0;
      while (std::cin >> value) {
          sum += value;
          ++count;
      }
      std::cout << count << " numbers, sum " << sum << '\n';
  }
  '''), 'Sari 24\n1.5 2.25\n3\n'),
  M('''
  `>>` into a `std::string` reads one word; the string grows as needed, so there is no buffer to overflow.

  ## Reading lines

  `std::getline(std::cin, line)` reads a whole line without its newline, and also returns the stream, so it fits in a `while`. To parse a line, wrap it in a `std::istringstream` and read from it with `>>`, or use `std::from_chars` for a strict number check that reports exactly where parsing stopped. Mixing `>>` and `getline` needs care: `>>` leaves the newline behind, so call `std::getline` once more or use `std::ws` to skip it.
  ''', '''
  `>>` ke `std::string` membaca satu kata; string-nya membesar sesuai kebutuhan, jadi tidak ada buffer yang bisa meluap.

  ## Membaca baris

  `std::getline(std::cin, line)` membaca seluruh baris tanpa karakter baris barunya, dan juga mengembalikan stream, jadi cocok di dalam `while`. Untuk mem-parse sebuah baris, bungkus dengan `std::istringstream` lalu baca darinya dengan `>>`, atau pakai `std::from_chars` untuk pemeriksaan angka yang ketat yang melaporkan persis di mana parsing berhenti. Mencampur `>>` dan `getline` butuh kehati-hatian: `>>` meninggalkan karakter baris baru, jadi panggil `std::getline` sekali lagi atau pakai `std::ws` untuk melewatinya.
  '''),
  R(X(r'''
  #include <charconv>
  #include <iostream>
  #include <sstream>
  #include <string>

  int main() {
      std::string line;
      int number = 0;
      while (std::getline(std::cin, line)) {
          ++number;
          if (line.empty()) {
              std::cout << number << ": empty\n";
              continue;
          }
          long value = 0;
          auto [end, error] = std::from_chars(line.data(), line.data() + line.size(), value);
          if (error == std::errc() && end == line.data() + line.size()) {
              std::cout << number << ": " << value << " doubled is " << value * 2 << '\n';
              continue;
          }
          std::istringstream words(line);
          std::string word;
          int count = 0;
          while (words >> word) {
              ++count;
          }
          std::cout << number << ": not a number, " << count << " word(s)\n";
      }
  }
  '''), '21\n12abc\n\nhello big world\n-4\n'),
  M('''
  `std::from_chars` returns a pointer to where it stopped and an error code; requiring it to stop at the end of the line rejects `12abc`. It does not skip spaces and never allocates, which makes it the fastest number parser in the library.

  ## Formatting output

  `<iomanip>` manipulators change how the next values print: `std::setw(8)` sets a width, `std::left`/`std::right` choose alignment, `std::fixed << std::setprecision(2)` fixes two decimals. They are sticky (except `setw`), which is easy to forget; `std::format` keeps formatting local to one call and is usually clearer. `std::cerr` writes to standard error.
  ''', '''
  `std::from_chars` mengembalikan pointer ke tempat ia berhenti dan sebuah kode error; mensyaratkan ia berhenti di akhir baris menolak `12abc`. Ia tidak melewati spasi dan tidak pernah mengalokasikan memori, sehingga menjadi parser angka tercepat di pustaka standar.

  ## Memformat output

  Manipulator `<iomanip>` mengubah cara nilai berikutnya dicetak: `std::setw(8)` mengatur lebar, `std::left`/`std::right` memilih perataan, `std::fixed << std::setprecision(2)` menetapkan dua desimal. Manipulator ini menempel (kecuali `setw`), hal yang mudah terlupa; `std::format` menjaga format tetap lokal untuk satu pemanggilan dan biasanya lebih jelas. `std::cerr` menulis ke standard error.
  '''),
  R(X(r'''
  #include <format>
  #include <iomanip>
  #include <iostream>

  int main() {
      const char *items[] = {"tea", "fried rice", "cake"};
      int qty[] = {2, 1, 3};
      double price[] = {5000, 25000, 18000.5};

      std::cout << std::left << std::setw(12) << "item" << std::right << std::setw(4) << "qty" << std::setw(12) << "total" << '\n';
      std::cout << std::fixed << std::setprecision(2);
      for (int i = 0; i < 3; ++i) {
          std::cout << std::left << std::setw(12) << items[i] << std::right << std::setw(4) << qty[i]
                    << std::setw(12) << qty[i] * price[i] << '\n';
      }
      std::cout << 1.0 / 3 << " (fixed is still on)\n";
      std::cout << std::format("{:<12}{:>4}{:>12.2f}\n", "water", 4, 4 * 3000.0);
      std::cerr << "this line goes to stderr\n";
  }
  ''')),
], [
  Q(('What does `while (std::cin >> x)` stop on?', 'Kapan `while (std::cin >> x)` berhenti?'),
    [('End of input or a value that cannot be read as x', 'Input habis atau nilai yang tidak bisa dibaca sebagai x'), ('A blank line', 'Baris kosong'), ('Never', 'Tidak pernah')], 0,
    ('The stream converts to false.', 'Stream-nya berubah menjadi false.')),
  Q(('What does `std::getline` leave out of the line?', 'Apa yang tidak disertakan `std::getline` dari baris?'),
    [('The newline', 'Karakter baris baru'), ('Spaces', 'Spasi'), ('Nothing', 'Tidak ada')], 0,
    ('>> leaves the newline in the stream.', '>> meninggalkan baris baru di stream.')),
  Q(('Why use `std::from_chars` to validate a number?', 'Mengapa memakai `std::from_chars` untuk memvalidasi angka?'),
    [('It reports where parsing stopped and never throws', 'Ia melaporkan di mana parsing berhenti dan tidak pernah melempar exception'), ('It accepts any text', 'Ia menerima teks apa saja'), ('It prints errors', 'Ia mencetak error')], 0,
    ('Check both the error code and the end pointer.', 'Periksa kode error dan pointer akhirnya.')),
  Q(('Which iomanip setting resets after one value?', 'Pengaturan iomanip mana yang kembali setelah satu nilai?'),
    [('`std::setw`', '`std::setw`'), ('`std::setprecision`', '`std::setprecision`'), ('`std::fixed`', '`std::fixed`')], 0,
    ('The others are sticky.', 'Yang lain menempel.')),
])

lesson(L, 'conditionals', ('Conditions and decisions', 'Kondisi dan keputusan'),
  ('if and else, if with an initialiser, the ternary operator, switch on integers and enum class, fall-through and [[fallthrough]], and keeping branches readable.',
   'if dan else, if dengan penginisialisasi, operator ternary, switch pada integer dan enum class, fall-through dan [[fallthrough]], serta menjaga cabang tetap mudah dibaca.'),
  20, [
  M('''
  ## if and else

  `if (condition) { … } else if (…) { … } else { … }` runs the first branch whose condition is true. Since C++17 an `if` can start with an **initialiser**: `if (auto pos = s.find('@'); pos != std::string::npos) { … }` declares `pos` only for the `if` and its `else`, which keeps helper variables from leaking into the rest of the function.
  ''', '''
  ## if dan else

  `if (kondisi) { … } else if (…) { … } else { … }` menjalankan cabang pertama yang kondisinya benar. Sejak C++17, `if` boleh diawali **penginisialisasi**: `if (auto pos = s.find('@'); pos != std::string::npos) { … }` mendeklarasikan `pos` hanya untuk `if` dan `else`-nya, sehingga variabel bantu tidak bocor ke sisa fungsi.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  std::string grade(int score) {
      if (score < 0 || score > 100) {
          return "invalid";
      } else if (score >= 85) {
          return "A";
      } else if (score >= 70) {
          return "B";
      } else if (score >= 55) {
          return "C";
      }
      return "D";
  }

  int main() {
      for (int s : {92, 70, 69, 12, 101}) {
          std::cout << s << " -> " << grade(s) << '\n';
      }
      std::string email = "budi@example.com";
      if (auto at = email.find('@'); at != std::string::npos) {
          std::cout << "domain: " << email.substr(at + 1) << '\n';
      } else {
          std::cout << "no domain\n";
      }
      int items = 3;
      std::cout << items << (items == 1 ? " item\n" : " items\n");
  }
  ''')),
  M('''
  `for (int s : {92, 70, …})` loops over a brace list directly. The ternary `cond ? a : b` picks one of two values of the same type.

  ## switch and enum class

  `switch` jumps to the matching `case` of an integer, character or enumeration. Without `break`, execution falls into the next case; mark intentional fall-through with `[[fallthrough]];` so the compiler knows it is deliberate. `enum class` creates a scoped enumeration: its values are written `Status::Paid`, do not convert to `int` silently, and a `switch` over it can warn when a value is not handled.
  ''', '''
  `for (int s : {92, 70, …})` langsung melakukan loop atas daftar dalam kurung kurawal. Ternary `kondisi ? a : b` memilih satu dari dua nilai bertipe sama.

  ## switch dan enum class

  `switch` melompat ke `case` yang cocok untuk integer, karakter, atau enumerasi. Tanpa `break`, eksekusi jatuh ke case berikutnya; tandai fall-through yang disengaja dengan `[[fallthrough]];` agar compiler tahu itu memang disengaja. `enum class` membuat enumerasi bercakupan: nilainya ditulis `Status::Paid`, tidak berubah menjadi `int` diam-diam, dan `switch` padanya bisa memperingatkan ketika ada nilai yang belum ditangani.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  enum class Status { Pending, Paid, Shipped, Cancelled };

  std::string describe(Status s) {
      switch (s) {
          case Status::Pending: return "waiting for payment";
          case Status::Paid: return "paid, packing soon";
          case Status::Shipped: return "on the way";
          case Status::Cancelled: return "cancelled";
      }
      return "unknown";
  }

  int main() {
      for (Status s : {Status::Pending, Status::Shipped, Status::Cancelled}) {
          std::cout << describe(s) << '\n';
      }
      for (char c : std::string("aqx?d")) {
          switch (c) {
              case 'a':
              case 'd': std::cout << c << ": move\n"; break;
              case 'q': std::cout << c << ": quit\n"; break;
              case 'x':
                  std::cout << c << ": delete, ";
                  [[fallthrough]];
              case '?': std::cout << c << ": show help\n"; break;
              default: std::cout << c << ": unknown\n";
          }
      }
  }
  ''')),
  M('''
  `describe` has no `default`: if someone adds `Status::Refunded` later, the compiler warns that the `switch` does not handle it, which is exactly what you want. To branch on strings, use `if` with `==`.
  ''', '''
  `describe` tidak punya `default`: jika suatu saat ada yang menambahkan `Status::Refunded`, compiler memperingatkan bahwa `switch` itu belum menanganinya, persis seperti yang diinginkan. Untuk bercabang berdasarkan string, pakai `if` dengan `==`.
  '''),
], [
  Q(('What is the benefit of `if (auto pos = …; pos != npos)`?', 'Apa keuntungan `if (auto pos = …; pos != npos)`?'),
    [('pos only exists inside the if and else', 'pos hanya ada di dalam if dan else'), ('It is faster', 'Lebih cepat'), ('It allows strings in switch', 'Membolehkan string di switch')], 0,
    ('Narrow scopes prevent mistakes.', 'Cakupan sempit mencegah kesalahan.')),
  Q(('How do you write a value of `enum class Status`?', 'Bagaimana menulis nilai dari `enum class Status`?'),
    [('`Paid`', '`Paid`'), ('`Status::Paid`', '`Status::Paid`'), ('`\"Paid\"`', '`\"Paid\"`')], 1,
    ('Scoped enums need the type name.', 'Enum bercakupan butuh nama tipenya.')),
  Q(('What does `[[fallthrough]];` tell the compiler?', 'Apa yang diberitahukan `[[fallthrough]];` kepada compiler?'),
    [('Falling into the next case is intended', 'Jatuh ke case berikutnya memang disengaja'), ('Skip the next case', 'Lewati case berikutnya'), ('End the switch', 'Akhiri switch')], 0,
    ('It silences the fall-through warning.', 'Ia membungkam warning fall-through.')),
  Q(('Why leave out `default` in a switch over an enum class?', 'Mengapa tidak menulis `default` di switch atas enum class?'),
    [('So the compiler warns about unhandled values', 'Agar compiler memperingatkan nilai yang belum ditangani'), ('default is not allowed', 'default tidak diizinkan'), ('It is faster', 'Lebih cepat')], 0,
    ('New enum values then show up as warnings.', 'Nilai enum baru lalu muncul sebagai warning.')),
])

lesson(L, 'loops', ('Loops and repetition', 'Loop dan perulangan'),
  ('Counting for loops, range-based for over containers, while and do-while, break and continue, nested loops, and avoiding off-by-one and unsigned pitfalls.',
   'Loop for yang menghitung, for berbasis rentang atas container, while dan do-while, break dan continue, loop bersarang, serta menghindari jebakan selisih satu dan unsigned.'),
  20, [
  M('''
  ## for and range-based for

  The classic `for (int i = 0; i < n; ++i)` counts. The **range-based for** `for (auto x : container)` visits every element of a vector, array, string or brace list without indexes; write `const auto&` to avoid copying large elements and `auto&` to change them in place. Prefer the range form whenever you do not need the index.
  ''', '''
  ## for dan for berbasis rentang

  `for (int i = 0; i < n; ++i)` klasik digunakan untuk menghitung. **For berbasis rentang** `for (auto x : container)` mengunjungi setiap elemen vector, array, string, atau daftar kurung kurawal tanpa indeks; tulis `const auto&` agar tidak menyalin elemen besar dan `auto&` untuk mengubahnya di tempat. Utamakan bentuk rentang setiap kali kamu tidak butuh indeksnya.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>
  #include <vector>

  int main() {
      for (int i = 0; i < 5; ++i) {
          std::cout << i << ' ';
      }
      std::cout << '\n';
      for (int i = 10; i > 0; i -= 3) {
          std::cout << i << ' ';
      }
      std::cout << '\n';

      std::vector<int> prices = {12000, 5000, 18000, 7500};
      int total = 0;
      for (int p : prices) {
          total += p;
      }
      for (auto& p : prices) {
          p += p / 10; // auto& changes the elements
      }
      std::vector<std::string> names = {"Ana", "Budi", "Cici"};
      for (const auto& name : names) {
          std::cout << name << ' ';
      }
      std::cout << "\ntotal " << total << ", first price now " << prices[0] << '\n';
  }
  ''')),
  M('''
  ## while and do-while

  `while (condition)` repeats while the condition holds and suits loops whose length is not known in advance. `do { … } while (condition);` checks at the end, so the body runs at least once.

  ## Unsigned pitfalls

  `v.size()` returns an unsigned `std::size_t`. Counting down with `for (std::size_t i = v.size() - 1; i >= 0; --i)` never ends, because an unsigned value is always `>= 0`, and `v.size() - 1` is huge for an empty vector. Use a reverse range (`std::views::reverse`, lesson 16), reverse iterators, or count down with `i > 0` and index `i - 1`.
  ''', '''
  ## while dan do-while

  `while (kondisi)` mengulang selama kondisinya terpenuhi dan cocok untuk loop yang panjangnya tidak diketahui sebelumnya. `do { … } while (kondisi);` memeriksa di akhir, jadi badannya berjalan setidaknya sekali.

  ## Jebakan unsigned

  `v.size()` mengembalikan `std::size_t` yang unsigned. Menghitung mundur dengan `for (std::size_t i = v.size() - 1; i >= 0; --i)` tidak pernah berakhir, karena nilai unsigned selalu `>= 0`, dan `v.size() - 1` sangat besar untuk vector kosong. Pakai rentang terbalik (`std::views::reverse`, pelajaran 16), iterator terbalik, atau hitung mundur dengan `i > 0` dan indeks `i - 1`.
  '''),
  R(X(r'''
  #include <iostream>
  #include <vector>

  int main() {
      long balance = 1000000;
      int years = 0;
      while (balance < 2000000) {
          balance += balance * 7 / 100;
          ++years;
      }
      std::cout << "doubled after " << years << " years: " << balance << '\n';

      int digits = 0, number = 90210;
      do {
          ++digits;
          number /= 10;
      } while (number != 0);
      std::cout << digits << " digits\n";

      std::vector<int> v = {1, 2, 3};
      for (std::size_t i = v.size(); i > 0; --i) {
          std::cout << v[i - 1] << ' ';
      }
      for (auto it = v.rbegin(); it != v.rend(); ++it) {
          std::cout << *it * 10 << ' ';
      }
      std::cout << '\n';
  }
  ''')),
  M('''
  ## break, continue and nested loops

  `break` leaves the innermost loop and `continue` jumps to its next turn. To leave several loops at once, put them in a function and `return`, or use a flag in the outer condition.
  ''', '''
  ## break, continue, dan loop bersarang

  `break` keluar dari loop terdalam dan `continue` melompat ke putaran berikutnya. Untuk keluar dari beberapa loop sekaligus, taruh loop-nya di fungsi lalu `return`, atau pakai flag di kondisi loop luar.
  '''),
  R(X(r'''
  #include <array>
  #include <iostream>
  #include <optional>
  #include <utility>

  std::optional<std::pair<int, int>> find_zero(const std::array<std::array<int, 3>, 3>& grid) {
      for (int r = 0; r < 3; ++r) {
          for (int c = 0; c < 3; ++c) {
              if (grid[r][c] == 0) {
                  return std::pair{r, c}; // leaves both loops
              }
          }
      }
      return std::nullopt;
  }

  int main() {
      for (int i = 1; i <= 10; ++i) {
          if (i % 3 == 0) {
              continue;
          }
          if (i > 8) {
              break;
          }
          std::cout << i << ' ';
      }
      std::cout << '\n';
      std::array<std::array<int, 3>, 3> grid{{{1, 2, 3}, {4, 0, 6}, {7, 8, 9}}};
      if (auto pos = find_zero(grid)) {
          std::cout << "zero at row " << pos->first << " col " << pos->second << '\n';
      }
  }
  ''')),
  M('''
  Returning from a function is the cleanest way out of nested loops. `std::optional` (lesson 13) says "maybe a result": `std::nullopt` means none, and `if (auto pos = …)` tests for it.
  ''', '''
  Kembali dari fungsi adalah cara paling bersih keluar dari loop bersarang. `std::optional` (pelajaran 13) berarti "mungkin ada hasil": `std::nullopt` berarti tidak ada, dan `if (auto pos = …)` mengujinya.
  '''),
], [
  Q(('When do you write `const auto&` in a range-based for?', 'Kapan menulis `const auto&` di for berbasis rentang?'),
    [('To read elements without copying them', 'Untuk membaca elemen tanpa menyalinnya'), ('To change them', 'Untuk mengubahnya'), ('Never', 'Tidak pernah')], 0,
    ('auto& changes them in place.', 'auto& mengubahnya di tempat.')),
  Q(('Why does `for (size_t i = n - 1; i >= 0; --i)` never stop?', 'Mengapa `for (size_t i = n - 1; i >= 0; --i)` tidak pernah berhenti?'),
    [('An unsigned value is always >= 0', 'Nilai unsigned selalu >= 0'), ('n is wrong', 'n salah'), ('It does stop', 'Ia berhenti')], 0,
    ('Use i > 0 and index i - 1.', 'Pakai i > 0 dan indeks i - 1.')),
  Q(('Which loop always runs once?', 'Loop mana yang selalu berjalan sekali?'),
    [('while', 'while'), ('do-while', 'do-while'), ('for', 'for')], 1,
    ('Its condition is at the end.', 'Kondisinya ada di akhir.')),
  Q(('What is a clean way to leave two nested loops?', 'Apa cara yang bersih untuk keluar dari dua loop bersarang?'),
    [('Return from a function', 'Kembali dari sebuah fungsi'), ('Two breaks in a row', 'Dua break berturut-turut'), ('continue', 'continue')], 0,
    ('break exits only the inner loop.', 'break hanya keluar dari loop dalam.')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('Declaring and defining functions, passing by value, by reference and by const reference, returning values, default arguments, overloading, recursion and the call stack.',
   'Mendeklarasikan dan mendefinisikan fungsi, pass by value, by reference, dan by const reference, mengembalikan nilai, argumen bawaan, overloading, rekursi, dan call stack.'),
  25, [
  M('''
  ## Functions and parameters

  A function has a return type, a name, parameters and a body. How a parameter is written decides what the function receives:

  - `int n` (**by value**): a copy; changes stay inside the function.
  - `int& n` (**by reference**): an alias for the caller's variable; changes are visible to the caller.
  - `const std::string& s` (**by const reference**): no copy and no changes, the usual choice for large inputs.

  A function must be declared before use; a prototype like `int add(int, int);` at the top is enough.
  ''', '''
  ## Fungsi dan parameter

  Fungsi punya tipe kembalian, nama, parameter, dan badan. Cara parameter ditulis menentukan apa yang diterima fungsi:

  - `int n` (**by value**): sebuah salinan; perubahan tetap di dalam fungsi.
  - `int& n` (**by reference**): alias untuk variabel pemanggil; perubahan terlihat oleh pemanggil.
  - `const std::string& s` (**by const reference**): tanpa salinan dan tanpa perubahan, pilihan yang lazim untuk input besar.

  Fungsi harus dideklarasikan sebelum dipakai; prototipe seperti `int add(int, int);` di bagian atas sudah cukup.
  '''),
  D('call-stack'),
  R(X(r'''
  #include <iostream>
  #include <string>
  #include <vector>

  void try_reset(int n) {
      n = 0; // the copy only
  }

  void reset(int& n) {
      n = 0; // the caller's variable
  }

  double average(const std::vector<int>& values) { // no copy, read-only
      if (values.empty()) {
          return 0;
      }
      long sum = 0;
      for (int v : values) {
          sum += v;
      }
      return static_cast<double>(sum) / values.size();
  }

  struct MinMax {
      int lo, hi;
  };

  MinMax min_max(const std::vector<int>& v) {
      MinMax r{v[0], v[0]};
      for (int x : v) {
          r.lo = std::min(r.lo, x);
          r.hi = std::max(r.hi, x);
      }
      return r;
  }

  int main() {
      int score = 42;
      try_reset(score);
      std::cout << score << ' ';
      reset(score);
      std::cout << score << '\n';
      std::vector<int> data = {7, 3, 9, 4};
      auto [lo, hi] = min_max(data);
      std::cout << average(data) << ' ' << lo << ' ' << hi << '\n';
  }
  ''')),
  M('''
  Returning a small struct and unpacking it with **structured bindings** (`auto [lo, hi] = …`) is the modern way to return several values, instead of output parameters.

  ## Default arguments and overloading

  Parameters can have **default values** (`int width = 10`), which callers may leave out. Several functions may share a name if their parameter types differ (**overloading**); the compiler picks the best match at compile time.
  ''', '''
  Mengembalikan struct kecil lalu membongkarnya dengan **structured binding** (`auto [lo, hi] = …`) adalah cara modern mengembalikan beberapa nilai, alih-alih parameter output.

  ## Argumen bawaan dan overloading

  Parameter boleh punya **nilai bawaan** (`int width = 10`), yang boleh dihilangkan pemanggil. Beberapa fungsi boleh berbagi nama jika tipe parameternya berbeda (**overloading**); compiler memilih yang paling cocok saat kompilasi.
  '''),
  R(X(r'''
  #include <format>
  #include <iostream>
  #include <string>

  std::string line(const std::string& label, int width = 10, char fill = '.') {
      std::string out = label;
      while (out.size() < static_cast<std::size_t>(width)) {
          out += fill;
      }
      return out;
  }

  std::string show(int n) {
      return std::format("int {}", n);
  }
  std::string show(double d) {
      return std::format("double {:.2f}", d);
  }
  std::string show(const std::string& s) {
      return "string \"" + s + "\"";
  }

  int main() {
      std::cout << line("tea") << "|\n" << line("rice", 6) << "|\n" << line("cake", 8, '-') << "|\n";
      std::cout << show(3) << ", " << show(2.5) << ", " << show(std::string("hi")) << '\n';
  }
  ''')),
  M('''
  ## Recursion

  A function may call itself. Each call gets its own frame on the call stack with its own parameters and locals, and a **base case** must stop the recursion. Deep recursion can overflow the stack, so prefer a loop when it is just as clear.
  ''', '''
  ## Rekursi

  Fungsi boleh memanggil dirinya sendiri. Setiap pemanggilan mendapat frame sendiri di call stack dengan parameter dan variabel lokalnya sendiri, dan sebuah **kasus dasar** harus menghentikan rekursinya. Rekursi yang dalam bisa membuat stack meluap, jadi utamakan loop ketika sama jelasnya.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  long long factorial(int n) {
      return n <= 1 ? 1 : n * factorial(n - 1);
  }

  int gcd(int a, int b) {
      return b == 0 ? a : gcd(b, a % b);
  }

  void countdown(int n, const std::string& indent = "") {
      if (n == 0) {
          std::cout << indent << "liftoff\n";
          return;
      }
      std::cout << indent << n << '\n';
      countdown(n - 1, indent + "  ");
  }

  int main() {
      std::cout << factorial(5) << ' ' << factorial(20) << ' ' << gcd(84, 36) << '\n';
      countdown(3);
  }
  ''')),
], [
  Q(('Which parameter lets a function change the caller\'s int?', 'Parameter mana yang membuat fungsi bisa mengubah int milik pemanggil?'),
    [('`int n`', '`int n`'), ('`int& n`', '`int& n`'), ('`const int& n`', '`const int& n`')], 1,
    ('A reference is an alias.', 'Referensi adalah alias.')),
  Q(('Why pass a large vector as `const std::vector<int>&`?', 'Mengapa mengirim vector besar sebagai `const std::vector<int>&`?'),
    [('No copy, and the function cannot change it', 'Tanpa salinan, dan fungsi tidak bisa mengubahnya'), ('It is required', 'Diwajibkan'), ('To change it', 'Untuk mengubahnya')], 0,
    ('By value would copy every element.', 'By value akan menyalin setiap elemen.')),
  Q(('What is function overloading?', 'Apa itu function overloading?'),
    [('Several functions with one name and different parameter types', 'Beberapa fungsi dengan satu nama dan tipe parameter berbeda'), ('Calling a function too often', 'Memanggil fungsi terlalu sering'), ('Recursion', 'Rekursi')], 0,
    ('Chosen at compile time.', 'Dipilih saat kompilasi.')),
  Q(('What does `auto [lo, hi] = min_max(v);` do?', 'Apa yang dilakukan `auto [lo, hi] = min_max(v);`?'),
    [('Unpacks the returned struct into two variables', 'Membongkar struct yang dikembalikan menjadi dua variabel'), ('Creates an array', 'Membuat array'), ('Declares a lambda', 'Mendeklarasikan lambda')], 0,
    ('Structured bindings.', 'Structured binding.')),
])
