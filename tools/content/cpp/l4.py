import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('How exceptions work (throw, try, catch, RAII cleanup), why some projects turn them off, and the alternatives used here: std::optional, error enums, std::variant results, from_chars and assert.',
   'Cara kerja exception (throw, try, catch, pembersihan RAII), mengapa sebagian proyek mematikannya, dan alternatif yang dipakai di sini: std::optional, enum error, hasil std::variant, from_chars, dan assert.'),
  30, [
  M('''
  ## Exceptions in standard C++

  In a normal build, a function signals failure with `throw`, and the nearest matching `catch` up the call stack handles it. Everything in between is unwound: local objects are destroyed and their destructors run, which is how RAII guarantees cleanup. Standard exceptions derive from `std::exception` and carry a message in `what()`.

  Exceptions are switched **off** on this page (as in many game engines, embedded systems and Google's style guide), so the code below is for reading; when the library would throw, the program stops with a message instead. The runnable examples use the exception-free tools that every C++ programmer also needs.
  ''', '''
  ## Exception di C++ standar

  Pada build biasa, fungsi menandakan kegagalan dengan `throw`, dan `catch` terdekat yang cocok di atas call stack menanganinya. Semua yang berada di antaranya dibongkar: objek lokal dihancurkan dan destruktornya berjalan, begitulah RAII menjamin pembersihan. Exception standar diturunkan dari `std::exception` dan membawa pesan di `what()`.

  Exception **dimatikan** di halaman ini (seperti di banyak game engine, sistem embedded, dan panduan gaya Google), jadi kode di bawah ini untuk dibaca; ketika pustaka akan melempar exception, program berhenti dengan pesan sebagai gantinya. Contoh yang bisa dijalankan memakai alat bebas exception yang juga dibutuhkan setiap programmer C++.
  '''),
  D('exception-flow'),
  S(X(r'''
  #include <iostream>
  #include <stdexcept>
  #include <string>

  int parse_age(const std::string& text) {
      int n = std::stoi(text); // throws std::invalid_argument for "abc"
      if (n < 0 || n > 150) {
          throw std::out_of_range("age " + std::to_string(n) + " out of range");
      }
      return n;
  }

  int main() {
      for (std::string input : {"42", "abc", "200"}) {
          try {
              std::cout << "ok " << parse_age(input) << '\n';
          } catch (const std::out_of_range& e) {
              std::cout << "range: " << e.what() << '\n';
          } catch (const std::exception& e) { // any other standard exception
              std::cout << "error: " << e.what() << '\n';
          }
      }
  }
  ''')),
  M('''
  ## std::optional for "maybe a value"

  When failure has one obvious meaning ("not found", "not a number"), return `std::optional<T>`: it holds a `T` or nothing (`std::nullopt`). `if (auto v = f())` tests it, `*v` reads it, and `value_or(x)` supplies a fallback. `std::from_chars` parses numbers without exceptions and reports exactly what went wrong.
  ''', '''
  ## std::optional untuk "mungkin ada nilai"

  Ketika kegagalan punya satu makna yang jelas ("tidak ditemukan", "bukan angka"), kembalikan `std::optional<T>`: berisi sebuah `T` atau kosong (`std::nullopt`). `if (auto v = f())` mengujinya, `*v` membacanya, dan `value_or(x)` memberi nilai cadangan. `std::from_chars` mem-parse angka tanpa exception dan melaporkan persis apa yang salah.
  '''),
  R(X(r'''
  #include <charconv>
  #include <iostream>
  #include <optional>
  #include <string_view>

  std::optional<int> parse_int(std::string_view text) {
      int value = 0;
      auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
      if (error != std::errc() || end != text.data() + text.size()) {
          return std::nullopt;
      }
      return value;
  }

  int main() {
      for (std::string_view input : {"42", "abc", "12x", "-7", "99999999999"}) {
          if (auto n = parse_int(input)) {
              std::cout << input << " -> " << *n << '\n';
          } else {
              std::cout << input << " -> not a valid int\n";
          }
      }
      std::cout << parse_int("x").value_or(0) << '\n';
  }
  ''')),
  M('''
  `99999999999` does not fit in an `int`, so `from_chars` reports `std::errc::result_out_of_range` and the function returns nothing.

  ## Error enums and result types

  When the caller needs to know **why** something failed, return the reason too. A small `Result` struct with either a value or an error enum works in any C++ version; `std::variant<T, Error>` holds exactly one of the alternatives. (C++23 adds `std::expected<T, E>` for exactly this, not available here.) Mark such functions `[[nodiscard]]` so that ignoring the result is a warning.
  ''', '''
  `99999999999` tidak muat di `int`, jadi `from_chars` melaporkan `std::errc::result_out_of_range` dan fungsinya mengembalikan kosong.

  ## Enum error dan tipe hasil

  Ketika pemanggil perlu tahu **mengapa** sesuatu gagal, kembalikan alasannya juga. Struct `Result` kecil berisi nilai atau enum error bisa dipakai di versi C++ apa pun; `std::variant<T, Error>` menyimpan tepat satu dari alternatifnya. (C++23 menambahkan `std::expected<T, E>` persis untuk ini, tetapi tidak tersedia di sini.) Tandai fungsi seperti itu dengan `[[nodiscard]]` agar mengabaikan hasilnya menjadi warning.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>
  #include <variant>

  enum class OrderError { BadQuantity, OutOfStock };

  std::string message(OrderError e) {
      switch (e) {
          case OrderError::BadQuantity: return "quantity must be positive";
          case OrderError::OutOfStock: return "not enough stock";
      }
      return "unknown";
  }

  [[nodiscard]] std::variant<int, OrderError> order(int stock, int qty) {
      if (qty <= 0) {
          return OrderError::BadQuantity;
      }
      if (qty > stock) {
          return OrderError::OutOfStock;
      }
      return stock - qty;
  }

  int main() {
      for (int qty : {3, 0, 9}) {
          auto result = order(5, qty);
          if (auto left = std::get_if<int>(&result)) {
              std::cout << "ordered " << qty << ", " << *left << " left\n";
          } else {
              std::cout << "qty " << qty << ": " << message(std::get<OrderError>(result)) << '\n';
          }
      }
  }
  ''')),
  M('''
  `std::get_if<int>(&result)` returns a pointer to the `int` alternative, or `nullptr` if the variant holds an error. The `switch` over the `enum class` has no `default`, so adding an error kind makes the compiler point at `message`.

  ## assert for bugs

  `assert(condition)` from `<cassert>` stops the program when a condition that must always hold is false. Use it for programming mistakes, not for bad input; release builds with `-DNDEBUG` remove it. `static_assert(condition, "message")` checks at compile time and costs nothing at run time.
  ''', '''
  `std::get_if<int>(&result)` mengembalikan pointer ke alternatif `int`, atau `nullptr` jika variant-nya berisi error. `switch` atas `enum class` tidak punya `default`, jadi menambah jenis error membuat compiler menunjuk ke `message`.

  ## assert untuk bug

  `assert(kondisi)` dari `<cassert>` menghentikan program ketika kondisi yang seharusnya selalu benar ternyata salah. Pakai untuk kesalahan pemrograman, bukan untuk input yang salah; build rilis dengan `-DNDEBUG` menghapusnya. `static_assert(kondisi, "pesan")` memeriksa saat kompilasi dan tidak memakan biaya saat berjalan.
  '''),
  R(X(r'''
  #include <cassert>
  #include <iostream>
  #include <vector>

  static_assert(sizeof(int) == 4, "this code assumes 32-bit int");

  double average(const std::vector<int>& v) {
      assert(!v.empty() && "callers must not pass an empty vector");
      long sum = 0;
      for (int x : v) {
          sum += x;
      }
      return static_cast<double>(sum) / v.size();
  }

  int main() {
      std::cout << average({4, 8, 9}) << '\n';
      std::cout << average({}) << '\n';
  }
  ''')),
], [
  Q(('What runs while an exception unwinds the stack?', 'Apa yang berjalan saat exception membongkar stack?'),
    [('Destructors of local objects', 'Destruktor objek lokal'), ('Nothing', 'Tidak ada'), ('main again', 'main lagi')], 0,
    ('That is how RAII cleans up.', 'Begitulah RAII membersihkan.')),
  Q(('When is `std::optional<T>` a good return type?', 'Kapan `std::optional<T>` menjadi tipe kembalian yang baik?'),
    [('When the only failure is "no value"', 'Ketika satu-satunya kegagalan adalah "tidak ada nilai"'), ('When you need the reason', 'Ketika kamu butuh alasannya'), ('Never', 'Tidak pernah')], 0,
    ('Use a variant or result type for reasons.', 'Pakai variant atau tipe hasil untuk alasan.')),
  Q(('What does `[[nodiscard]]` do?', 'Apa yang dilakukan `[[nodiscard]]`?'),
    [('Warns when the return value is ignored', 'Memperingatkan ketika nilai kembalian diabaikan'), ('Deletes the function', 'Menghapus fungsinya'), ('Throws', 'Melempar exception')], 0,
    ('Good for error-returning functions.', 'Cocok untuk fungsi yang mengembalikan error.')),
  Q(('What is `static_assert` checked by?', 'Siapa yang memeriksa `static_assert`?'),
    [('The compiler', 'Compiler'), ('The running program', 'Program yang berjalan'), ('The linker', 'Linker')], 0,
    ('No run-time cost.', 'Tanpa biaya saat berjalan.')),
])

