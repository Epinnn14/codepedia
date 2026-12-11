---
title: Ujian: Idiom dan gaya
---

<!-- quiz -->
1. Tipe parameter mana yang terbaik untuk teks yang hanya dibaca?
   - [x] `std::string_view`
   - [ ] `std::string`
   - [ ] `char*`
   > Tanpa salinan, menerima literal dan string.
2. Apa itu rule of zero?
   - [x] Biarkan member mengelola sumber daya sehingga kamu tidak menulis destruktor atau fungsi salin
   - [ ] Mulai menghitung dari nol
   - [ ] Inisialisasi dengan nol
   > Container dan smart pointer sudah melakukannya dengan benar.
3. Mengapa lebih memilih algoritma seperti `std::ranges::count_if` daripada loop yang ditulis tangan?
   - [x] Ia menamai maksudnya dan menghindari kesalahan indeks
   - [ ] Loop dilarang
   - [ ] Selalu lebih cepat
   > Pembaca melihat apa, bukan bagaimana.
<!-- /quiz -->

<!-- task -->
## Refaktor ke idiom

Starter-nya berjalan tetapi ditulis seperti C (array mentah, loop indeks, penanda ajaib untuk maksimum). Tulis ulang `std::string summary(std::span<const long> nums)` secara idiomatis: algoritma, `std::optional` atau `max_element` alih-alih penanda, dan `std::format`. Fungsi itu mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berupa `-` ketika kosong. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat bersih, lalu cetak ringkasannya.

```cpp starter
#include <cstdlib>
#include <iostream>
#include <span>
#include <string>
#include <vector>

std::string summary(std::span<const long> nums) {
    long sum = 0, max = -999999999;
    int evens = 0;
    for (std::size_t i = 0; i < nums.size(); i++) {
        sum = sum + nums[i];
        if (nums[i] > max)
            max = nums[i];
        if (nums[i] % 2 == 0)
            evens = evens + 1;
    }
    // tulis kodemu di sini
    return "count=" + std::to_string(nums.size()) + " sum=" + std::to_string(sum) +
           " max=" + (nums.size() == 0 ? std::string("-") : std::to_string(max)) +
           " evens=" + std::to_string(evens);
}

int main() {
    std::vector<long> nums;
    std::string line;
    while (std::getline(std::cin, line)) {
        char *end;
        long v = std::strtol(line.c_str(), &end, 10);
        if (end != line.c_str() && *end == '\0')
            nums.push_back(v);
    }
    std::cout << summary(nums) << '\n';
}
```

```cpp solution
#include <algorithm>
#include <charconv>
#include <format>
#include <iostream>
#include <numeric>
#include <optional>
#include <span>
#include <string>
#include <string_view>
#include <vector>

std::optional<long> parse_long(std::string_view text) {
    long value = 0;
    auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
    if (error != std::errc() || end != text.data() + text.size()) {
        return std::nullopt;
    }
    return value;
}

std::string summary(std::span<const long> nums) {
    const long sum = std::accumulate(nums.begin(), nums.end(), 0L);
    const auto evens = std::ranges::count_if(nums, [](long n) { return n % 2 == 0; });
    const auto max = std::ranges::max_element(nums);
    const std::string max_text = max == nums.end() ? "-" : std::to_string(*max);
    return std::format("count={} sum={} max={} evens={}", nums.size(), sum, max_text, evens);
}

int main() {
    std::vector<long> nums;
    for (std::string line; std::getline(std::cin, line);) {
        if (auto v = parse_long(line)) {
            nums.push_back(*v);
        }
    }
    std::cout << summary(nums) << '\n';
}
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Teori.** Penanda `-999999999` di starter rusak untuk input di bawahnya, seperti -2 000 000 000; `std::ranges::max_element` mengembalikan `end()` untuk rentang kosong, jadi tidak butuh angka ajaib. Setiap statistik adalah satu algoritma bernama, `std::span<const long>` menerima vector tanpa menyalin, dan parsing tinggal di `parse_long` kecil yang mengembalikan `std::optional`.

**Praktik.** `-4 % 2` bernilai 0 di C++, jadi bilangan genap negatif ikut terhitung. Pakai `std::int64_t` ketika ukurannya penting.
<!-- /task -->

<!-- task -->
## Pesanan dengan nilai bawaan

Definisikan `struct Order { std::string item = "unknown"; int qty = 1; bool express = false; std::optional<std::string> note; };`. Setiap baris masukan berisi pasangan `kunci=nilai` yang dipisah spasi (`item`, `qty`, `express`, `note`); kunci yang tidak ada mempertahankan nilai bawaan, kunci yang tidak dikenal dan angka yang salah diabaikan. Cetak `<qty>x <item>`, diikuti ` (express)` ketika express bernilai `true`, lalu ` - <note>` ketika ada note.

```cpp starter
#include <charconv>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>

struct Order {
    std::string item = "unknown";
    int qty = 1;
    bool express = false;
    std::optional<std::string> note;
};

int main() {
    for (std::string line; std::getline(std::cin, line);) {
        Order o;
        // tulis kodemu di sini
        std::cout << o.qty << "x " << o.item << '\n';
    }
}
```

```cpp solution
#include <charconv>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>

struct Order {
    std::string item = "unknown";
    int qty = 1;
    bool express = false;
    std::optional<std::string> note;
};

void apply(Order &o, const std::string &key, const std::string &value) {
    if (key == "item") {
        o.item = value;
    } else if (key == "qty") {
        int q = 0;
        auto [end, error] = std::from_chars(value.data(), value.data() + value.size(), q);
        if (error == std::errc() && end == value.data() + value.size()) {
            o.qty = q;
        }
    } else if (key == "express") {
        o.express = value == "true";
    } else if (key == "note") {
        o.note = value;
    }
}

int main() {
    for (std::string line; std::getline(std::cin, line);) {
        Order o;
        std::istringstream pairs(line);
        for (std::string pair; pairs >> pair;) {
            if (auto eq = pair.find('='); eq != std::string::npos) {
                apply(o, pair.substr(0, eq), pair.substr(eq + 1));
            }
        }
        std::cout << o.qty << "x " << o.item << (o.express ? " (express)" : "");
        if (o.note) {
            std::cout << " - " << *o.note;
        }
        std::cout << '\n';
    }
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Teori.** Penginisialisasi member bawaan menaruh nilai awal yang masuk akal di tipe itu sendiri, sehingga `Order o;` selalu lengkap dan parsing hanya menimpa yang disebut barisnya. `std::optional<std::string>` membuat "tanpa catatan" menjadi eksplisit alih-alih membebani string kosong dengan makna. Mendeklarasikan `line` dan `pair` di dalam pernyataan `for` masing-masing menjaga cakupan setiap variabel sekecil mungkin.

**Praktik.** `if` dengan penginisialisasi menjaga `eq` tetap lokal bagi satu pengujian yang memakainya.
<!-- /task -->
