---
title: Pemrograman fungsional
level: advanced
minutes: 30
summary: Lambda dan tangkapannya, std::function, algoritma seperti transform, copy_if, dan accumulate, ranges dan view C++20, pipeline yang malas, dan mengembalikan fungsi.
---

## Lambda

Lambda `[tangkapan](param) { badan }` adalah objek fungsi tanpa nama. **Daftar tangkapan** menyatakan variabel luar mana yang boleh dipakainya: `[x]` menyalin `x`, `[&x]` merujuk ke sana, `[=]` dan `[&]` menangkap semua yang dipakai, dengan salinan atau dengan referensi. Lambda yang mengubah salinannya sendiri butuh `mutable`. Hati-hati dengan `[&]` ketika lambda hidup lebih lama dari variabel yang dirujuknya. `std::function<R(Args…)>` bisa menyimpan pemanggil apa pun dengan signature itu, dengan biaya kecil saat berjalan.

```cpp run
#include <functional>
#include <iostream>
#include <string>
#include <vector>

std::function<int(int)> make_adder(int n) {
    return [n](int x) { return x + n; }; // n is copied into the lambda
}

int apply_twice(const std::function<int(int)> &f, int x) {
    return f(f(x));
}

int main() {
    int tax = 11;
    auto with_tax = [tax](int price) { return price + price * tax / 100; };
    std::cout << with_tax(10000) << ' ' << apply_twice([](int x) { return x * 3; }, 2) << '\n';

    auto add5 = make_adder(5);
    std::cout << apply_twice(add5, 1) << '\n';

    int calls = 0;
    auto counted = [&calls](int x) {
        ++calls;
        return x * x;
    }; // refers to calls
    counted(3);
    counted(4);
    std::cout << "calls " << calls << '\n';

    auto next_id = [id = 0]() mutable { return ++id; }; // its own counter
    std::cout << next_id() << next_id() << next_id() << '\n';

    std::vector<std::function<std::string(const std::string &)>> steps = {
        [](const std::string &s) { return s + "!"; },
        [](const std::string &s) { return "<" + s + ">"; },
    };
    std::string text = "hi";
    for (const auto &step : steps) {
        text = step(text);
    }
    std::cout << text << '\n';
}
```
```output
11100 18
11
calls 2
123
<hi!>
```

`[id = 0]` adalah **init capture**: ia membuat variabel baru yang dimiliki lambda, dan `mutable` membuat lambda bisa mengubahnya di antara pemanggilan.

## Algoritma

`<algorithm>` dan `<numeric>` menggantikan banyak loop yang ditulis tangan: `std::transform` memetakan, `std::copy_if` menyaring, `std::accumulate` melipat, `std::count_if`, `std::any_of`, dan `std::all_of` menguji. Masing-masing menamai maksudnya, sehingga pembaca tidak perlu menguraikan sebuah loop.

```cpp run
#include <algorithm>
#include <iostream>
#include <iterator>
#include <numeric>
#include <vector>

int main() {
    std::vector<int> prices = {12000, 5000, 18000, 7500, 30000};
    std::vector<int> cheap;
    std::copy_if(prices.begin(), prices.end(), std::back_inserter(cheap),
                 [](int p) { return p < 15000; });
    std::vector<int> doubled(prices.size());
    std::transform(prices.begin(), prices.end(), doubled.begin(), [](int p) { return p * 2; });
    long total = std::accumulate(prices.begin(), prices.end(), 0L);
    long product = std::accumulate(prices.begin(), prices.begin() + 2, 1L,
                                   [](long acc, int p) { return acc * p; });

    for (int p : cheap) {
        std::cout << p << ' ';
    }
    std::cout << "| " << doubled[0] << " | " << total << " | " << product << '\n';
    std::cout << std::boolalpha
              << std::any_of(prices.begin(), prices.end(), [](int p) { return p > 25000; }) << ' '
              << std::all_of(prices.begin(), prices.end(), [](int p) { return p > 0; }) << '\n';
}
```
```output
12000 5000 7500 | 24000 | 72500 | 60000000
true true
```

## Ranges dan view

**Ranges** C++20 membuat algoritma bisa menerima seluruh container (`std::ranges::sort(v)`), dan **view** membangun pipeline yang malas dengan `|`: `v | std::views::filter(pred) | std::views::transform(f) | std::views::take(3)`. Tidak ada yang dihitung sampai kamu menelusuri hasilnya, dan tidak ada vector perantara yang dibuat. `std::views::iota(1)` adalah deret tanpa akhir 1, 2, 3, …, aman dipakai selama ada sesuatu seperti `take` yang membatasinya.

<!-- diagram: pipeline -->

```cpp run
#include <iostream>
#include <map>
#include <ranges>
#include <string>
#include <vector>

int main() {
    std::vector<int> nums = {1, 2, 3, 4, 5, 6, 7, 8};
    auto even_squares = nums | std::views::filter([](int n) { return n % 2 == 0; }) |
                        std::views::transform([](int n) { return n * n; });
    for (int x : even_squares) {
        std::cout << x << ' ';
    }
    std::cout << '\n';

    for (int x : std::views::iota(1) | std::views::filter([](int n) { return n % 7 == 0; }) |
                     std::views::take(3)) {
        std::cout << x << ' ';
    }
    for (int x : nums | std::views::reverse | std::views::take(2)) {
        std::cout << x << ' ';
    }
    std::cout << '\n';

    std::map<std::string, int> stock = {{"rice", 25}, {"salt", 0}, {"tea", 4}};
    for (const auto &name : stock | std::views::filter([](const auto &kv) {
                                return kv.second > 0;
                            }) | std::views::keys) {
        std::cout << name << ' ';
    }
    std::cout << '\n';
}
```
```output
4 16 36 64 
7 14 21 8 7 
rice tea 
```

`std::views::keys` memilih elemen pertama dari setiap pasangan, jadi pipeline terakhir mendaftar barang yang masih ada stoknya tanpa membangun container baru.

<!-- quiz -->
1. Apa arti `[&calls]` di sebuah lambda?
   - [x] Lambda merujuk ke variabel luar calls
   - [ ] Ia menyalin calls
   - [ ] calls adalah parameter
   > [calls] akan menyalinnya.
2. Mengapa `[id = 0]() mutable { return ++id; }` butuh mutable?
   - [x] Salinan yang ditangkap bersifat const kecuali lambda-nya mutable
   - [ ] id global
   - [ ] Tidak butuh
   > mutable mengizinkan mengubah salinannya sendiri.
3. Kapan `nums | std::views::filter(f)` dievaluasi?
   - [ ] Langsung menjadi vector baru
   - [x] Secara malas, ketika kamu menelusurinya
   - [ ] Tidak pernah
   > View menghitung sesuai permintaan.
4. Algoritma mana yang melipat rentang menjadi satu nilai?
   - [x] `std::accumulate`
   - [ ] `std::copy_if`
   - [ ] `std::sort`
   > Dari <numeric>.
<!-- /quiz -->
