---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Bagaimana fungsi sebaiknya menerima vector besar yang hanya dibacanya?
   - [x] `const std::vector<int>&`
   - [ ] `std::vector<int>`
   - [ ] `std::vector<int>&`
   > Tanpa salinan dan tanpa perubahan.
2. Apa yang membuat dua fungsi bisa berbagi nama?
   - [x] Tipe parameter berbeda (overloading)
   - [ ] Hanya tipe kembalian berbeda
   - [ ] Tidak ada
   > Tipe kembalian saja tidak cukup.
3. Apa cara yang bersih untuk mengembalikan min dan max bersamaan?
   - [x] Kembalikan struct atau pair lalu pakai structured binding
   - [ ] Dua pernyataan return
   - [ ] Variabel global
   > auto [lo, hi] = f();
<!-- /quiz -->

<!-- task -->
## Pengecek bilangan prima

Tulis `bool is_prime(std::int64_t n)` lalu pakai: untuk setiap angka masukan `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua angka, cetak `primes: <jumlah>`.

```cpp starter
#include <cstdint>
#include <iostream>

bool is_prime(std::int64_t n) {
    // tulis kodemu di sini
    return n == 2;
}

int main() {
    std::int64_t n;
    while (std::cin >> n) {
        std::cout << n << ' ' << is_prime(n) << '\n';
    }
}
```

```cpp solution
#include <cstdint>
#include <iostream>

bool is_prime(std::int64_t n) {
    if (n < 2) {
        return false;
    }
    for (std::int64_t d = 2; d * d <= n; ++d) {
        if (n % d == 0) {
            return false;
        }
    }
    return true;
}

int main() {
    std::int64_t n;
    int count = 0;
    while (std::cin >> n) {
        bool prime = is_prime(n);
        count += prime;
        std::cout << n << (prime ? " prime" : " not prime") << '\n';
    }
    std::cout << "primes: " << count << '\n';
}
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Teori.** Pembagi di atas √n berpasangan dengan pembagi di bawah √n, jadi menguji selama `d * d <= n` sudah cukup: sekitar 31 623 percobaan untuk 1 000 000 007. Mengembalikan `false` begitu pembagi ditemukan menjaga fungsinya tetap pendek.

**Praktik.** Tangani 0 dan 1 lebih dulu; `count += prime` menambahkan 1 atau 0 karena `bool` bisa dikonversi menjadi integer.
<!-- /task -->

<!-- task -->
## Min, maks, dan rata-rata

Tulis `std::optional<Stats> stats(const std::vector<int>& v)` dengan `Stats` menyimpan `min`, `max`, dan `mean`, yang mengembalikan `std::nullopt` untuk vector kosong. Setiap baris masukan berisi bilangan bulat dipisah spasi (mungkin tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu desimal, atau `empty`.

```cpp starter
#include <format>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Stats {
    int min, max;
    double mean;
};

std::optional<Stats> stats(const std::vector<int> &v) {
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
#include <algorithm>
#include <format>
#include <iostream>
#include <numeric>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Stats {
    int min, max;
    double mean;
};

std::optional<Stats> stats(const std::vector<int> &v) {
    if (v.empty()) {
        return std::nullopt;
    }
    auto [lo, hi] = std::ranges::minmax_element(v);
    double mean = std::accumulate(v.begin(), v.end(), 0L) / static_cast<double>(v.size());
    return Stats{*lo, *hi, mean};
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::istringstream in(line);
        std::vector<int> values;
        for (int x; in >> x;) {
            values.push_back(x);
        }
        if (auto s = stats(values)) {
            std::cout << std::format("min={} max={} mean={:.1f}\n", s->min, s->max, s->mean);
        } else {
            std::cout << "empty\n";
        }
    }
}
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Teori.** Mengembalikan struct di dalam `std::optional` memberi tiga hasil sekaligus "tanpa hasil" yang eksplisit tanpa parameter output. `std::ranges::minmax_element` menemukan kedua ujung dalam satu kali jalan dan mengembalikan iterator, yang dibongkar dengan structured binding. `std::accumulate` dengan `0L` menjumlahkan ke dalam `long`.

**Praktik.** `for (int x; in >> x;)` membaca angka dari baris itu sampai habis.
<!-- /task -->
