---
title: Ujian: Pemrograman fungsional
---

<!-- quiz -->
1. Apa yang ditangkap `[=]`?
   - [x] Setiap variabel luar yang dipakai, dengan salinan
   - [ ] Tidak ada
   - [ ] Semuanya dengan referensi
   > [&] menangkap dengan referensi.
2. Apa yang bisa disimpan `std::function<int(int)>`?
   - [x] Pemanggil apa pun yang menerima int dan mengembalikan int
   - [ ] Hanya lambda
   - [ ] Hanya pointer fungsi
   > Lambda, fungsi, dan objek fungsi.
3. Apakah view seperti `std::views::filter` membuat container baru?
   - [x] Tidak, ia menghitung secara malas saat kamu menelusuri
   - [ ] Ya, sebuah vector
   - [ ] Ya, sebuah list
   > Kumpulkan ke vector jika kamu perlu menyimpan hasilnya.
<!-- /quiz -->

<!-- task -->
## Pipeline pesanan

Setiap baris berisi `pelanggan jumlah status`. Dengan algoritma atau ranges (tanpa loop indeks yang ditulis tangan atas pesanan), cetak `paid total <jumlah>`, `cancelled <banyaknya>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama bila seri) atau `largest none`, dan `customers <nama>` berisi pelanggan lunas yang unik, terurut, dan dipisah koma, atau `none`.

```cpp starter
#include <algorithm>
#include <iostream>
#include <numeric>
#include <ranges>
#include <set>
#include <string>
#include <vector>

struct Order {
    std::string customer;
    long amount;
    std::string status;
};

int main() {
    std::vector<Order> orders;
    Order o;
    while (std::cin >> o.customer >> o.amount >> o.status) {
        orders.push_back(o);
    }
    // tulis kodemu di sini
    std::cout << orders.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <numeric>
#include <ranges>
#include <set>
#include <string>
#include <vector>

struct Order {
    std::string customer;
    long amount;
    std::string status;
};

int main() {
    std::vector<Order> orders;
    Order o;
    while (std::cin >> o.customer >> o.amount >> o.status) {
        orders.push_back(o);
    }
    auto is_paid = [](const Order &x) { return x.status == "paid"; };
    std::vector<Order> paid;
    std::ranges::copy_if(orders, std::back_inserter(paid), is_paid);

    long total = std::accumulate(paid.begin(), paid.end(), 0L,
                                 [](long s, const Order &x) { return s + x.amount; });
    auto cancelled =
        std::ranges::count_if(orders, [](const Order &x) { return x.status == "cancelled"; });
    std::cout << "paid total " << total << '\n' << "cancelled " << cancelled << '\n';

    auto best = std::ranges::max_element(
        paid, [](const Order &a, const Order &b) { return a.amount < b.amount; });
    if (best != paid.end()) {
        std::cout << "largest " << best->customer << ' ' << best->amount << '\n';
    } else {
        std::cout << "largest none\n";
    }

    auto names_view = paid | std::views::transform(&Order::customer);
    std::set<std::string> names(names_view.begin(), names_view.end());
    std::string joined;
    for (const auto &n : names) {
        joined += (joined.empty() ? "" : ",") + n;
    }
    std::cout << "customers " << (joined.empty() ? "none" : joined) << '\n';
}
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Teori.** Setiap jawaban adalah satu algoritma bernama: `copy_if` menyaring, `accumulate` melipat, `count_if` menghitung, `max_element` mencari yang terbesar dan mengembalikan maksimum **pertama** bila seri. `std::views::transform(&Order::customer)` memproyeksikan setiap pesanan ke namanya secara malas, dan `std::set` membuat nama-namanya unik dan terurut.

**Praktik.** Pointer member seperti `&Order::customer` bisa dipakai sebagai proyeksi di ranges.
<!-- /task -->

<!-- task -->
## Penyusun fungsi

Baris pertama berisi angka `x`; baris kedua mendaftar langkah yang dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun `std::vector<std::pair<std::string, std::function<long(long)>>>` dari langkah-langkah yang sah (lambda yang menangkap N), lalu terapkan berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`. Langkah yang tidak dikenal atau rusak mencetak `skip <langkah>` dan tidak disertakan.

```cpp starter
#include <functional>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

int main() {
    long x;
    std::cin >> x >> std::ws;
    std::string line;
    std::getline(std::cin, line);
    std::vector<std::pair<std::string, std::function<long(long)>>> steps;
    // tulis kodemu di sini
    std::cout << "result " << x << '\n';
}
```

```cpp solution
#include <charconv>
#include <functional>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

std::optional<std::function<long(long)>> make_step(const std::string &word) {
    if (word == "neg") {
        return [](long v) { return -v; };
    }
    if (word == "sq") {
        return [](long v) { return v * v; };
    }
    auto colon = word.find(':');
    if (colon == std::string::npos) {
        return std::nullopt;
    }
    std::string name = word.substr(0, colon), arg = word.substr(colon + 1);
    long n = 0;
    auto [end, error] = std::from_chars(arg.data(), arg.data() + arg.size(), n);
    if (arg.empty() || error != std::errc() || end != arg.data() + arg.size()) {
        return std::nullopt;
    }
    if (name == "add") {
        return [n](long v) { return v + n; };
    }
    if (name == "mul") {
        return [n](long v) { return v * n; };
    }
    return std::nullopt;
}

int main() {
    long x;
    std::cin >> x >> std::ws;
    std::string line;
    std::getline(std::cin, line);
    std::vector<std::pair<std::string, std::function<long(long)>>> steps;
    std::istringstream words(line);
    for (std::string w; words >> w;) {
        if (auto f = make_step(w)) {
            steps.emplace_back(w, *f);
        } else {
            std::cout << "skip " << w << '\n';
        }
    }
    for (const auto &[name, f] : steps) {
        x = f(x);
        std::cout << name << " -> " << x << '\n';
    }
    std::cout << "result " << x << '\n';
}
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Teori.** Setiap lambda punya tipenya sendiri, jadi `std::function<long(long)>`-lah yang membuat lambda yang berbeda bisa berada dalam satu vector. `[n](long v) { return v + n; }` menyalin `n` ke dalam lambda, sehingga tetap sah setelah `make_step` kembali. `std::optional` melaporkan langkah yang rusak tanpa exception.

**Praktik.** `std::cin >> x >> std::ws` melewati baris baru agar `std::getline` berikutnya membaca baris langkah (atau tidak membaca apa pun).
<!-- /task -->
