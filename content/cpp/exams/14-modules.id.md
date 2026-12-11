---
title: Ujian: Modul dan paket
---

<!-- quiz -->
1. Apa yang dilakukan `#pragma once`?
   - [x] Meng-include header paling banyak sekali per file
   - [ ] Menjalankan kode sekali
   - [ ] Membuat singleton
   > Seperti include guard.
2. Bagaimana memanggil `format` dari namespace `report`?
   - [x] `report::format(...)`
   - [ ] `report.format(...)`
   - [ ] `format@report`
   > :: adalah operator cakupan.
3. Apa yang istimewa dari nama di namespace anonim?
   - [x] Hanya terlihat di file source itu
   - [ ] Bersifat global
   - [ ] Bersifat konstanta
   > Internal linkage.
<!-- /quiz -->

<!-- task -->
## Namespace suhu

Taruh fungsi `c_to_f`, `f_to_c`, dan `c_to_k` (semuanya `double -> double`) di namespace `temp`, dengan fungsi bantu `round1` di namespace anonim yang dipakai ketiganya untuk membulatkan ke satu desimal. Setiap baris masukan berisi angka dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.

```cpp starter
#include <cmath>
#include <format>
#include <iostream>
#include <string>

// tulis kodemu di sini

int main() {
    double value;
    std::string conv;
    while (std::cin >> value >> conv) {
        std::cout << value << ' ' << conv << '\n';
    }
}
```

```cpp solution
#include <cmath>
#include <format>
#include <iostream>
#include <string>

namespace {
double round1(double x) {
    return std::round(x * 10.0) / 10.0;
}
} // namespace

namespace temp {
double c_to_f(double c) {
    return round1(c * 9.0 / 5.0 + 32.0);
}
double f_to_c(double f) {
    return round1((f - 32.0) * 5.0 / 9.0);
}
double c_to_k(double c) {
    return round1(c + 273.15);
}
} // namespace temp

int main() {
    double value;
    std::string conv;
    while (std::cin >> value >> conv) {
        if (conv == "C>F") {
            std::cout << std::format("{:.1f}\n", temp::c_to_f(value));
        } else if (conv == "F>C") {
            std::cout << std::format("{:.1f}\n", temp::f_to_c(value));
        } else if (conv == "C>K") {
            std::cout << std::format("{:.1f}\n", temp::c_to_k(value));
        } else {
            std::cout << "unsupported\n";
        }
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Teori.** Di proyek sungguhan, fungsi-fungsi `temp` akan dideklarasikan di `temp.hpp` dan didefinisikan di `temp.cpp`, sementara `round1` tetap di namespace anonim di dalam `temp.cpp`: privat bagi file itu dan tidak bisa bentrok dengan `round1` lain. Pemanggil menulis `temp::c_to_f`, jadi namespace-nya mendokumentasikan asal fungsi itu.

**Praktik.** `std::round` dari `<cmath>`, setelah dikalikan 10, mempertahankan satu desimal.
<!-- /task -->

<!-- task -->
## Class inventaris

Di namespace `store`, tulis class `Inventory` dengan `std::map<std::string, int>` yang privat dan method publik `add(item, qty)`, `take(item, qty) -> bool` (false dan tanpa perubahan jika tidak cukup), serta `report() const -> std::string` (pasangan `item:qty` digabung spasi, terurut, item yang nol dihapus, atau `empty`). Baris masukan berupa `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.

```cpp starter
#include <iostream>
#include <map>
#include <string>

namespace store {
class Inventory {
  public:
    // tulis kodemu di sini

  private:
    std::map<std::string, int> items_;
};
} // namespace store

int main() {
    std::string cmd, item;
    int qty;
    while (std::cin >> cmd >> item >> qty) {
    }
    std::cout << "empty\n";
}
```

```cpp solution
#include <iostream>
#include <map>
#include <string>

namespace store {
class Inventory {
  public:
    void add(const std::string &item, int qty) {
        items_[item] += qty;
    }

    bool take(const std::string &item, int qty) {
        auto it = items_.find(item);
        if (it == items_.end() || it->second < qty) {
            return false;
        }
        it->second -= qty;
        if (it->second == 0) {
            items_.erase(it);
        }
        return true;
    }

    std::string report() const {
        std::string out;
        for (const auto &[name, qty] : items_) {
            out += (out.empty() ? "" : " ") + name + ":" + std::to_string(qty);
        }
        return out.empty() ? "empty" : out;
    }

  private:
    std::map<std::string, int> items_;
};
} // namespace store

int main() {
    store::Inventory inv;
    std::string cmd, item;
    int qty;
    while (std::cin >> cmd >> item >> qty) {
        if (cmd == "add") {
            inv.add(item, qty);
        } else if (!inv.take(item, qty)) {
            std::cout << "no\n";
        }
    }
    std::cout << inv.report() << '\n';
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Teori.** Map yang privat hanya bisa berubah lewat `add` dan `take`, sehingga stok tidak pernah bisa negatif. `take` memakai `find` alih-alih `[]`, yang akan menyisipkan item yang tidak ada secara tidak sengaja. `std::map` menjaga item tetap terurut, jadi laporannya tidak butuh pengurutan tambahan; `report` bersifat `const` karena hanya membaca.

**Praktik.** `erase(it)` menghapus entri yang ditunjuk iterator tanpa pencarian kedua.
<!-- /task -->
