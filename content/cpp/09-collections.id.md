---
title: List, array, dan tuple
level: intermediate
minutes: 30
summary: std::vector dan std::array, menambah dan menghapus, at versus [], mengurutkan dengan std::sort dan lambda, algoritma umum, vector 2D, serta std::pair, std::tuple, dan structured binding.
---

## std::vector

`std::vector<T>` adalah container bawaan: array yang bisa bertambah dan mengelola memorinya sendiri. `push_back` (atau `emplace_back`) menambahkan di akhir, `pop_back` menghapus elemen terakhir, `insert` dan `erase` bekerja di posisi mana pun (menggeser elemen setelahnya), `size()` menghitung, dan `front()`/`back()` membaca kedua ujungnya. `std::array<T, N>` adalah versi berukuran tetap tanpa alokasi heap.

<!-- diagram: list-index -->

```cpp run
#include <array>
#include <iostream>
#include <string>
#include <vector>

void print(const std::vector<std::string> &v) {
    for (const auto &s : v) {
        std::cout << s << ' ';
    }
    std::cout << "(" << v.size() << ")\n";
}

int main() {
    std::vector<std::string> queue = {"Ana", "Budi", "Cici"};
    queue.push_back("Dedi");
    queue.insert(queue.begin(), "Eka");
    queue.erase(queue.begin() + 2); // removes "Budi"
    print(queue);
    queue.pop_back();
    std::cout << queue.front() << ' ' << queue.back() << ' ' << queue[1] << '\n';

    std::array<int, 7> week{}; // seven zeros
    week[2] = 5;
    std::cout << week.size() << ' ' << week[2] << '\n';

    std::vector<std::vector<int>> grid(3, std::vector<int>(4, 0));
    grid[1][2] = 7;
    for (const auto &row : grid) {
        for (int x : row) {
            std::cout << x;
        }
        std::cout << '\n';
    }
}
```
```output
Eka Ana Cici Dedi (4)
Eka Cici Ana
7 5
0000
0070
0000
```

`queue.begin() + 2` adalah **iterator** yang menunjuk ke indeks 2; container dan algoritma bertemu lewat iterator. `std::vector<int>(4, 0)` membuat empat nol, dan konstruktor luar menyalin baris itu tiga kali.

## Algoritma dan lambda

`<algorithm>` berisi loop siap pakai: `std::sort`, `std::find`, `std::count_if`, `std::max_element`, `std::reverse`, `std::unique`. C++20 menambahkan versi **ranges** yang menerima seluruh container: `std::ranges::sort(v)`. Pembanding atau pengujian dikirim sebagai **lambda**, fungsi kecil sebaris seperti `[](int a, int b) { return a > b; }`. `std::stable_sort` mempertahankan urutan elemen yang sama.

```cpp run
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Product {
    std::string name;
    int price;
};

int main() {
    std::vector<int> nums = {10, 9, 1, 25, 9};
    std::ranges::sort(nums);
    auto last = std::unique(nums.begin(), nums.end()); // moves duplicates to the end
    nums.erase(last, nums.end());
    for (int n : nums) {
        std::cout << n << ' ';
    }
    std::cout << '\n';
    auto it = std::ranges::find(nums, 25);
    std::cout << "25 at index " << (it - nums.begin()) << ", max "
              << *std::ranges::max_element(nums) << ", evens "
              << std::ranges::count_if(nums, [](int n) { return n % 2 == 0; }) << '\n';

    std::vector<Product> products = {
        {"tea", 5000}, {"cake", 18000}, {"rice", 12000}, {"milk", 12000}};
    std::ranges::sort(products, [](const Product &a, const Product &b) {
        return a.price != b.price ? a.price > b.price : a.name < b.name;
    });
    for (const auto &p : products) {
        std::cout << p.name << ':' << p.price << ' ';
    }
    std::cout << '\n';
}
```
```output
1 9 10 25 
25 at index 3, max 25, evens 1
cake:18000 milk:12000 rice:12000 tea:5000 
```

`std::unique` hanya memindahkan duplikat yang berurutan ke akhir dan mengembalikan tempat mereka dimulai; `erase` lalu menghapusnya (idiom "erase-unique"). Lambda pembanding mengurutkan berdasarkan harga menurun dan memutus seri dengan nama.

## Pair, tuple, dan structured binding

`std::pair<A, B>` menyimpan dua nilai (`.first`, `.second`) dan `std::tuple` menyimpan berapa pun. **Structured binding** `auto [name, age] = person;` membongkarnya, dan juga membongkar field struct serta entri map. Untuk data yang punya makna, `struct` kecil dengan field bernama lebih mudah dibaca daripada `.first` dan `std::get<2>`.

```cpp run
#include <iostream>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

std::pair<int, int> min_max(const std::vector<int> &v) {
    int lo = v[0], hi = v[0];
    for (int x : v) {
        lo = std::min(lo, x);
        hi = std::max(hi, x);
    }
    return {lo, hi};
}

int main() {
    std::pair<std::string, int> person{"Sari", 24};
    auto [name, age] = person;
    std::cout << name << ' ' << age << ' ' << person.first << '\n';

    auto [lo, hi] = min_max({7, 3, 9, 4});
    std::cout << lo << ' ' << hi << '\n';

    std::tuple<std::string, int, double> row{"tea", 2, 5000.0};
    std::cout << std::get<0>(row) << ' ' << std::get<1>(row) * std::get<2>(row) << '\n';

    std::vector<std::pair<std::string, int>> scores = {{"Ana", 80}, {"Budi", 95}};
    for (const auto &[who, score] : scores) {
        std::cout << who << '=' << score << ' ';
    }
    std::cout << '\n';
}
```
```output
Sari 24 Sari
3 9
tea 10000
Ana=80 Budi=95 
```

<!-- quiz -->
1. Apa yang dilakukan `v.at(10)` pada vector berisi 3 elemen di sini?
   - [ ] Mengembalikan 0
   - [x] Berhenti dengan pesan out_of_range
   - [ ] Membaca sampah
   > v[10] akan menjadi undefined behaviour.
2. Container mana yang ukurannya tetap dan diketahui saat kompilasi?
   - [ ] `std::vector`
   - [x] `std::array`
   - [ ] `std::string`
   > Tanpa alokasi heap.
3. Apa itu lambda?
   - [x] Fungsi kecil sebaris yang bisa dikirim ke mana-mana
   - [ ] Sebuah loop
   - [ ] Sebuah container
   > Algoritma menerima lambda sebagai pembanding dan pengujian.
4. Apa yang dilakukan `auto [a, b] = some_pair;`?
   - [x] Membongkar pair menjadi dua variabel
   - [ ] Membuat array
   - [ ] Membandingkan a dan b
   > Structured binding.
<!-- /quiz -->
