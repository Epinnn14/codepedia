---
title: Ujian: Interface dan generic
---

<!-- quiz -->
1. Apa yang membuat sebuah class menjadi abstrak?
   - [x] Setidaknya satu fungsi virtual murni (`= 0`)
   - [ ] Kata kunci abstract
   - [ ] Member privat
   > Ia tidak bisa dibuat objeknya.
2. Mengapa objek turunan disimpan sebagai `std::unique_ptr<Base>` di vector?
   - [x] Tipe turunan yang berbeda bisa berbagi satu container dan dihapus otomatis
   - [ ] Lebih cepat daripada nilai
   - [ ] Diwajibkan oleh virtual
   > Menyimpan Base sebagai nilai akan memotong objeknya.
3. Apa arti `template <std::integral T>`?
   - [x] T harus bertipe integer
   - [ ] T adalah variabel int
   - [ ] T apa saja
   > Concept standar dari <concepts>.
<!-- /quiz -->

<!-- task -->
## Barang berharga

Tulis class abstrak `Priced` dengan virtual murni `long price() const` dan `std::string label() const`, serta `std::string line() const` yang bukan virtual dan mengembalikan `<label>: <harga>`. Turunkan `Food` (label adalah namanya) dan `Ticket` (label `<acara> x<kursi>`, harga kursi × each). Baris masukan berupa `food NAMA HARGA` atau `ticket ACARA KURSI EACH`. Simpan sebagai `std::vector<std::unique_ptr<Priced>>`, cetak setiap `line()`, lalu `total <jumlah>`.

```cpp starter
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class Priced {
  public:
    virtual ~Priced() = default;
    // tulis kodemu di sini
};

int main() {
    std::vector<std::unique_ptr<Priced>> items;
    std::string kind;
    while (std::cin >> kind) {
        std::string rest;
        std::getline(std::cin, rest);
    }
    std::cout << "total 0\n";
}
```

```cpp solution
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class Priced {
  public:
    virtual ~Priced() = default;
    virtual long price() const = 0;
    virtual std::string label() const = 0;
    std::string line() const {
        return label() + ": " + std::to_string(price());
    }
};

class Food : public Priced {
  public:
    Food(std::string name, long price) : name_(std::move(name)), price_(price) {}
    long price() const override {
        return price_;
    }
    std::string label() const override {
        return name_;
    }

  private:
    std::string name_;
    long price_;
};

class Ticket : public Priced {
  public:
    Ticket(std::string event, long seats, long each)
        : event_(std::move(event)), seats_(seats), each_(each) {}
    long price() const override {
        return seats_ * each_;
    }
    std::string label() const override {
        return event_ + " x" + std::to_string(seats_);
    }

  private:
    std::string event_;
    long seats_, each_;
};

int main() {
    std::vector<std::unique_ptr<Priced>> items;
    std::string kind, name;
    while (std::cin >> kind >> name) {
        long a, b;
        if (kind == "food") {
            std::cin >> a;
            items.push_back(std::make_unique<Food>(name, a));
        } else {
            std::cin >> a >> b;
            items.push_back(std::make_unique<Ticket>(name, a, b));
        }
    }
    long total = 0;
    for (const auto &item : items) {
        std::cout << item->line() << '\n';
        total += item->price();
    }
    std::cout << "total " << total << '\n';
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Teori.** `line()` ditulis sekali di base class dan bekerja untuk setiap subclass karena memanggil `label()` dan `price()` yang virtual, yang diarahkan ke implementasi yang tepat saat berjalan. Destruktor virtual membuat penghapusan lewat `std::unique_ptr<Priced>` menghancurkan seluruh objek.

**Praktik.** `override` membuat compiler memastikan setiap method benar-benar meng-override method di `Priced`.
<!-- /task -->

<!-- task -->
## Terbesar generik

Tulis `template <std::totally_ordered T> std::optional<T> largest(const std::vector<T>& v)` yang mengembalikan elemen terbesar (yang pertama bila seri) atau `std::nullopt`. Masukan terdiri dari tiga baris: bilangan bulat, lalu desimal, lalu kata (masing-masing boleh kosong). Cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.

```cpp starter
#include <concepts>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

template <std::totally_ordered T>
std::optional<T> largest(const std::vector<T> &v) {
    // tulis kodemu di sini
    return std::nullopt;
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::cout << "largest: none\n";
    }
}
```

```cpp solution
#include <concepts>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

template <std::totally_ordered T>
std::optional<T> largest(const std::vector<T> &v) {
    if (v.empty()) {
        return std::nullopt;
    }
    T best = v[0];
    for (const T &x : v) {
        if (best < x) {
            best = x;
        }
    }
    return best;
}

template <typename T>
std::vector<T> read_line() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::vector<T> out;
    for (T x; in >> x;) {
        out.push_back(x);
    }
    return out;
}

template <typename T>
void report(const std::optional<T> &value) {
    if (value) {
        std::cout << "largest: " << *value << '\n';
    } else {
        std::cout << "largest: none\n";
    }
}

int main() {
    auto ints = read_line<long>();
    auto reals = read_line<double>();
    auto words = read_line<std::string>();
    report(largest(ints));
    report(largest(reals));
    report(largest(words));
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Teori.** Satu template bekerja untuk `long`, `double`, dan `std::string` karena ketiganya memenuhi `std::totally_ordered`; mengirim tipe tanpa `<` gagal dengan error concept yang jelas. Memakai `best < x` (lebih besar secara ketat) mempertahankan maksimum pertama bila seri. Template bantu `read_line<T>` dan `report<T>` memakai ulang gagasan yang sama untuk input dan output.

**Praktik.** `"ada" > "Ada"` karena huruf kecil berada setelah huruf kapital dalam ASCII.
<!-- /task -->
