---
title: Loop dan perulangan
level: beginner
minutes: 20
summary: Loop for yang menghitung, for berbasis rentang atas container, while dan do-while, break dan continue, loop bersarang, serta menghindari jebakan selisih satu dan unsigned.
---

## for dan for berbasis rentang

`for (int i = 0; i < n; ++i)` klasik digunakan untuk menghitung. **For berbasis rentang** `for (auto x : container)` mengunjungi setiap elemen vector, array, string, atau daftar kurung kurawal tanpa indeks; tulis `const auto&` agar tidak menyalin elemen besar dan `auto&` untuk mengubahnya di tempat. Utamakan bentuk rentang setiap kali kamu tidak butuh indeksnya.

```cpp run
#include <iostream>
#include <string>
#include <vector>

int main() {
    for (int i = 0; i < 5; ++i) {
        std::cout << i << ' ';
    }
    std::cout << '\n';
    for (int i = 10; i > 0; i -= 3) {
        std::cout << i << ' ';
    }
    std::cout << '\n';

    std::vector<int> prices = {12000, 5000, 18000, 7500};
    int total = 0;
    for (int p : prices) {
        total += p;
    }
    for (auto &p : prices) {
        p += p / 10; // auto& changes the elements
    }
    std::vector<std::string> names = {"Ana", "Budi", "Cici"};
    for (const auto &name : names) {
        std::cout << name << ' ';
    }
    std::cout << "\ntotal " << total << ", first price now " << prices[0] << '\n';
}
```
```output
0 1 2 3 4 
10 7 4 1 
Ana Budi Cici 
total 42500, first price now 13200
```

## while dan do-while

`while (kondisi)` mengulang selama kondisinya terpenuhi dan cocok untuk loop yang panjangnya tidak diketahui sebelumnya. `do { … } while (kondisi);` memeriksa di akhir, jadi badannya berjalan setidaknya sekali.

## Jebakan unsigned

`v.size()` mengembalikan `std::size_t` yang unsigned. Menghitung mundur dengan `for (std::size_t i = v.size() - 1; i >= 0; --i)` tidak pernah berakhir, karena nilai unsigned selalu `>= 0`, dan `v.size() - 1` sangat besar untuk vector kosong. Pakai rentang terbalik (`std::views::reverse`, pelajaran 16), iterator terbalik, atau hitung mundur dengan `i > 0` dan indeks `i - 1`.

```cpp run
#include <iostream>
#include <vector>

int main() {
    long balance = 1000000;
    int years = 0;
    while (balance < 2000000) {
        balance += balance * 7 / 100;
        ++years;
    }
    std::cout << "doubled after " << years << " years: " << balance << '\n';

    int digits = 0, number = 90210;
    do {
        ++digits;
        number /= 10;
    } while (number != 0);
    std::cout << digits << " digits\n";

    std::vector<int> v = {1, 2, 3};
    for (std::size_t i = v.size(); i > 0; --i) {
        std::cout << v[i - 1] << ' ';
    }
    for (auto it = v.rbegin(); it != v.rend(); ++it) {
        std::cout << *it * 10 << ' ';
    }
    std::cout << '\n';
}
```
```output
doubled after 11 years: 2104847
5 digits
3 2 1 30 20 10 
```

## break, continue, dan loop bersarang

`break` keluar dari loop terdalam dan `continue` melompat ke putaran berikutnya. Untuk keluar dari beberapa loop sekaligus, taruh loop-nya di fungsi lalu `return`, atau pakai flag di kondisi loop luar.

```cpp run
#include <array>
#include <iostream>
#include <optional>
#include <utility>

std::optional<std::pair<int, int>> find_zero(const std::array<std::array<int, 3>, 3> &grid) {
    for (int r = 0; r < 3; ++r) {
        for (int c = 0; c < 3; ++c) {
            if (grid[r][c] == 0) {
                return std::pair{r, c}; // leaves both loops
            }
        }
    }
    return std::nullopt;
}

int main() {
    for (int i = 1; i <= 10; ++i) {
        if (i % 3 == 0) {
            continue;
        }
        if (i > 8) {
            break;
        }
        std::cout << i << ' ';
    }
    std::cout << '\n';
    std::array<std::array<int, 3>, 3> grid{{{1, 2, 3}, {4, 0, 6}, {7, 8, 9}}};
    if (auto pos = find_zero(grid)) {
        std::cout << "zero at row " << pos->first << " col " << pos->second << '\n';
    }
}
```
```output
1 2 4 5 7 8 
zero at row 1 col 1
```

Kembali dari fungsi adalah cara paling bersih keluar dari loop bersarang. `std::optional` (pelajaran 13) berarti "mungkin ada hasil": `std::nullopt` berarti tidak ada, dan `if (auto pos = …)` mengujinya.

<!-- quiz -->
1. Kapan menulis `const auto&` di for berbasis rentang?
   - [x] Untuk membaca elemen tanpa menyalinnya
   - [ ] Untuk mengubahnya
   - [ ] Tidak pernah
   > auto& mengubahnya di tempat.
2. Mengapa `for (size_t i = n - 1; i >= 0; --i)` tidak pernah berhenti?
   - [x] Nilai unsigned selalu >= 0
   - [ ] n salah
   - [ ] Ia berhenti
   > Pakai i > 0 dan indeks i - 1.
3. Loop mana yang selalu berjalan sekali?
   - [ ] while
   - [x] do-while
   - [ ] for
   > Kondisinya ada di akhir.
4. Apa cara yang bersih untuk keluar dari dua loop bersarang?
   - [x] Kembali dari sebuah fungsi
   - [ ] Dua break berturut-turut
   - [ ] continue
   > break hanya keluar dari loop dalam.
<!-- /quiz -->
