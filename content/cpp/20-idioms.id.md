---
title: Idiom dan gaya
level: advanced
minutes: 25
summary: RAII di mana-mana, const correctness, auto dan range-for, structured binding, algoritma alih-alih loop mentah, enum class, [[nodiscard]], parameter std::string_view dan std::span, serta menghindari new mentah.
---

## C++ modern dalam beberapa aturan

- Biarkan objek mengelola sumber daya (RAII): container, `std::string`, smart pointer, stream file. Tanpa `new`/`delete` mentah.
- Jadikan `const` semua yang tidak berubah, dan kirim input hanya-baca sebagai `const T&`, `std::string_view`, atau `std::span<const T>`.
- Pakai `auto` ketika tipenya jelas atau panjang, range-for dan structured binding untuk loop, dan algoritma ketika ada yang menamai apa yang dilakukan loop itu.
- Utamakan `enum class`, `constexpr`, dan `[[nodiscard]]` agar kesalahan menjadi error kompilasi atau warning.

```cpp run
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <span>
#include <string>
#include <vector>

struct Line {
    std::string item;
    int qty = 1;
    long price = 0;
};

[[nodiscard]] long total(std::span<const Line> lines) {
    return std::accumulate(lines.begin(), lines.end(), 0L,
                           [](long sum, const Line &l) { return sum + l.qty * l.price; });
}

int main() {
    const std::vector<Line> cart = {
        {"tea", 2, 5000}, {"cake", 1, 18000}, {.item = "rice", .price = 12000}};
    std::cout << cart.size() << " lines, total " << total(cart) << '\n';

    const auto most =
        std::ranges::max_element(cart, {}, [](const Line &l) { return l.qty * l.price; });
    std::cout << "biggest line: " << most->item << '\n';

    std::map<std::string, int> stock = {{"rice", 25}, {"salt", 0}};
    for (const auto &[name, qty] : stock) {
        std::cout << name << (qty > 0 ? " in stock" : " sold out") << '\n';
    }
    Line extra[] = {{"water", 4, 3000}};
    std::cout << total(extra) << '\n';
}
```
```output
3 lines, total 40000
biggest line: cake
rice in stock
salt sold out
12000
```

`std::span<const Line>` menerima vector, array, atau sebagiannya tanpa menyalin, seperti `std::string_view` untuk teks. `Line` ketiga memakai designated initializer dan mempertahankan nilai bawaan `qty = 1`. `std::ranges::max_element(cart, {}, proyeksi)` membandingkan berdasarkan kunci yang dihitung; `{}` berarti "pakai perbandingan bawaan".

## Tipe kecil mengalahkan komentar

Tipe yang kuat mengubah komentar menjadi pemeriksaan compiler. `enum class` menggantikan angka ajaib, struct kecil seperti `Rupiah` mencegah uang tercampur dengan jumlah barang, dan konstruktor `explicit` menghentikan konversi yang tidak disengaja.

```cpp run
#include <array>
#include <compare>
#include <format>
#include <iostream>

struct Rupiah {
    long value;
    auto operator<=>(const Rupiah &) const = default;
    Rupiah operator+(Rupiah o) const {
        return {value + o.value};
    }
};

enum class CupSize { Small, Medium, Large };
constexpr std::array<Rupiah, 3> PRICES = {Rupiah{15000}, Rupiah{20000}, Rupiah{26000}};
constexpr std::array<const char *, 3> NAMES = {"small", "medium", "large"};

struct Coffee {
    CupSize size = CupSize::Medium;
    bool extra_shot = false;
    int sugar = 1;
};

[[nodiscard]] Rupiah price(const Coffee &c) {
    Rupiah p = PRICES[static_cast<int>(c.size)];
    return c.extra_shot ? p + Rupiah{6000} : p;
}

int main() {
    const Coffee orders[] = {{}, {.size = CupSize::Large, .extra_shot = true, .sugar = 0}};
    for (const auto &c : orders) {
        std::cout << std::format("{:<6} shot:{} sugar:{} -> {}\n", NAMES[static_cast<int>(c.size)],
                                 c.extra_shot, c.sugar, price(c).value);
    }
    std::cout << std::boolalpha << (price(orders[0]) < price(orders[1])) << '\n';
}
```
```output
medium shot:false sugar:1 -> 20000
large  shot:true sugar:0 -> 32000
true
```

## Gaya

- Format dengan `clang-format` dan periksa dengan `clang-tidy`, yang juga menyarankan pengganti yang modern.
- `snake_case` atau `camelCase` untuk fungsi dan variabel, `PascalCase` untuk tipe; pilih satu dan konsisten. Ikuti panduan yang sudah dipakai proyek (C++ Core Guidelines, Google, LLVM).
- Jaga header tetap kecil, include apa yang kamu pakai, dan jangan pernah `using namespace` di header.
- Kompilasi dengan warning menyala dan perlakukan sebagai error.

<!-- quiz -->
1. Tipe parameter mana yang menerima vector, array, atau sebagiannya tanpa menyalin?
   - [x] `std::span<const T>`
   - [ ] `std::vector<T>`
   - [ ] Hanya `T*`
   > Seperti string_view untuk teks.
2. Apa yang dilakukan `[[nodiscard]]` pada sebuah fungsi?
   - [x] Memperingatkan jika pemanggil mengabaikan hasilnya
   - [ ] Menjadikannya inline
   - [ ] Mencegah penyalinan
   > Berguna untuk hasil dan error.
3. Mengapa menghindari `new` dan `delete` mentah?
   - [x] Smart pointer dan container membebaskan memori secara otomatis dan benar
   - [ ] Keduanya lambat
   - [ ] Keduanya usang
   > RAII mencegah kebocoran dan double free.
4. Apa yang dilakukan `.qty = 2` di `Line{.item = "tea", .qty = 2}`?
   - [x] Mengatur field itu berdasarkan nama; yang lain mempertahankan nilai bawaannya
   - [ ] Membuat map
   - [ ] Tidak ada
   > Designated initializer (C++20).
<!-- /quiz -->
