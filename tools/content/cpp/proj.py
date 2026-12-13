import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('cpp', 'C++', 'cpp',
  [('**`Task`** is a struct with default member values and two const methods, `line()` and `json()`, that show it.',
    '**`Task`** adalah struct dengan nilai member bawaan dan dua method const, `line()` dan `json()`, yang menampilkannya.'),
   ('**`TaskList`** is a class owning a private `std::map<int, Task>`: adding, finding, removing, sorting and counting. It never prints; `add` returns a `std::variant` of the new task or an `Error`.',
    '**`TaskList`** adalah class yang memiliki `std::map<int, Task>` privat: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; `add` mengembalikan `std::variant` berisi tugas baru atau sebuah `Error`.'),
   ('**`run()`** turns one command into a `Result`, which is either the lines to print or an `Error`. It is the only place that knows the command names.',
    '**`run()`** mengubah satu perintah menjadi `Result`, yang berisi baris-baris untuk dicetak atau sebuah `Error`. Hanya di sinilah nama-nama perintah dikenal.'),
   ('**`main()`** reads lines with `std::getline`, splits them with `std::istringstream`, prints each command after `>` and turns an `Error` into an `error:` line.',
    '**`main()`** membaca baris dengan `std::getline`, memecahnya dengan `std::istringstream`, mencetak setiap perintah setelah `>`, dan mengubah `Error` menjadi baris `error:`.')],
  [('`std::cout`, the `//` comment block at the top', '`std::cout`, blok komentar `//` di bagian atas'),
   ('`constexpr std::array` tables `PRIORITIES`, `MARKS` and `HELP`', 'tabel `constexpr std::array` `PRIORITIES`, `MARKS`, dan `HELP`'),
   ('the rounded percentage in `stats()`, `&&` and `\\|\\|` in the find filter', 'persentase yang dibulatkan di `stats()`, `&&` dan `\\|\\|` di filter find'),
   ('`std::format("{:>3} …")`, `starts_with`, `substr`, `std::string_view`', '`std::format("{:>3} …")`, `starts_with`, `substr`, `std::string_view`'),
   ('`std::getline` in `main()`, `std::from_chars` for ids', '`std::getline` di `main()`, `std::from_chars` untuk id'),
   ('the `if` chain in `run()`, ternaries in `line()`', 'rantai `if` di `run()`, ternary di `line()`'),
   ('range-for over words, tags and tasks', 'range-for atas kata, tag, dan tugas'),
   ('free functions `run`, `show`, `lower`, `quote`', 'fungsi bebas `run`, `show`, `lower`, `quote`'),
   ('`std::vector<std::string>` of words, `std::erase_if`', '`std::vector<std::string>` berisi kata, `std::erase_if`'),
   ('`std::map<int, Task>` of tasks and `std::map<std::string, int>` of tag counts', '`std::map<int, Task>` berisi tugas dan `std::map<std::string, int>` berisi hitungan tag'),
   ('the `Task` struct and the `TaskList` class with private members', 'struct `Task` dan class `TaskList` dengan member privat'),
   ('`std::ranges::sort` with a projection, `std::variant` for "task or error"', '`std::ranges::sort` dengan proyeksi, `std::variant` untuk "tugas atau error"'),
   ('`Error` values instead of exceptions, `std::get_if` to check them', 'nilai `Error` alih-alih exception, `std::get_if` untuk memeriksanya'),
   ('standard headers and an anonymous namespace for everything but `main`', 'header standar dan namespace anonim untuk semua kecuali `main`'),
   ('hand-written JSON with escaping in `quote()` and a raw string literal', 'JSON yang ditulis tangan dengan escaping di `quote()` dan literal string mentah'),
   ('lambdas in `std::erase_if`, `count_if` and the sort projection', 'lambda di `std::erase_if`, `count_if`, dan proyeksi pengurutan'),
   ('`sorted()` returns pointers into the map, so tasks are never copied', '`sorted()` mengembalikan pointer ke dalam map, jadi tugas tidak pernah disalin'),
   ('one thread: each command finishes before the next', 'satu thread: setiap perintah selesai sebelum berikutnya'),
   ('`TaskList` never prints, so it is easy to test', '`TaskList` tidak pernah mencetak, sehingga mudah diuji'),
   ('`const` methods, `constexpr` tables, structured bindings, no raw `new`', 'method `const`, tabel `constexpr`, structured binding, tanpa `new` mentah')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. A small struct carries the three results.',
               '`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. Sebuah struct kecil membawa ketiga hasilnya.'),
        code=('''
        #include <algorithm>
        #include <array>
        #include <iostream>
        #include <sstream>
        #include <string>
        #include <string_view>
        #include <vector>

        constexpr std::array<std::string_view, 3> PRIORITIES = {"high", "normal", "low"};

        struct Parsed {
            std::string title;
            std::vector<std::string> tags;
            std::string_view priority = "normal";
        };

        Parsed split_add(const std::string& line) {
            Parsed p;
            std::istringstream words(line);
            for (std::string w; words >> w;) {
                std::string rest = w.substr(1);
                if (w[0] == '#' && !rest.empty()) {
                    p.tags.push_back(rest);
                } else if (w[0] == '!' && std::ranges::find(PRIORITIES, rest) != PRIORITIES.end()) {
                    p.priority = *std::ranges::find(PRIORITIES, rest);
                } else {
                    p.title += (p.title.empty() ? "" : " ") + w;
                }
            }
            return p;
        }

        int main() {
            for (auto line : {"Buy rice #home !high", "Pay 100! bill #"}) {
                auto [title, tags, priority] = split_add(line);
                std::cout << '"' << title << "\\" tags=" << tags.size() << " priority=" << priority << '\\n';
            }
        }
        ''', '''
        #include <algorithm>
        #include <array>
        #include <iostream>
        #include <sstream>
        #include <string>
        #include <string_view>
        #include <vector>

        constexpr std::array<std::string_view, 3> PRIORITAS = {"high", "normal", "low"};

        struct Hasil {
            std::string judul;
            std::vector<std::string> tag;
            std::string_view prioritas = "normal";
        };

        Hasil pisah_add(const std::string& baris) {
            Hasil h;
            std::istringstream kata_kata(baris);
            for (std::string k; kata_kata >> k;) {
                std::string sisa = k.substr(1);
                if (k[0] == '#' && !sisa.empty()) {
                    h.tag.push_back(sisa);
                } else if (k[0] == '!' && std::ranges::find(PRIORITAS, sisa) != PRIORITAS.end()) {
                    h.prioritas = *std::ranges::find(PRIORITAS, sisa);
                } else {
                    h.judul += (h.judul.empty() ? "" : " ") + k;
                }
            }
            return h;
        }

        int main() {
            for (auto baris : {"Beli beras #rumah !high", "Bayar 100! tagihan #"}) {
                auto [judul, tag, prioritas] = pisah_add(baris);
                std::cout << '"' << judul << "\\" tag=" << tag.size() << " prioritas=" << prioritas << '\\n';
            }
        }
        '''),
        after=('The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. Structured bindings unpack the returned struct in one line.',
               'Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Structured binding membongkar struct yang dikembalikan dalam satu baris.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. `std::tuple` compares element by element, so a projection that returns `(done, priority, id)` expresses all three rules in one sort.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `std::tuple` dibandingkan elemen demi elemen, jadi proyeksi yang mengembalikan `(done, priority, id)` mengungkapkan ketiga aturan itu dalam satu pengurutan.'),
        code=('''
        #include <algorithm>
        #include <iostream>
        #include <tuple>
        #include <vector>

        struct T {
            int id;
            bool done;
            int priority; // 0 high, 1 normal, 2 low
        };

        int main() {
            std::vector<T> tasks = {{1, true, 0}, {2, false, 1}, {4, false, 2}, {5, false, 0}};
            std::ranges::sort(tasks, {}, [](const T& t) { return std::tuple(t.done, t.priority, t.id); });
            for (const auto& t : tasks) {
                std::cout << t.id << ' ';
            }
            std::cout << '\\n';
        }
        ''', '''
        #include <algorithm>
        #include <iostream>
        #include <tuple>
        #include <vector>

        struct T {
            int id;
            bool selesai;
            int prioritas; // 0 high, 1 normal, 2 low
        };

        int main() {
            std::vector<T> tugas = {{1, true, 0}, {2, false, 1}, {4, false, 2}, {5, false, 0}};
            std::ranges::sort(tugas, {}, [](const T& t) { return std::tuple(t.selesai, t.prioritas, t.id); });
            for (const auto& t : tugas) {
                std::cout << t.id << ' ';
            }
            std::cout << '\\n';
        }
        '''))],
  [('Add a `rename <id> <new title>` command. Reuse `get`, and decide whether an empty new title should be an `Error`.',
    'Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get`, dan putuskan apakah judul baru yang kosong harus menjadi `Error`.'),
   ('Replace the priority index with an `enum class Priority { High, Normal, Low }` and use it directly in the sort projection (lessons 6 and 11).',
    'Ganti indeks prioritas dengan `enum class Priority { High, Normal, Low }` lalu pakai langsung di proyeksi pengurutan (pelajaran 6 dan 11).'),
   ('Save the tasks to `tasks.json` with nlohmann/json after each change and load them at start; treat a missing file as an empty list (lesson 15).',
    'Simpan tugas ke `tasks.json` dengan nlohmann/json setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).'),
   ('Move `Task` and `TaskList` into `tasks.hpp` and `tasks.cpp`, build with CMake, and write GoogleTest tests for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan `Task` dan `TaskList` ke `tasks.hpp` dan `tasks.cpp`, bangun dengan CMake, lalu tulis tes GoogleTest untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