lesson(L, 'modules', ('Modules and packages', 'Modul dan paket'),
  ('Header and source files, declarations and definitions, #pragma once, namespaces, internal linkage with anonymous namespaces, inline variables, C++20 modules, and building with CMake.',
   'File header dan source, deklarasi dan definisi, #pragma once, namespace, internal linkage dengan namespace anonim, variabel inline, modul C++20, dan membangun dengan CMake.'),
  25, [
  M('''
  ## Headers, sources and namespaces

  Like C, a C++ library is usually a header (`money.hpp`) with declarations and a source file (`money.cpp`) with definitions; `#pragma once` stops a header from being included twice. C++ adds **namespaces**, which group names so that two libraries can both have a `format` function: `money::format` and `report::format`. Code in an **anonymous namespace** (or marked `static`) is private to its source file.
  ''', '''
  ## Header, source, dan namespace

  Seperti C, pustaka C++ biasanya berupa header (`money.hpp`) berisi deklarasi dan file source (`money.cpp`) berisi definisi; `#pragma once` mencegah header di-include dua kali. C++ menambahkan **namespace**, yang mengelompokkan nama sehingga dua pustaka bisa sama-sama punya fungsi `format`: `money::format` dan `report::format`. Kode di dalam **namespace anonim** (atau yang ditandai `static`) bersifat privat bagi file source-nya.
  '''),
  S('''
  // money.hpp
  #pragma once
  #include <string>

  namespace money {
  std::string rupiah(long amount);
  inline constexpr long MAX_TRANSFER = 50'000'000; // one definition shared by every file
  }

  // money.cpp
  #include "money.hpp"
  namespace {                    // private to money.cpp
  std::string group(std::string digits) { … }
  }
  std::string money::rupiah(long amount) { … }

  // main.cpp
  #include "money.hpp"
  int main() { std::cout << money::rupiah(1250000); }
  ''', 'cpp'),
  S('''
  # CMakeLists.txt
  cmake_minimum_required(VERSION 3.20)
  project(shop CXX)
  set(CMAKE_CXX_STANDARD 20)
  add_executable(shop main.cpp money.cpp)

  $ cmake -B build && cmake --build build && ./build/shop
  ''', 'text'),
  M('''
  **CMake** is the most common build tool: it lists the source files and settings once and generates build files for any compiler. Package managers such as vcpkg and Conan download libraries. C++20 also introduces **modules** (`export module money;` / `import money;`), which replace headers with compiled interfaces and speed up builds; compiler and tool support is still catching up, so headers remain the norm.

  The runner on this page compiles a single file, so the example keeps the module's parts together but uses a namespace and an anonymous namespace as a real library would.
  ''', '''
  **CMake** adalah alat build yang paling umum: ia mendaftar file source dan pengaturannya sekali lalu membuat file build untuk compiler apa pun. Package manager seperti vcpkg dan Conan mengunduh pustaka. C++20 juga memperkenalkan **modul** (`export module money;` / `import money;`), yang menggantikan header dengan interface terkompilasi dan mempercepat build; dukungan compiler dan perkakasnya masih menyusul, jadi header tetap menjadi kebiasaan.

  Runner di halaman ini mengompilasi satu file, jadi contohnya menyatukan bagian-bagian modul tetapi memakai namespace dan namespace anonim seperti pustaka sungguhan.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  namespace money {
  inline constexpr char SEPARATOR = '.';
  std::string rupiah(long amount); // the public API
  } // namespace money

  namespace { // private helpers
  std::string group(const std::string& digits) {
      std::string out;
      for (std::size_t i = 0; i < digits.size(); ++i) {
          if (i > 0 && (digits.size() - i) % 3 == 0) {
              out += money::SEPARATOR;
          }
          out += digits[i];
      }
      return out;
  }
  } // namespace

  std::string money::rupiah(long amount) {
      std::string sign = amount < 0 ? "-" : "";
      return sign + "Rp" + group(std::to_string(amount < 0 ? -amount : amount));
  }

  namespace report {
  std::string rupiah(long amount) { // same name, different namespace
      return "IDR " + std::to_string(amount);
  }
  } // namespace report

  int main() {
      for (long a : {0L, 999L, 1250000L, -38500L}) {
          std::cout << money::rupiah(a) << " | " << report::rupiah(a) << '\n';
      }
      using money::rupiah; // bring one name into scope
      std::cout << rupiah(1000) << '\n';
  }
  ''')),
  M('''
  `using money::rupiah;` imports a single name. Avoid `using namespace std;` in headers: it pours every standard name into every file that includes it, which invites clashes.
  ''', '''
  `using money::rupiah;` mengimpor satu nama. Hindari `using namespace std;` di header: ia menuangkan setiap nama standar ke setiap file yang meng-include-nya, yang mengundang bentrokan nama.
  '''),
], [
  Q(('What problem do namespaces solve?', 'Masalah apa yang diselesaikan namespace?'),
    [('Two libraries using the same name', 'Dua pustaka memakai nama yang sama'), ('Slow builds', 'Build yang lambat'), ('Memory leaks', 'Kebocoran memori')], 0,
    ('money::rupiah and report::rupiah can coexist.', 'money::rupiah dan report::rupiah bisa berdampingan.')),
  Q(('What does an anonymous namespace do?', 'Apa yang dilakukan namespace anonim?'),
    [('Makes its contents private to the source file', 'Membuat isinya privat bagi file source'), ('Makes them global', 'Menjadikannya global'), ('Nothing', 'Tidak ada')], 0,
    ('Same effect as static for functions.', 'Efeknya sama dengan static untuk fungsi.')),
  Q(('Why avoid `using namespace std;` in a header?', 'Mengapa menghindari `using namespace std;` di header?'),
    [('It leaks every std name into all files that include it', 'Ia membocorkan setiap nama std ke semua file yang meng-include-nya'), ('It is slower', 'Lebih lambat'), ('It is invalid', 'Tidak sah')], 0,
    ('Name clashes become likely.', 'Bentrokan nama menjadi mungkin.')),
  Q(('What does CMake do?', 'Apa yang dilakukan CMake?'),
    [('Describes the build once and generates build files for many compilers', 'Mendeskripsikan build sekali dan membuat file build untuk banyak compiler'), ('It is a compiler', 'Ia sebuah compiler'), ('It formats code', 'Ia memformat kode')], 0,
    ('add_executable lists the sources.', 'add_executable mendaftar source-nya.')),
])

