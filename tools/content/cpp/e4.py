import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

exam(L, 'errors', [
  Q(('What happens to local objects when an exception propagates out of a function?', 'Apa yang terjadi pada objek lokal ketika exception merambat keluar dari fungsi?'),
    [('Their destructors run', 'Destruktornya berjalan'), ('They leak', 'Mereka bocor'), ('Nothing', 'Tidak ada')], 0,
    ('Stack unwinding.', 'Pembongkaran stack.')),
  Q(('Which return type says "a value or nothing"?', 'Tipe kembalian mana yang menyatakan "sebuah nilai atau tidak ada"?'),
    [('`std::optional<T>`', '`std::optional<T>`'), ('`std::vector<T>`', '`std::vector<T>`'), ('`void`', '`void`')], 0,
    ('Use value_or for a fallback.', 'Pakai value_or untuk nilai cadangan.')),
  Q(('What does `std::get_if<int>(&v)` return when the variant holds something else?', 'Apa yang dikembalikan `std::get_if<int>(&v)` ketika variant berisi hal lain?'),
    [('`nullptr`', '`nullptr`'), ('0', '0'), ('It stops the program', 'Menghentikan program')], 0,
    ('std::get would fail instead.', 'std::get justru akan gagal.')),
], [
  T(('Config validator', 'Validator konfigurasi'),
    ('''
    Each line is `key=value`. Write `std::variant<Entry, ConfigError> parse_line(std::string_view line)` where `Entry` holds a key and a value from 0 to 65535 and `ConfigError` is an `enum class` with `MissingEquals`, `EmptyKey` and `BadNumber`, printed as `missing '='`, `empty key` and `bad number`. Trim spaces around key and value. Print `<key> = <value>` or `line <n>: <error>`.
    ''', '''
    Setiap baris berisi `kunci=nilai`. Tulis `std::variant<Entry, ConfigError> parse_line(std::string_view line)` dengan `Entry` menyimpan kunci dan nilai dari 0 sampai 65535, dan `ConfigError` adalah `enum class` berisi `MissingEquals`, `EmptyKey`, dan `BadNumber`, yang dicetak sebagai `missing '='`, `empty key`, dan `bad number`. Buang spasi di sekitar kunci dan nilai. Cetak `<kunci> = <nilai>` atau `line <n>: <error>`.
    '''),
    X(r'''
    #include <charconv>
    #include <iostream>
    #include <string>
    #include <string_view>
    #include <variant>

    struct Entry {
        std::string key;
        int value;
    };

    enum class ConfigError { MissingEquals, EmptyKey, BadNumber };

    std::variant<Entry, ConfigError> parse_line(std::string_view line) {
        @TODO@
        return ConfigError::MissingEquals;
    }

    int main() {
        std::string line;
        while (std::getline(std::cin, line)) {
            std::cout << parse_line(line).index() << '\n';
        }
    }
    '''),
    X(r'''
    #include <charconv>
    #include <iostream>
    #include <string>
    #include <string_view>
    #include <variant>

    struct Entry {
        std::string key;
        int value;
    };

    enum class ConfigError { MissingEquals, EmptyKey, BadNumber };

    std::string_view message(ConfigError e) {
        switch (e) {
            case ConfigError::MissingEquals: return "missing '='";
            case ConfigError::EmptyKey: return "empty key";
            case ConfigError::BadNumber: return "bad number";
        }
        return "unknown";
    }

    std::string_view trim(std::string_view s) {
        while (!s.empty() && s.front() == ' ') {
            s.remove_prefix(1);
        }
        while (!s.empty() && s.back() == ' ') {
            s.remove_suffix(1);
        }
        return s;
    }

    std::variant<Entry, ConfigError> parse_line(std::string_view line) {
        auto eq = line.find('=');
        if (eq == std::string_view::npos) {
            return ConfigError::MissingEquals;
        }
        auto key = trim(line.substr(0, eq));
        auto text = trim(line.substr(eq + 1));
        if (key.empty()) {
            return ConfigError::EmptyKey;
        }
        int value = 0;
        auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
        if (text.empty() || error != std::errc() || end != text.data() + text.size() || value < 0 || value > 65535) {
            return ConfigError::BadNumber;
        }
        return Entry{std::string(key), value};
    }

    int main() {
        std::string line;
        int n = 0;
        while (std::getline(std::cin, line)) {
            ++n;
            auto result = parse_line(line);
            if (auto entry = std::get_if<Entry>(&result)) {
                std::cout << entry->key << " = " << entry->value << '\n';
            } else {
                std::cout << "line " << n << ": " << message(std::get<ConfigError>(result)) << '\n';
            }
        }
    }
    '''),
    [('port=8080\nretries = 3\n', 'port = 8080\nretries = 3\n'), ('timeout\n=5\nport=70000\n', "line 1: missing '='\nline 2: empty key\nline 3: bad number\n"), ('a=1\nb=x\nc=-1\n', "a = 1\nline 2: bad number\nline 3: bad number\n")],
    ('''
    **Theory.** Without exceptions, a `std::variant<Entry, ConfigError>` returns either the result or the reason it failed, and the caller must look at which one it got. `std::string_view` trims and slices without copying; only the final key is copied into a `std::string`. `from_chars` rejects anything that is not a clean number, and the range check rejects 70000 and -1.

    **Practice.** Keep messages in one function over the `enum class`, so adding an error kind makes the compiler point there.
    ''', '''
    **Teori.** Tanpa exception, `std::variant<Entry, ConfigError>` mengembalikan hasilnya atau alasan kegagalannya, dan pemanggil harus melihat yang mana yang diterimanya. `std::string_view` memangkas dan memotong tanpa menyalin; hanya kunci akhir yang disalin ke `std::string`. `from_chars` menolak apa pun yang bukan angka bersih, dan pemeriksaan rentang menolak 70000 dan -1.

    **Praktik.** Simpan pesan di satu fungsi atas `enum class`, sehingga menambah jenis error membuat compiler menunjuk ke sana.
    ''')),
  T(('Safe division chain', 'Rantai pembagian aman'),
    ('''
    Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn with integer division. Write `std::optional<long> chain(const std::vector<long>& nums)` returning `std::nullopt` if any divisor is zero. Print the result, `undefined` for a zero divisor, or `invalid` when a word on the line is not a number.
    ''', '''
    Setiap baris berisi angka awal diikuti pembagi (bilangan bulat). Bagi angka awal dengan setiap pembagi secara bergiliran memakai pembagian bilangan bulat. Tulis `std::optional<long> chain(const std::vector<long>& nums)` yang mengembalikan `std::nullopt` jika ada pembagi nol. Cetak hasilnya, `undefined` untuk pembagi nol, atau `invalid` ketika ada kata di baris itu yang bukan angka.
    '''),
    X(r'''
    #include <iostream>
    #include <optional>
    #include <sstream>
    #include <string>
    #include <vector>

    std::optional<long> chain(const std::vector<long>& nums) {
        @TODO@
        return std::nullopt;
    }

    int main() {
        std::string line;
        while (std::getline(std::cin, line)) {
            std::cout << line << '\n';
        }
    }
    '''),
    X(r'''
    #include <charconv>
    #include <iostream>
    #include <optional>
    #include <sstream>
    #include <string>
    #include <vector>

    std::optional<long> chain(const std::vector<long>& nums) {
        if (nums.empty()) {
            return std::nullopt;
        }
        long acc = nums[0];
        for (std::size_t i = 1; i < nums.size(); ++i) {
            if (nums[i] == 0) {
                return std::nullopt;
            }
            acc /= nums[i];
        }
        return acc;
    }

    int main() {
        std::string line;
        while (std::getline(std::cin, line)) {
            std::istringstream words(line);
            std::vector<long> nums;
            bool valid = true;
            for (std::string w; words >> w;) {
                long v = 0;
                auto [end, error] = std::from_chars(w.data(), w.data() + w.size(), v);
                if (error != std::errc() || end != w.data() + w.size()) {
                    valid = false;
                    break;
                }
                nums.push_back(v);
            }
            if (!valid) {
                std::cout << "invalid\n";
            } else if (auto r = chain(nums)) {
                std::cout << *r << '\n';
            } else {
                std::cout << "undefined\n";
            }
        }
    }
    '''),
    [('100 2 5\n', '10\n'), ('7 0 3\n-9 2\n', 'undefined\n-4\n'), ('8 two\n42\n', 'invalid\n42\n')],
    ('''
    **Theory.** Division by zero is undefined behaviour, so the function checks every divisor before dividing and reports failure through `std::optional`. Parsing each word with `from_chars` separates "not a number" from "cannot divide". Integer division truncates toward zero, so -9 / 2 is -4.

    **Practice.** `if (auto r = chain(nums))` tests and binds in one step.
    ''', '''
    **Teori.** Pembagian dengan nol adalah undefined behaviour, jadi fungsinya memeriksa setiap pembagi sebelum membagi dan melaporkan kegagalan lewat `std::optional`. Mem-parse setiap kata dengan `from_chars` memisahkan "bukan angka" dari "tidak bisa membagi". Pembagian bilangan bulat memotong ke arah nol, jadi -9 / 2 adalah -4.

    **Praktik.** `if (auto r = chain(nums))` menguji dan mengikat dalam satu langkah.
    ''')),
])

