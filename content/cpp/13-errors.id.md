---
title: Error dan exception
level: intermediate
minutes: 30
summary: Cara kerja exception (throw, try, catch, pembersihan RAII), mengapa sebagian proyek mematikannya, dan alternatif yang dipakai di sini: std::optional, enum error, hasil std::variant, from_chars, dan assert.
---

## Exception di C++ standar

Pada build biasa, fungsi menandakan kegagalan dengan `throw`, dan `catch` terdekat yang cocok di atas call stack menanganinya. Semua yang berada di antaranya dibongkar: objek lokal dihancurkan dan destruktornya berjalan, begitulah RAII menjamin pembersihan. Exception standar diturunkan dari `std::exception` dan membawa pesan di `what()`.

Exception **dimatikan** di halaman ini (seperti di banyak game engine, sistem embedded, dan panduan gaya Google), jadi kode di bawah ini untuk dibaca; ketika pustaka akan melempar exception, program berhenti dengan pesan sebagai gantinya. Contoh yang bisa dijalankan memakai alat bebas exception yang juga dibutuhkan setiap programmer C++.

<!-- diagram: exception-flow -->

```cpp
#include <iostream>
#include <stdexcept>
#include <string>

int parse_age(const std::string &text) {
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
        } catch (const std::out_of_range &e) {
            std::cout << "range: " << e.what() << '\n';
        } catch (const std::exception &e) { // any other standard exception
            std::cout << "error: " << e.what() << '\n';
        }
    }
}
```

## std::optional untuk "mungkin ada nilai"

Ketika kegagalan punya satu makna yang jelas ("tidak ditemukan", "bukan angka"), kembalikan `std::optional<T>`: berisi sebuah `T` atau kosong (`std::nullopt`). `if (auto v = f())` mengujinya, `*v` membacanya, dan `value_or(x)` memberi nilai cadangan. `std::from_chars` mem-parse angka tanpa exception dan melaporkan persis apa yang salah.

```cpp run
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
```
```output
42 -> 42
abc -> not a valid int
12x -> not a valid int
-7 -> -7
99999999999 -> not a valid int
0
```

`99999999999` tidak muat di `int`, jadi `from_chars` melaporkan `std::errc::result_out_of_range` dan fungsinya mengembalikan kosong.

## Enum error dan tipe hasil

Ketika pemanggil perlu tahu **mengapa** sesuatu gagal, kembalikan alasannya juga. Struct `Result` kecil berisi nilai atau enum error bisa dipakai di versi C++ apa pun; `std::variant<T, Error>` menyimpan tepat satu dari alternatifnya. (C++23 menambahkan `std::expected<T, E>` persis untuk ini, tetapi tidak tersedia di sini.) Tandai fungsi seperti itu dengan `[[nodiscard]]` agar mengabaikan hasilnya menjadi warning.

```cpp run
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
```
```output
ordered 3, 2 left
qty 0: quantity must be positive
qty 9: not enough stock
```

`std::get_if<int>(&result)` mengembalikan pointer ke alternatif `int`, atau `nullptr` jika variant-nya berisi error. `switch` atas `enum class` tidak punya `default`, jadi menambah jenis error membuat compiler menunjuk ke `message`.

## assert untuk bug

`assert(kondisi)` dari `<cassert>` menghentikan program ketika kondisi yang seharusnya selalu benar ternyata salah. Pakai untuk kesalahan pemrograman, bukan untuk input yang salah; build rilis dengan `-DNDEBUG` menghapusnya. `static_assert(kondisi, "pesan")` memeriksa saat kompilasi dan tidak memakan biaya saat berjalan.

```cpp run
#include <cassert>
#include <iostream>
#include <vector>

static_assert(sizeof(int) == 4, "this code assumes 32-bit int");

double average(const std::vector<int> &v) {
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
```
```output
7
Assertion failed: !v.empty() && "callers must not pass an empty vector" (/project/main.cpp: average: 8)
```

<!-- quiz -->
1. Apa yang berjalan saat exception membongkar stack?
   - [x] Destruktor objek lokal
   - [ ] Tidak ada
   - [ ] main lagi
   > Begitulah RAII membersihkan.
2. Kapan `std::optional<T>` menjadi tipe kembalian yang baik?
   - [x] Ketika satu-satunya kegagalan adalah "tidak ada nilai"
   - [ ] Ketika kamu butuh alasannya
   - [ ] Tidak pernah
   > Pakai variant atau tipe hasil untuk alasan.
3. Apa yang dilakukan `[[nodiscard]]`?
   - [x] Memperingatkan ketika nilai kembalian diabaikan
   - [ ] Menghapus fungsinya
   - [ ] Melempar exception
   > Cocok untuk fungsi yang mengembalikan error.
4. Siapa yang memeriksa `static_assert`?
   - [x] Compiler
   - [ ] Program yang berjalan
   - [ ] Linker
   > Tanpa biaya saat berjalan.
<!-- /quiz -->