lesson(L, 'files', ('Files and data formats', 'File dan format data'),
  ('Writing with std::ofstream, reading lines with std::ifstream and std::getline, append mode, checking whether a file opened, parsing CSV with std::istringstream, and binary files.',
   'Menulis dengan std::ofstream, membaca baris dengan std::ifstream dan std::getline, mode append, memeriksa apakah file terbuka, mem-parse CSV dengan std::istringstream, dan file biner.'),
  25, [
  M('''
  ## File streams

  `std::ofstream out("notes.txt")` opens a file for writing (creating or emptying it) and `std::ifstream in("notes.txt")` opens one for reading; both come from `<fstream>` and use the same `<<`, `>>` and `std::getline` as the console. Pass `std::ios::app` to append. A stream converts to `false` when the file could not be opened. Thanks to RAII the file closes itself when the stream goes out of scope, so a pair of braces is enough to make sure data is written before you read it back.
  ''', '''
  ## Stream file

  `std::ofstream out("notes.txt")` membuka file untuk ditulis (membuat atau mengosongkannya) dan `std::ifstream in("notes.txt")` membuka file untuk dibaca; keduanya berasal dari `<fstream>` dan memakai `<<`, `>>`, serta `std::getline` yang sama seperti konsol. Berikan `std::ios::app` untuk menambahkan di akhir. Stream berubah menjadi `false` ketika file tidak bisa dibuka. Berkat RAII, file menutup dirinya ketika stream keluar dari cakupan, jadi sepasang kurung kurawal sudah cukup untuk memastikan data tertulis sebelum kamu membacanya kembali.
  '''),
  R(X(r'''
  #include <cstdio>
  #include <fstream>
  #include <iostream>
  #include <string>

  int main() {
      {
          std::ofstream out("notes.txt");
          out << "buy rice\n" << "call Budi\n";
      } // closed and flushed here
      {
          std::ofstream more("notes.txt", std::ios::app);
          more << "pay electricity bill\n";
      }
      std::ifstream in("notes.txt");
      std::string line;
      int n = 0;
      while (std::getline(in, line)) {
          std::cout << ++n << ": " << line << '\n';
      }

      std::ifstream missing("missing.txt");
      if (!missing) {
          std::cout << "missing.txt could not be opened\n";
      }
      std::remove("notes.txt");
  }
  ''')),
  M('''
  `std::remove` from `<cstdio>` deletes the file. For files and directories on a desktop, `<filesystem>` adds `std::filesystem::exists`, `file_size`, `create_directories` and directory iteration.

  ## Parsing CSV

  Read each line with `std::getline`, then split it: `std::getline(fields, cell, ',')` reads up to the next comma from a `std::istringstream`. Convert numbers with `std::from_chars` (or `std::stoi` where exceptions are enabled) and count lines that do not fit. Real CSV with quoted fields needs a library.
  ''', '''
  `std::remove` dari `<cstdio>` menghapus file. Untuk file dan direktori di desktop, `<filesystem>` menambahkan `std::filesystem::exists`, `file_size`, `create_directories`, dan penelusuran direktori.

  ## Mem-parse CSV

  Baca setiap baris dengan `std::getline`, lalu pecah: `std::getline(fields, cell, ',')` membaca sampai koma berikutnya dari sebuah `std::istringstream`. Ubah angka dengan `std::from_chars` (atau `std::stoi` jika exception menyala) dan hitung baris yang tidak cocok. CSV sungguhan dengan field bertanda kutip butuh pustaka.
  '''),
  R(X(r'''
  #include <charconv>
  #include <cstdio>
  #include <format>
  #include <fstream>
  #include <iostream>
  #include <sstream>
  #include <string>
  #include <vector>

  struct Sale {
      std::string item;
      int qty;
      long price;
  };

  bool to_number(const std::string& text, long& out) {
      auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), out);
      return error == std::errc() && end == text.data() + text.size();
  }

  int main() {
      std::ofstream("sales.csv") << "item,qty,price\ntea,2,5000\ncake,1,18000\nbroken line\nrice,3,12000\n";

      std::ifstream in("sales.csv");
      std::string line;
      std::getline(in, line); // header
      std::vector<Sale> sales;
      int line_no = 1;
      while (std::getline(in, line)) {
          ++line_no;
          std::istringstream fields(line);
          std::string item, qty_text, price_text;
          long qty, price;
          if (std::getline(fields, item, ',') && std::getline(fields, qty_text, ',') && std::getline(fields, price_text) &&
              to_number(qty_text, qty) && to_number(price_text, price)) {
              sales.push_back({item, static_cast<int>(qty), price});
          } else {
              std::cout << "line " << line_no << " skipped\n";
          }
      }
      long total = 0;
      for (const auto& s : sales) {
          std::cout << std::format("{:<5}{:>3} x {:>6}\n", s.item, s.qty, s.price);
          total += s.qty * s.price;
      }
      std::cout << "total " << total << '\n';
      std::remove("sales.csv");
  }
  ''')),
  M('''
  `std::ofstream("sales.csv") << …` writes through a temporary stream that closes at the end of the statement. Parsing into a struct first and printing afterwards keeps the two concerns apart.

  ## Binary files

  Open with `std::ios::binary` and use `write` and `read` with a byte count to store raw values. As in C, the bytes depend on the machine (type sizes, byte order), so binary files suit caches; for exchanging data, prefer text formats such as CSV or JSON (with a library such as nlohmann/json).
  ''', '''
  `std::ofstream("sales.csv") << …` menulis lewat stream sementara yang tertutup di akhir pernyataan. Mem-parse ke struct lebih dulu lalu mencetak sesudahnya memisahkan kedua urusan itu.

  ## File biner

  Buka dengan `std::ios::binary` lalu pakai `write` dan `read` dengan jumlah byte untuk menyimpan nilai mentah. Seperti di C, byte-nya bergantung pada mesin (ukuran tipe, urutan byte), jadi file biner cocok untuk cache; untuk bertukar data, utamakan format teks seperti CSV atau JSON (dengan pustaka seperti nlohmann/json).
  '''),
  R(X(r'''
  #include <cstdio>
  #include <fstream>
  #include <iostream>
  #include <vector>

  struct Item {
      int id;
      double price;
  };

  int main() {
      std::vector<Item> items = {{1, 5000}, {2, 18000.5}, {3, 12500}};
      {
          std::ofstream out("items.bin", std::ios::binary);
          out.write(reinterpret_cast<const char*>(items.data()), items.size() * sizeof(Item));
      }
      std::ifstream in("items.bin", std::ios::binary | std::ios::ate); // open at the end
      auto bytes = static_cast<std::size_t>(in.tellg());
      in.seekg(0);
      std::vector<Item> loaded(bytes / sizeof(Item));
      in.read(reinterpret_cast<char*>(loaded.data()), bytes);
      std::cout << bytes << " bytes, " << loaded.size() << " items\n";
      for (const auto& it : loaded) {
          std::cout << '#' << it.id << ' ' << it.price << '\n';
      }
      std::remove("items.bin");
  }
  ''')),
], [
  Q(('What does `std::ofstream out("a.txt");` do to an existing a.txt?', 'Apa yang dilakukan `std::ofstream out("a.txt");` pada a.txt yang sudah ada?'),
    [('Empties it', 'Mengosongkannya'), ('Appends', 'Menambahkan di akhir'), ('Fails', 'Gagal')], 0,
    ('Pass std::ios::app to append.', 'Berikan std::ios::app untuk menambahkan.')),
  Q(('How do you know a file stream failed to open?', 'Bagaimana kamu tahu stream file gagal dibuka?'),
    [('The stream converts to false', 'Stream-nya berubah menjadi false'), ('It throws always', 'Selalu melempar exception'), ('It prints an error', 'Ia mencetak error')], 0,
    ('if (!in) { … }', 'if (!in) { … }')),
  Q(('When is a file stream closed?', 'Kapan stream file ditutup?'),
    [('When the stream object is destroyed (RAII)', 'Ketika objek stream dihancurkan (RAII)'), ('Never automatically', 'Tidak pernah otomatis'), ('At program start', 'Saat program mulai')], 0,
    ('You can also call close() explicitly.', 'Kamu juga bisa memanggil close() secara eksplisit.')),
  Q(('What does `std::getline(fields, cell, \',\')` read?', 'Apa yang dibaca `std::getline(fields, cell, \',\')`?'),
    [('Up to the next comma', 'Sampai koma berikutnya'), ('A whole line', 'Satu baris penuh'), ('One character', 'Satu karakter')], 0,
    ('The third argument is the delimiter.', 'Argumen ketiga adalah pemisahnya.')),
])