exam(L, 'modules', [
  Q(('What does `#pragma once` do?', 'Apa yang dilakukan `#pragma once`?'),
    [('Includes the header at most once per file', 'Meng-include header paling banyak sekali per file'), ('Runs code once', 'Menjalankan kode sekali'), ('Makes a singleton', 'Membuat singleton')], 0,
    ('Like an include guard.', 'Seperti include guard.')),
  Q(('How do you call `format` from namespace `report`?', 'Bagaimana memanggil `format` dari namespace `report`?'),
    [('`report::format(...)`', '`report::format(...)`'), ('`report.format(...)`', '`report.format(...)`'), ('`format@report`', '`format@report`')], 0,
    (':: is the scope operator.', ':: adalah operator cakupan.')),
  Q(('What is special about names in an anonymous namespace?', 'Apa yang istimewa dari nama di namespace anonim?'),
    [('They are visible only in that source file', 'Hanya terlihat di file source itu'), ('They are global', 'Bersifat global'), ('They are constants', 'Bersifat konstanta')], 0,
    ('Internal linkage.', 'Internal linkage.')),
], [
  T(('Temperature namespace', 'Namespace suhu'),
    ('''
    Put functions `c_to_f`, `f_to_c` and `c_to_k` (all `double -> double`) in a namespace `temp`, with a helper `round1` in an anonymous namespace used by all three to round to one decimal. Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.
    ''', '''
    Taruh fungsi `c_to_f`, `f_to_c`, dan `c_to_k` (semuanya `double -> double`) di namespace `temp`, dengan fungsi bantu `round1` di namespace anonim yang dipakai ketiganya untuk membulatkan ke satu desimal. Setiap baris masukan berisi angka dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.
    '''),
    X(r'''
    #include <cmath>
    #include <format>
    #include <iostream>
    #include <string>

    @TODO@

    int main() {
        double value;
        std::string conv;
        while (std::cin >> value >> conv) {
            std::cout << value << ' ' << conv << '\n';
        }
    }
    '''),
    X(r'''
    #include <cmath>
    #include <format>
    #include <iostream>
    #include <string>

    namespace {
    double round1(double x) {
        return std::round(x * 10.0) / 10.0;
    }
    } // namespace

    namespace temp {
    double c_to_f(double c) {
        return round1(c * 9.0 / 5.0 + 32.0);
    }
    double f_to_c(double f) {
        return round1((f - 32.0) * 5.0 / 9.0);
    }
    double c_to_k(double c) {
        return round1(c + 273.15);
    }
    } // namespace temp

    int main() {
        double value;
        std::string conv;
        while (std::cin >> value >> conv) {
            if (conv == "C>F") {
                std::cout << std::format("{:.1f}\n", temp::c_to_f(value));
            } else if (conv == "F>C") {
                std::cout << std::format("{:.1f}\n", temp::f_to_c(value));
            } else if (conv == "C>K") {
                std::cout << std::format("{:.1f}\n", temp::c_to_k(value));
            } else {
                std::cout << "unsupported\n";
            }
        }
    }
    '''),
    [('20 C>F\n68 F>C\n', '68.0\n20.0\n'), ('0 C>K\n-40 C>F\n', '273.2\n-40.0\n'), ('100 K>C\n98.6 F>C\n', 'unsupported\n37.0\n')],
    ('''
    **Theory.** In a real project `temp`'s functions would be declared in `temp.hpp` and defined in `temp.cpp`, while `round1` stays in an anonymous namespace inside `temp.cpp`: private to that file and unable to clash with another `round1`. Callers write `temp::c_to_f`, so the namespace documents where the function comes from.

    **Practice.** `std::round` from `<cmath>`, after multiplying by 10, keeps one decimal.
    ''', '''
    **Teori.** Di proyek sungguhan, fungsi-fungsi `temp` akan dideklarasikan di `temp.hpp` dan didefinisikan di `temp.cpp`, sementara `round1` tetap di namespace anonim di dalam `temp.cpp`: privat bagi file itu dan tidak bisa bentrok dengan `round1` lain. Pemanggil menulis `temp::c_to_f`, jadi namespace-nya mendokumentasikan asal fungsi itu.

    **Praktik.** `std::round` dari `<cmath>`, setelah dikalikan 10, mempertahankan satu desimal.
    ''')),
  T(('Inventory class', 'Class inventaris'),
    ('''
    In a namespace `store`, write a class `Inventory` with a private `std::map<std::string, int>` and public methods `add(item, qty)`, `take(item, qty) -> bool` (false and no change if not enough) and `report() const -> std::string` (`item:qty` pairs joined by spaces, sorted, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.
    ''', '''
    Di namespace `store`, tulis class `Inventory` dengan `std::map<std::string, int>` yang privat dan method publik `add(item, qty)`, `take(item, qty) -> bool` (false dan tanpa perubahan jika tidak cukup), serta `report() const -> std::string` (pasangan `item:qty` digabung spasi, terurut, item yang nol dihapus, atau `empty`). Baris masukan berupa `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.
    '''),
    X(r'''
    #include <iostream>
    #include <map>
    #include <string>

    namespace store {
    class Inventory {
    public:
        @TODO@

    private:
        std::map<std::string, int> items_;
    };
    } // namespace store

    int main() {
        std::string cmd, item;
        int qty;
        while (std::cin >> cmd >> item >> qty) {
        }
        std::cout << "empty\n";
    }
    '''),
    X(r'''
    #include <iostream>
    #include <map>
    #include <string>

    namespace store {
    class Inventory {
    public:
        void add(const std::string& item, int qty) {
            items_[item] += qty;
        }

        bool take(const std::string& item, int qty) {
            auto it = items_.find(item);
            if (it == items_.end() || it->second < qty) {
                return false;
            }
            it->second -= qty;
            if (it->second == 0) {
                items_.erase(it);
            }
            return true;
        }

        std::string report() const {
            std::string out;
            for (const auto& [name, qty] : items_) {
                out += (out.empty() ? "" : " ") + name + ":" + std::to_string(qty);
            }
            return out.empty() ? "empty" : out;
        }

    private:
        std::map<std::string, int> items_;
    };
    } // namespace store

    int main() {
        store::Inventory inv;
        std::string cmd, item;
        int qty;
        while (std::cin >> cmd >> item >> qty) {
            if (cmd == "add") {
                inv.add(item, qty);
            } else if (!inv.take(item, qty)) {
                std::cout << "no\n";
            }
        }
        std::cout << inv.report() << '\n';
    }
    '''),
    [('add rice 5\nadd tea 2\ntake rice 3\n', 'rice:2 tea:2\n'), ('add salt 1\ntake salt 2\ntake sugar 1\ntake salt 1\n', 'no\nno\nempty\n'), ('add b 1\nadd a 4\nadd b 2\ntake a 4\n', 'b:3\n')],
    ('''
    **Theory.** The private map can only change through `add` and `take`, so stock can never go negative. `take` uses `find` rather than `[]`, which would insert a missing item by accident. `std::map` keeps items sorted, so the report needs no extra sort; `report` is `const` because it only reads.

    **Practice.** `erase(it)` removes the entry the iterator points to without a second lookup.
    ''', '''
    **Teori.** Map yang privat hanya bisa berubah lewat `add` dan `take`, sehingga stok tidak pernah bisa negatif. `take` memakai `find` alih-alih `[]`, yang akan menyisipkan item yang tidak ada secara tidak sengaja. `std::map` menjaga item tetap terurut, jadi laporannya tidak butuh pengurutan tambahan; `report` bersifat `const` karena hanya membaca.

    **Praktik.** `erase(it)` menghapus entri yang ditunjuk iterator tanpa pencarian kedua.
    ''')),
])

