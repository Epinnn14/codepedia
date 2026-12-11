---
title: Map, dictionary, dan set
level: intermediate
minutes: 25
summary: std::map dan std::unordered_map, operator[] versus find dan contains, menghitung dan mengelompokkan, menelusuri secara berurutan, std::set dan std::unordered_set, serta kunci buatan sendiri.
---

## map dan unordered_map

`std::map<K, V>` menjaga kuncinya tetap **terurut** (pohon seimbang, pencarian O(log n)); `std::unordered_map<K, V>` adalah **hash table** tanpa urutan dengan pencarian rata-rata O(1). Keduanya menawarkan `m[key]`, `insert`, `erase`, `find`, `contains` (C++20), dan `size`. Hati-hati: `m[key]` **menyisipkan** nilai bawaan ketika kuncinya tidak ada, jadi pakai `contains` atau `find` jika hanya ingin melihat.

<!-- diagram: hash-buckets -->

```cpp run
#include <iostream>
#include <map>
#include <string>
#include <unordered_map>

int main() {
    std::map<std::string, int> stock = {{"rice", 25}, {"salt", 4}};
    stock["coffee"] = 7;
    stock["salt"] -= 1;
    std::cout << std::boolalpha << stock.contains("tea") << ' ' << stock.size() << '\n';
    int tea = stock["tea"]; // inserts tea = 0!
    std::cout << tea << ' ' << stock.size() << '\n';
    if (auto it = stock.find("rice"); it != stock.end()) {
        std::cout << it->first << " has " << it->second << '\n';
    }
    stock.erase("tea");
    for (const auto &[item, qty] : stock) { // sorted by key
        std::cout << item << '=' << qty << ' ';
    }
    std::cout << '\n';

    std::unordered_map<std::string, int> prices = {{"tea", 5000}, {"cake", 18000}};
    std::cout << prices.at("cake") << ' ' << prices.count("milk") << '\n';
}
```
```output
false 3
0 4
rice has 25
coffee=7 rice=25 salt=3 
18000 0
```

`find` mengembalikan iterator ke entrinya (`it->first` adalah kunci, `it->second` nilainya) atau `end()` jika tidak ada. `at` melempar exception (di sini: berhenti) untuk kunci yang tidak ada alih-alih menyisipkan.

## Menghitung dan mengelompokkan

Karena `m[key]` membuat nilai nol (atau kosong) pada pemakaian pertama, menghitung cukup `++counts[word]` dan mengelompokkan cukup `groups[key].push_back(item)`. Untuk menampilkan entri teratas, salin pasangannya ke vector lalu urutkan.

```cpp run
#include <algorithm>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>

int main() {
    std::string text = "the cat and the hat and the bat";
    std::map<std::string, int> counts;
    std::map<char, std::vector<std::string>> by_letter;
    std::istringstream words(text);
    std::string w;
    while (words >> w) {
        ++counts[w];
        by_letter[w[0]].push_back(w);
    }
    for (const auto &[word, n] : counts) {
        std::cout << word << ':' << n << ' ';
    }
    std::cout << '\n';
    for (const auto &[letter, list] : by_letter) {
        std::cout << letter << '=' << list.size() << ' ';
    }
    std::cout << '\n';

    std::vector<std::pair<std::string, int>> top(counts.begin(), counts.end());
    std::ranges::stable_sort(top, [](const auto &a, const auto &b) { return a.second > b.second; });
    std::cout << top[0].first << ' ' << top[1].first << '\n';
}
```
```output
and:2 bat:1 cat:1 hat:1 the:3 
a=2 b=1 c=1 h=1 t=3 
the and
```

`stable_sort` mempertahankan urutan abjad dari map di antara jumlah yang sama, sehingga nilai seri keluar terurut menurut kata.

## Set dan kunci buatan sendiri

`std::set<T>` dan `std::unordered_set<T>` menyimpan nilai unik; `insert` mengembalikan pair yang `.second`-nya `false` jika nilainya sudah ada. `<algorithm>` menyediakan `std::set_intersection`, `std::set_union`, dan `std::set_difference` untuk rentang terurut. Kunci `std::map` butuh `<` (C++20 bisa membuatnya dengan `operator<=>`); kunci `unordered_map` butuh `==` dan fungsi hash.

```cpp run
#include <algorithm>
#include <iostream>
#include <iterator>
#include <map>
#include <set>
#include <string>
#include <vector>

struct Cell {
    int row, col;
    auto operator<=>(const Cell &) const = default; // gives <, ==, …
};

void show(const std::vector<std::string> &v) {
    for (const auto &s : v) {
        std::cout << s << ' ';
    }
    std::cout << "| ";
}

int main() {
    std::set<std::string> morning = {"Ana", "Budi", "Cici"};
    std::set<std::string> evening = {"Cici", "Dedi"};
    std::cout << std::boolalpha << morning.insert("Ana").second << ' ' << morning.contains("Budi")
              << '\n';

    std::vector<std::string> both, all, only_morning;
    std::ranges::set_intersection(morning, evening, std::back_inserter(both));
    std::ranges::set_union(morning, evening, std::back_inserter(all));
    std::ranges::set_difference(morning, evening, std::back_inserter(only_morning));
    show(both);
    show(all);
    show(only_morning);
    std::cout << '\n';

    std::map<Cell, char> board;
    board[{0, 0}] = 'X';
    board[{1, 1}] = 'O';
    std::cout << board[{1, 1}] << ' ' << board.contains({2, 2}) << ' ' << board.size() << '\n';
}
```
```output
false true
Cici | Ana Budi Cici Dedi | Ana Budi | 
O false 2
```

<!-- quiz -->
1. Map mana yang menjaga kuncinya terurut?
   - [x] `std::map`
   - [ ] `std::unordered_map`
   - [ ] Keduanya
   > unordered_map adalah hash table.
2. Apa yang dilakukan `m["x"]` ketika "x" tidak ada?
   - [ ] Mengembalikan error
   - [x] Menyisipkan "x" dengan nilai bawaan
   - [ ] Tidak ada
   > Pakai contains atau find untuk sekadar melihat.
3. Apa yang diberitahukan `set.insert(x).second`?
   - [x] Apakah x baru saja disisipkan
   - [ ] Ukurannya
   - [ ] x itu sendiri
   > false berarti sudah ada.
4. Apa yang dibutuhkan struct agar bisa menjadi kunci `std::map`?
   - [x] Perbandingan `<`, misalnya dari `operator<=>`
   - [ ] Sebuah hash
   - [ ] Tidak ada
   > unordered_map butuh == dan hash sebagai gantinya.
<!-- /quiz -->