lesson(L, 'functional', ('Functional programming', 'Pemrograman fungsional'),
  ('Lambdas and their captures, std::function, algorithms such as transform, copy_if and accumulate, C++20 ranges and views, lazy pipelines, and returning functions.',
   'Lambda dan tangkapannya, std::function, algoritma seperti transform, copy_if, dan accumulate, ranges dan view C++20, pipeline yang malas, dan mengembalikan fungsi.'),
  30, [
  M('''
  ## Lambdas

  A lambda `[capture](params) { body }` is an unnamed function object. The **capture list** says which outside variables it may use: `[x]` copies `x`, `[&x]` refers to it, `[=]` and `[&]` capture everything used by copy or by reference. A lambda that changes its own copies needs `mutable`. Be careful with `[&]` when the lambda outlives the variables it refers to. `std::function<R(Args…)>` can store any callable with that signature, at a small run-time cost.
  ''', '''
  ## Lambda

  Lambda `[tangkapan](param) { badan }` adalah objek fungsi tanpa nama. **Daftar tangkapan** menyatakan variabel luar mana yang boleh dipakainya: `[x]` menyalin `x`, `[&x]` merujuk ke sana, `[=]` dan `[&]` menangkap semua yang dipakai, dengan salinan atau dengan referensi. Lambda yang mengubah salinannya sendiri butuh `mutable`. Hati-hati dengan `[&]` ketika lambda hidup lebih lama dari variabel yang dirujuknya. `std::function<R(Args…)>` bisa menyimpan pemanggil apa pun dengan signature itu, dengan biaya kecil saat berjalan.
  '''),
  R(X(r'''
  #include <functional>
  #include <iostream>
  #include <string>
  #include <vector>

  std::function<int(int)> make_adder(int n) {
      return [n](int x) { return x + n; }; // n is copied into the lambda
  }

  int apply_twice(const std::function<int(int)>& f, int x) {
      return f(f(x));
  }

  int main() {
      int tax = 11;
      auto with_tax = [tax](int price) { return price + price * tax / 100; };
      std::cout << with_tax(10000) << ' ' << apply_twice([](int x) { return x * 3; }, 2) << '\n';

      auto add5 = make_adder(5);
      std::cout << apply_twice(add5, 1) << '\n';

      int calls = 0;
      auto counted = [&calls](int x) { ++calls; return x * x; }; // refers to calls
      counted(3);
      counted(4);
      std::cout << "calls " << calls << '\n';

      auto next_id = [id = 0]() mutable { return ++id; }; // its own counter
      std::cout << next_id() << next_id() << next_id() << '\n';

      std::vector<std::function<std::string(const std::string&)>> steps = {
          [](const std::string& s) { return s + "!"; },
          [](const std::string& s) { return "<" + s + ">"; },
      };
      std::string text = "hi";
      for (const auto& step : steps) {
          text = step(text);
      }
      std::cout << text << '\n';
  }
  ''')),
  M('''
  `[id = 0]` is an **init capture**: it creates a new variable owned by the lambda, and `mutable` lets the lambda change it between calls.

  ## Algorithms

  `<algorithm>` and `<numeric>` replace many hand-written loops: `std::transform` maps, `std::copy_if` filters, `std::accumulate` folds, `std::count_if`, `std::any_of` and `std::all_of` test. Each one names its intent, so the reader does not have to decode a loop.
  ''', '''
  `[id = 0]` adalah **init capture**: ia membuat variabel baru yang dimiliki lambda, dan `mutable` membuat lambda bisa mengubahnya di antara pemanggilan.

  ## Algoritma

  `<algorithm>` dan `<numeric>` menggantikan banyak loop yang ditulis tangan: `std::transform` memetakan, `std::copy_if` menyaring, `std::accumulate` melipat, `std::count_if`, `std::any_of`, dan `std::all_of` menguji. Masing-masing menamai maksudnya, sehingga pembaca tidak perlu menguraikan sebuah loop.
  '''),
  R(X(r'''
  #include <algorithm>
  #include <iostream>
  #include <iterator>
  #include <numeric>
  #include <vector>

  int main() {
      std::vector<int> prices = {12000, 5000, 18000, 7500, 30000};
      std::vector<int> cheap;
      std::copy_if(prices.begin(), prices.end(), std::back_inserter(cheap), [](int p) { return p < 15000; });
      std::vector<int> doubled(prices.size());
      std::transform(prices.begin(), prices.end(), doubled.begin(), [](int p) { return p * 2; });
      long total = std::accumulate(prices.begin(), prices.end(), 0L);
      long product = std::accumulate(prices.begin(), prices.begin() + 2, 1L, [](long acc, int p) { return acc * p; });

      for (int p : cheap) {
          std::cout << p << ' ';
      }
      std::cout << "| " << doubled[0] << " | " << total << " | " << product << '\n';
      std::cout << std::boolalpha << std::any_of(prices.begin(), prices.end(), [](int p) { return p > 25000; }) << ' '
                << std::all_of(prices.begin(), prices.end(), [](int p) { return p > 0; }) << '\n';
  }
  ''')),
  M('''
  ## Ranges and views

  C++20 **ranges** let algorithms take a whole container (`std::ranges::sort(v)`), and **views** build lazy pipelines with `|`: `v | std::views::filter(pred) | std::views::transform(f) | std::views::take(3)`. Nothing is computed until you loop over the result, and no intermediate vectors are created. `std::views::iota(1)` is an endless sequence 1, 2, 3, …, safe to use as long as something like `take` limits it.
  ''', '''
  ## Ranges dan view

  **Ranges** C++20 membuat algoritma bisa menerima seluruh container (`std::ranges::sort(v)`), dan **view** membangun pipeline yang malas dengan `|`: `v | std::views::filter(pred) | std::views::transform(f) | std::views::take(3)`. Tidak ada yang dihitung sampai kamu menelusuri hasilnya, dan tidak ada vector perantara yang dibuat. `std::views::iota(1)` adalah deret tanpa akhir 1, 2, 3, …, aman dipakai selama ada sesuatu seperti `take` yang membatasinya.
  '''),
  D('pipeline'),
  R(X(r'''
  #include <iostream>
  #include <map>
  #include <ranges>
  #include <string>
  #include <vector>

  int main() {
      std::vector<int> nums = {1, 2, 3, 4, 5, 6, 7, 8};
      auto even_squares = nums | std::views::filter([](int n) { return n % 2 == 0; }) |
                          std::views::transform([](int n) { return n * n; });
      for (int x : even_squares) {
          std::cout << x << ' ';
      }
      std::cout << '\n';

      for (int x : std::views::iota(1) | std::views::filter([](int n) { return n % 7 == 0; }) | std::views::take(3)) {
          std::cout << x << ' ';
      }
      for (int x : nums | std::views::reverse | std::views::take(2)) {
          std::cout << x << ' ';
      }
      std::cout << '\n';

      std::map<std::string, int> stock = {{"rice", 25}, {"salt", 0}, {"tea", 4}};
      for (const auto& name : stock | std::views::filter([](const auto& kv) { return kv.second > 0; }) | std::views::keys) {
          std::cout << name << ' ';
      }
      std::cout << '\n';
  }
  ''')),
  M('''
  `std::views::keys` picks the first element of each pair, so the last pipeline lists the items that are in stock without building any new container.
  ''', '''
  `std::views::keys` memilih elemen pertama dari setiap pasangan, jadi pipeline terakhir mendaftar barang yang masih ada stoknya tanpa membangun container baru.
  '''),
], [
  Q(('What does `[&calls]` in a lambda mean?', 'Apa arti `[&calls]` di sebuah lambda?'),
    [('The lambda refers to the outside variable calls', 'Lambda merujuk ke variabel luar calls'), ('It copies calls', 'Ia menyalin calls'), ('calls is a parameter', 'calls adalah parameter')], 0,
    ('[calls] would copy it.', '[calls] akan menyalinnya.')),
  Q(('Why does `[id = 0]() mutable { return ++id; }` need mutable?', 'Mengapa `[id = 0]() mutable { return ++id; }` butuh mutable?'),
    [('Captured copies are const unless the lambda is mutable', 'Salinan yang ditangkap bersifat const kecuali lambda-nya mutable'), ('id is global', 'id global'), ('It does not', 'Tidak butuh')], 0,
    ('mutable allows changing its own copies.', 'mutable mengizinkan mengubah salinannya sendiri.')),
  Q(('When is `nums | std::views::filter(f)` evaluated?', 'Kapan `nums | std::views::filter(f)` dievaluasi?'),
    [('Immediately into a new vector', 'Langsung menjadi vector baru'), ('Lazily, when you iterate over it', 'Secara malas, ketika kamu menelusurinya'), ('Never', 'Tidak pernah')], 1,
    ('Views compute on demand.', 'View menghitung sesuai permintaan.')),
  Q(('Which algorithm folds a range into one value?', 'Algoritma mana yang melipat rentang menjadi satu nilai?'),
    [('`std::accumulate`', '`std::accumulate`'), ('`std::copy_if`', '`std::copy_if`'), ('`std::sort`', '`std::sort`')], 0,
    ('From <numeric>.', 'Dari <numeric>.')),
])