exam(L, 'files', [
  Q(('How do you open a file to add to its end?', 'Bagaimana membuka file untuk menambahkan di akhirnya?'),
    [('`std::ofstream f(name, std::ios::app)`', '`std::ofstream f(name, std::ios::app)`'), ('`std::ofstream f(name)`', '`std::ofstream f(name)`'), ('`std::ifstream f(name)`', '`std::ifstream f(name)`')], 0,
    ('Without app the file is emptied.', 'Tanpa app file-nya dikosongkan.')),
  Q(('How do you make sure data is written before reading it back?', 'Bagaimana memastikan data sudah tertulis sebelum dibaca kembali?'),
    [('Let the ofstream go out of scope (or call close)', 'Biarkan ofstream keluar dari cakupan (atau panggil close)'), ('Wait one second', 'Tunggu satu detik'), ('Nothing is needed', 'Tidak perlu apa-apa')], 0,
    ('The destructor flushes and closes.', 'Destruktor mengirim buffer dan menutup.')),
  Q(('What does `std::getline(in, cell, \',\')` stop at?', 'Di mana `std::getline(in, cell, \',\')` berhenti?'),
    [('The next comma (or end of input)', 'Koma berikutnya (atau akhir input)'), ('The next space', 'Spasi berikutnya'), ('The end of the file only', 'Hanya di akhir file')], 0,
    ('The third argument is the delimiter.', 'Argumen ketiga adalah pemisahnya.')),
], [
  T(('Save and reload notes', 'Simpan dan muat ulang catatan'),
    ('''
    Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` as `<n>. <text>`. Then open the file in append mode and add `(<count> notes)`. Finally read the file back and print it exactly.
    ''', '''
    Tulis setiap baris masukan yang tidak kosong (setelah membuang spasi di kedua ujung) ke `notes.txt` sebagai `<n>. <teks>`. Lalu buka file itu dalam mode append dan tambahkan `(<jumlah> notes)`. Terakhir baca file itu kembali lalu cetak apa adanya.
    '''),
    X(r'''
    #include <fstream>
    #include <iostream>
    #include <string>

    int main() {
        std::ofstream out("notes.txt");
        std::string line;
        while (std::getline(std::cin, line)) {
            @TODO@
        }
    }
    '''),
    X(r'''
    #include <fstream>
    #include <iostream>
    #include <string>

    std::string trim(const std::string& s) {
        auto first = s.find_first_not_of(' ');
        if (first == std::string::npos) {
            return "";
        }
        auto last = s.find_last_not_of(' ');
        return s.substr(first, last - first + 1);
    }

    int main() {
        int count = 0;
        {
            std::ofstream out("notes.txt");
            std::string line;
            while (std::getline(std::cin, line)) {
                if (auto text = trim(line); !text.empty()) {
                    out << ++count << ". " << text << '\n';
                }
            }
        }
        {
            std::ofstream more("notes.txt", std::ios::app);
            more << '(' << count << " notes)\n";
        }
        std::ifstream in("notes.txt");
        std::string line;
        while (std::getline(in, line)) {
            std::cout << line << '\n';
        }
    }
    '''),
    [('buy rice\n\n  call Budi  \n', '1. buy rice\n2. call Budi\n(2 notes)\n'), ('one\n', '1. one\n(1 notes)\n'), ('\n\nx\ny\nz\n', '1. x\n2. y\n3. z\n(3 notes)\n')],
    ('''
    **Theory.** Each stream lives in its own block, so its destructor flushes and closes the file before the next one opens it: RAII instead of explicit `close` calls. The default mode empties the file, `std::ios::app` appends. `find_first_not_of` and `find_last_not_of` locate the text between the spaces.

    **Practice.** An `if` with an initialiser keeps `text` local to the branch that uses it.
    ''', '''
    **Teori.** Setiap stream hidup di bloknya sendiri, sehingga destruktornya mengirim buffer dan menutup file sebelum stream berikutnya membukanya: RAII alih-alih pemanggilan `close` yang eksplisit. Mode bawaan mengosongkan file, `std::ios::app` menambahkan di akhir. `find_first_not_of` dan `find_last_not_of` menemukan teks di antara spasi.

    **Praktik.** `if` dengan penginisialisasi menjaga `text` tetap lokal bagi cabang yang memakainya.
    ''')),
  T(('CSV summary', 'Ringkasan CSV'),
    ('''
    The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back, skipping the header. A line must have exactly two fields: a city and a number; anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.
    ''', '''
    Masukannya adalah teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan angka; selain itu dihitung buruk. Cetak `<kota> avg <a>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.
    '''),
    X(r'''
    #include <fstream>
    #include <iostream>
    #include <map>
    #include <sstream>
    #include <string>

    int main() {
        {
            std::ofstream out("temps.csv");
            out << std::cin.rdbuf(); // copy all input into the file
        }
        @TODO@
    }
    '''),
    X(r'''
    #include <charconv>
    #include <format>
    #include <fstream>
    #include <iostream>
    #include <map>
    #include <sstream>
    #include <string>
    #include <utility>

    int main() {
        {
            std::ofstream out("temps.csv");
            out << std::cin.rdbuf(); // copy all input into the file
        }
        std::ifstream in("temps.csv");
        std::string line;
        std::getline(in, line); // header
        std::map<std::string, std::pair<double, int>> cities;
        int bad = 0;
        while (std::getline(in, line)) {
            std::istringstream fields(line);
            std::string city, temp, extra;
            double t = 0;
            bool ok = std::getline(fields, city, ',') && std::getline(fields, temp, ',') && !std::getline(fields, extra);
            if (ok) {
                auto [end, error] = std::from_chars(temp.data(), temp.data() + temp.size(), t);
                ok = error == std::errc() && end == temp.data() + temp.size();
            }
            if (!ok) {
                ++bad;
                continue;
            }
            auto& [sum, count] = cities[city];
            sum += t;
            ++count;
        }
        for (const auto& [city, data] : cities) {
            std::cout << std::format("{} avg {:.1f}\n", city, data.first / data.second);
        }
        std::cout << "bad lines: " << bad << '\n';
    }
    '''),
    [('city,temp\nJakarta,31\nBandung,24\nJakarta,33.6\n', 'Bandung avg 24.0\nJakarta avg 32.3\nbad lines: 0\n'), ('city,temp\nMedan,x\nSurabaya,32,1\nMedan,30\n', 'Medan avg 30.0\nbad lines: 2\n'), ('city,temp\n', 'bad lines: 0\n')],
    ('''
    **Theory.** `std::getline(fields, cell, ',')` splits a line at commas; a third successful read means an extra field, so the line is bad. `std::from_chars` for `double` parses the temperature strictly. `std::map<city, pair<sum, count>>` collects the averages and keeps cities sorted, and a structured binding with `auto&` updates the pair in place.

    **Practice.** `out << std::cin.rdbuf()` copies the whole input stream into the file in one statement.
    ''', '''
    **Teori.** `std::getline(fields, cell, ',')` memecah baris di koma; pembacaan ketiga yang berhasil berarti ada field tambahan, jadi barisnya buruk. `std::from_chars` untuk `double` mem-parse suhu secara ketat. `std::map<kota, pair<jumlah, banyaknya>>` mengumpulkan rata-rata dan menjaga kota tetap terurut, dan structured binding dengan `auto&` memperbarui pair-nya di tempat.

    **Praktik.** `out << std::cin.rdbuf()` menyalin seluruh stream input ke file dalam satu pernyataan.
    ''')),
])

