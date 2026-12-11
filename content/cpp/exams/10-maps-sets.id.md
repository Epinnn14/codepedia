---
title: Ujian: Map, dictionary, dan set
---

<!-- quiz -->
1. Apa yang dilakukan `++counts[word]` untuk kata baru?
   - [x] Menyisipkannya dengan 0, lalu menaikkan menjadi 1
   - [ ] Gagal
   - [ ] Tidak ada
   > operator[] membuat entri yang belum ada.
2. Container mana yang memberi nilai unik terurut?
   - [x] `std::set`
   - [ ] `std::unordered_set`
   - [ ] `std::vector`
   > unordered_set tidak punya urutan.
3. Bagaimana memeriksa kunci tanpa menyisipkannya?
   - [x] `m.contains(k)` atau `m.find(k) != m.end()`
   - [ ] `m[k]`
   - [ ] Selalu `m.at(k)`
   > at menghentikan program di sini jika kuncinya tidak ada.
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca seluruh teks. Hitung kata tanpa membedakan besar kecil huruf, dengan kata berupa deretan huruf ASCII (selain huruf memisahkan kata). Cetak 3 yang paling sering sebagai `<kata> <jumlah>`, seri diputus menurut abjad. Cetak lebih sedikit jika kata berbeda lebih sedikit.

```cpp starter
#include <algorithm>
#include <cctype>
#include <iostream>
#include <map>
#include <string>
#include <vector>

int main() {
    std::map<std::string, int> counts;
    // tulis kodemu di sini
    std::cout << counts.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <cctype>
#include <iostream>
#include <map>
#include <string>
#include <vector>

int main() {
    std::map<std::string, int> counts;
    std::string word;
    char c;
    while (std::cin.get(c)) {
        auto u = static_cast<unsigned char>(c);
        if (std::isalpha(u)) {
            word += static_cast<char>(std::tolower(u));
        } else if (!word.empty()) {
            ++counts[word];
            word.clear();
        }
    }
    if (!word.empty()) {
        ++counts[word];
    }
    std::vector<std::pair<std::string, int>> top(counts.begin(), counts.end());
    std::ranges::stable_sort(top, [](const auto &a, const auto &b) { return a.second > b.second; });
    for (std::size_t i = 0; i < top.size() && i < 3; ++i) {
        std::cout << top[i].first << ' ' << top[i].second << '\n';
    }
}
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Teori.** `std::cin.get(c)` membaca setiap karakter, termasuk spasi dan tanda baca, sehingga huruf bisa dikumpulkan menjadi kata secara manual. `std::map` menjaga kata tetap menurut abjad; menyalin pasangannya ke vector lalu `stable_sort` berdasarkan jumlah mempertahankan urutan abjad itu di antara yang seri.

**Praktik.** Hitung kata terakhir jika teksnya tidak diakhiri pemisah.
<!-- /task -->

<!-- task -->
## Irisan kelas

Baris pertama mendaftar siswa di kelas A, baris kedua di kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing berisi nama terurut yang dipisah `, `, atau `-` ketika kosong. Pakai `std::set` dan algoritma set.

```cpp starter
#include <algorithm>
#include <iostream>
#include <iterator>
#include <set>
#include <sstream>
#include <string>
#include <vector>

std::set<std::string> read_set() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::set<std::string> s;
    for (std::string w; in >> w;) {
        s.insert(w);
    }
    return s;
}

int main() {
    auto a = read_set();
    auto b = read_set();
    // tulis kodemu di sini
    std::cout << a.size() << ' ' << b.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <iterator>
#include <set>
#include <sstream>
#include <string>
#include <vector>

std::set<std::string> read_set() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::set<std::string> s;
    for (std::string w; in >> w;) {
        s.insert(w);
    }
    return s;
}

void show(const std::string &label, const std::vector<std::string> &names) {
    std::cout << label << ": ";
    if (names.empty()) {
        std::cout << '-';
    }
    for (std::size_t i = 0; i < names.size(); ++i) {
        std::cout << (i ? ", " : "") << names[i];
    }
    std::cout << '\n';
}

int main() {
    auto a = read_set();
    auto b = read_set();
    std::vector<std::string> both, only_a, only_b;
    std::ranges::set_intersection(a, b, std::back_inserter(both));
    std::ranges::set_difference(a, b, std::back_inserter(only_a));
    std::ranges::set_difference(b, a, std::back_inserter(only_b));
    show("both", both);
    show("only A", only_a);
    show("only B", only_b);
}
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Teori.** `std::set` membuang pengulangan dan menjaga nama tetap terurut, persis yang dibutuhkan algoritma set: keduanya menelusuri dua rentang terurut sekali saja. `std::back_inserter` menambahkan setiap hasil ke sebuah vector.

**Praktik.** Satu fungsi bantu `show` memformat ketiga baris, termasuk kasus kosong.
<!-- /task -->
