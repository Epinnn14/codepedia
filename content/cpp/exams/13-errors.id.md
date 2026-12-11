---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Apa yang terjadi pada objek lokal ketika exception merambat keluar dari fungsi?
   - [x] Destruktornya berjalan
   - [ ] Mereka bocor
   - [ ] Tidak ada
   > Pembongkaran stack.
2. Tipe kembalian mana yang menyatakan "sebuah nilai atau tidak ada"?
   - [x] `std::optional<T>`
   - [ ] `std::vector<T>`
   - [ ] `void`
   > Pakai value_or untuk nilai cadangan.
3. Apa yang dikembalikan `std::get_if<int>(&v)` ketika variant berisi hal lain?
   - [x] `nullptr`
   - [ ] 0
   - [ ] Menghentikan program
   > std::get justru akan gagal.
<!-- /quiz -->

<!-- task -->
## Validator konfigurasi

Setiap baris berisi `kunci=nilai`. Tulis `std::variant<Entry, ConfigError> parse_line(std::string_view line)` dengan `Entry` menyimpan kunci dan nilai dari 0 sampai 65535, dan `ConfigError` adalah `enum class` berisi `MissingEquals`, `EmptyKey`, dan `BadNumber`, yang dicetak sebagai `missing '='`, `empty key`, dan `bad number`. Buang spasi di sekitar kunci dan nilai. Cetak `<kunci> = <nilai>` atau `line <n>: <error>`.

```cpp starter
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
    // tulis kodemu di sini
    return ConfigError::MissingEquals;
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::cout << parse_line(line).index() << '\n';
    }
}
```

```cpp solution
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
    if (text.empty() || error != std::errc() || end != text.data() + text.size() || value < 0 ||
        value > 65535) {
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
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Teori.** Tanpa exception, `std::variant<Entry, ConfigError>` mengembalikan hasilnya atau alasan kegagalannya, dan pemanggil harus melihat yang mana yang diterimanya. `std::string_view` memangkas dan memotong tanpa menyalin; hanya kunci akhir yang disalin ke `std::string`. `from_chars` menolak apa pun yang bukan angka bersih, dan pemeriksaan rentang menolak 70000 dan -1.

**Praktik.** Simpan pesan di satu fungsi atas `enum class`, sehingga menambah jenis error membuat compiler menunjuk ke sana.
<!-- /task -->

<!-- task -->
## Rantai pembagian aman

Setiap baris berisi angka awal diikuti pembagi (bilangan bulat). Bagi angka awal dengan setiap pembagi secara bergiliran memakai pembagian bilangan bulat. Tulis `std::optional<long> chain(const std::vector<long>& nums)` yang mengembalikan `std::nullopt` jika ada pembagi nol. Cetak hasilnya, `undefined` untuk pembagi nol, atau `invalid` ketika ada kata di baris itu yang bukan angka.

```cpp starter
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

std::optional<long> chain(const std::vector<long> &nums) {
    // tulis kodemu di sini
    return std::nullopt;
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::cout << line << '\n';
    }
}
```

```cpp solution
#include <charconv>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

std::optional<long> chain(const std::vector<long> &nums) {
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
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Teori.** Pembagian dengan nol adalah undefined behaviour, jadi fungsinya memeriksa setiap pembagi sebelum membagi dan melaporkan kegagalan lewat `std::optional`. Mem-parse setiap kata dengan `from_chars` memisahkan "bukan angka" dari "tidak bisa membagi". Pembagian bilangan bulat memotong ke arah nol, jadi -9 / 2 adalah -4.

**Praktik.** `if (auto r = chain(nums))` menguji dan mengikat dalam satu langkah.
<!-- /task -->