exam(L, 'functional', [
  Q(('What does `[=]` capture?', 'Apa yang ditangkap `[=]`?'),
    [('Every used outside variable, by copy', 'Setiap variabel luar yang dipakai, dengan salinan'), ('Nothing', 'Tidak ada'), ('Everything by reference', 'Semuanya dengan referensi')], 0,
    ('[&] captures by reference.', '[&] menangkap dengan referensi.')),
  Q(('What can `std::function<int(int)>` hold?', 'Apa yang bisa disimpan `std::function<int(int)>`?'),
    [('Any callable taking an int and returning an int', 'Pemanggil apa pun yang menerima int dan mengembalikan int'), ('Only lambdas', 'Hanya lambda'), ('Only function pointers', 'Hanya pointer fungsi')], 0,
    ('Lambdas, functions and function objects.', 'Lambda, fungsi, dan objek fungsi.')),
  Q(('Do views like `std::views::filter` create a new container?', 'Apakah view seperti `std::views::filter` membuat container baru?'),
    [('No, they compute lazily while you iterate', 'Tidak, ia menghitung secara malas saat kamu menelusuri'), ('Yes, a vector', 'Ya, sebuah vector'), ('Yes, a list', 'Ya, sebuah list')], 0,
    ('Collect into a vector if you need to keep the results.', 'Kumpulkan ke vector jika kamu perlu menyimpan hasilnya.')),
], [
  T(('Order pipeline', 'Pipeline pesanan'),
    ('''
    Each line is `customer amount status`. Using algorithms or ranges (no hand-written index loops over the orders), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.
    ''', '''
    Setiap baris berisi `pelanggan jumlah status`. Dengan algoritma atau ranges (tanpa loop indeks yang ditulis tangan atas pesanan), cetak `paid total <jumlah>`, `cancelled <banyaknya>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama bila seri) atau `largest none`, dan `customers <nama>` berisi pelanggan lunas yang unik, terurut, dan dipisah koma, atau `none`.
    '''),
    X(r'''
    #include <algorithm>
    #include <iostream>
    #include <numeric>
    #include <ranges>
    #include <set>
    #include <string>
    #include <vector>

    struct Order {
        std::string customer;
        long amount;
        std::string status;
    };

    int main() {
        std::vector<Order> orders;
        Order o;
        while (std::cin >> o.customer >> o.amount >> o.status) {
            orders.push_back(o);
        }
        @TODO@
        std::cout << orders.size() << '\n';
    }
    '''),
    X(r'''
    #include <algorithm>
    #include <iostream>
    #include <numeric>
    #include <ranges>
    #include <set>
    #include <string>
    #include <vector>

    struct Order {
        std::string customer;
        long amount;
        std::string status;
    };

    int main() {
        std::vector<Order> orders;
        Order o;
        while (std::cin >> o.customer >> o.amount >> o.status) {
            orders.push_back(o);
        }
        auto is_paid = [](const Order& x) { return x.status == "paid"; };
        std::vector<Order> paid;
        std::ranges::copy_if(orders, std::back_inserter(paid), is_paid);

        long total = std::accumulate(paid.begin(), paid.end(), 0L, [](long s, const Order& x) { return s + x.amount; });
        auto cancelled = std::ranges::count_if(orders, [](const Order& x) { return x.status == "cancelled"; });
        std::cout << "paid total " << total << '\n' << "cancelled " << cancelled << '\n';

        auto best = std::ranges::max_element(paid, [](const Order& a, const Order& b) { return a.amount < b.amount; });
        if (best != paid.end()) {
            std::cout << "largest " << best->customer << ' ' << best->amount << '\n';
        } else {
            std::cout << "largest none\n";
        }

        auto names_view = paid | std::views::transform(&Order::customer);
        std::set<std::string> names(names_view.begin(), names_view.end());
        std::string joined;
        for (const auto& n : names) {
            joined += (joined.empty() ? "" : ",") + n;
        }
        std::cout << "customers " << (joined.empty() ? "none" : joined) << '\n';
    }
    '''),
    [('ana 50000 paid\nbudi 20000 cancelled\nana 75000 paid\ncici 75000 paid\n', 'paid total 200000\ncancelled 1\nlargest ana 75000\ncustomers ana,cici\n'),
     ('dedi 10 pending\n', 'paid total 0\ncancelled 0\nlargest none\ncustomers none\n'),
     ('zed 5 paid\namy 9 paid\namy 1 cancelled\n', 'paid total 14\ncancelled 1\nlargest amy 9\ncustomers amy,zed\n')],
    ('''
    **Theory.** Each answer is one named algorithm: `copy_if` filters, `accumulate` folds, `count_if` counts, `max_element` finds the largest and returns the **first** maximum on ties. `std::views::transform(&Order::customer)` projects each order to its name lazily, and a `std::set` makes the names unique and sorted.

    **Practice.** A member pointer like `&Order::customer` works as a projection in ranges.
    ''', '''
    **Teori.** Setiap jawaban adalah satu algoritma bernama: `copy_if` menyaring, `accumulate` melipat, `count_if` menghitung, `max_element` mencari yang terbesar dan mengembalikan maksimum **pertama** bila seri. `std::views::transform(&Order::customer)` memproyeksikan setiap pesanan ke namanya secara malas, dan `std::set` membuat nama-namanya unik dan terurut.

    **Praktik.** Pointer member seperti `&Order::customer` bisa dipakai sebagai proyeksi di ranges.
    ''')),
  T(('Function composer', 'Penyusun fungsi'),
    ('''
    The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build a `std::vector<std::pair<std::string, std::function<long(long)>>>` from the valid steps (lambdas capturing N), then apply them in order, printing `<step> -> <value>` after each, and finally `result <value>`. Unknown or malformed steps print `skip <step>` and are left out.
    ''', '''
    Baris pertama berisi angka `x`; baris kedua mendaftar langkah yang dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun `std::vector<std::pair<std::string, std::function<long(long)>>>` dari langkah-langkah yang sah (lambda yang menangkap N), lalu terapkan berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`. Langkah yang tidak dikenal atau rusak mencetak `skip <langkah>` dan tidak disertakan.
    '''),
    X(r'''
    #include <functional>
    #include <iostream>
    #include <optional>
    #include <sstream>
    #include <string>
    #include <utility>
    #include <vector>

    int main() {
        long x;
        std::cin >> x >> std::ws;
        std::string line;
        std::getline(std::cin, line);
        std::vector<std::pair<std::string, std::function<long(long)>>> steps;
        @TODO@
        std::cout << "result " << x << '\n';
    }
    '''),
    X(r'''
    #include <charconv>
    #include <functional>
    #include <iostream>
    #include <optional>
    #include <sstream>
    #include <string>
    #include <utility>
    #include <vector>

    std::optional<std::function<long(long)>> make_step(const std::string& word) {
        if (word == "neg") {
            return [](long v) { return -v; };
        }
        if (word == "sq") {
            return [](long v) { return v * v; };
        }
        auto colon = word.find(':');
        if (colon == std::string::npos) {
            return std::nullopt;
        }
        std::string name = word.substr(0, colon), arg = word.substr(colon + 1);
        long n = 0;
        auto [end, error] = std::from_chars(arg.data(), arg.data() + arg.size(), n);
        if (arg.empty() || error != std::errc() || end != arg.data() + arg.size()) {
            return std::nullopt;
        }
        if (name == "add") {
            return [n](long v) { return v + n; };
        }
        if (name == "mul") {
            return [n](long v) { return v * n; };
        }
        return std::nullopt;
    }

    int main() {
        long x;
        std::cin >> x >> std::ws;
        std::string line;
        std::getline(std::cin, line);
        std::vector<std::pair<std::string, std::function<long(long)>>> steps;
        std::istringstream words(line);
        for (std::string w; words >> w;) {
            if (auto f = make_step(w)) {
                steps.emplace_back(w, *f);
            } else {
                std::cout << "skip " << w << '\n';
            }
        }
        for (const auto& [name, f] : steps) {
            x = f(x);
            std::cout << name << " -> " << x << '\n';
        }
        std::cout << "result " << x << '\n';
    }
    '''),
    [('3\nadd:2 mul:4 neg\n', 'add:2 -> 5\nmul:4 -> 20\nneg -> -20\nresult -20\n'), ('5\nsq pow:2 add:x add:-1\n', 'skip pow:2\nskip add:x\nsq -> 25\nadd:-1 -> 24\nresult 24\n'), ('7\n', 'result 7\n')],
    ('''
    **Theory.** Every lambda has its own type, so `std::function<long(long)>` is what lets different lambdas sit in one vector. `[n](long v) { return v + n; }` copies `n` into the lambda, so it stays valid after `make_step` returns. `std::optional` reports malformed steps without exceptions.

    **Practice.** `std::cin >> x >> std::ws` skips the newline so the following `std::getline` reads the step line (or nothing).
    ''', '''
    **Teori.** Setiap lambda punya tipenya sendiri, jadi `std::function<long(long)>`-lah yang membuat lambda yang berbeda bisa berada dalam satu vector. `[n](long v) { return v + n; }` menyalin `n` ke dalam lambda, sehingga tetap sah setelah `make_step` kembali. `std::optional` melaporkan langkah yang rusak tanpa exception.

    **Praktik.** `std::cin >> x >> std::ws` melewati baris baru agar `std::getline` berikutnya membaca baris langkah (atau tidak membaca apa pun).
    ''')),
])
