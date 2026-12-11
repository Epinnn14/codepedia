---
title: Interface dan generic
level: intermediate
minutes: 30
summary: Abstract base class dengan fungsi virtual murni, override, menyimpan tipe berbeda di balik satu interface dengan unique_ptr, template, concept, dan kapan memilih masing-masing.
---

## Interface dengan fungsi virtual

**Abstract base class** mendeklarasikan apa yang harus dilakukan anak-anaknya dengan fungsi **virtual murni** (`virtual double area() const = 0;`). Setiap class turunan mengimplementasikannya dengan `override`, yang membuat compiler memeriksa bahwa signature-nya benar-benar cocok. Kode yang memegang referensi atau pointer ke base memanggil implementasi yang tepat saat berjalan (**dynamic dispatch**). Base class yang dipakai seperti ini butuh destruktor `virtual` agar menghapus lewat pointer base menghancurkan seluruh objek.

```cpp run
#include <format>
#include <iostream>
#include <memory>
#include <numbers>
#include <string>
#include <vector>

class Shape {
  public:
    virtual ~Shape() = default;
    virtual double area() const = 0;
    virtual std::string name() const = 0;
    std::string describe() const { // shared code built on the interface
        return std::format("{} with area {:.2f}", name(), area());
    }
};

class Circle : public Shape {
  public:
    explicit Circle(double r) : r_(r) {}
    double area() const override {
        return std::numbers::pi * r_ * r_;
    }
    std::string name() const override {
        return "circle";
    }

  private:
    double r_;
};

class Rect : public Shape {
  public:
    Rect(double w, double h) : w_(w), h_(h) {}
    double area() const override {
        return w_ * h_;
    }
    std::string name() const override {
        return "rect";
    }

  private:
    double w_, h_;
};

int main() {
    std::vector<std::unique_ptr<Shape>> shapes;
    shapes.push_back(std::make_unique<Circle>(1.0));
    shapes.push_back(std::make_unique<Rect>(2.0, 3.0));
    double total = 0;
    for (const auto &s : shapes) {
        std::cout << s->describe() << '\n';
        total += s->area();
    }
    std::cout << std::format("total {:.2f}\n", total);
}
```
```output
circle with area 3.14
rect with area 6.00
total 9.14
```

`std::unique_ptr<Shape>` memiliki setiap objek dan menghapusnya otomatis (pelajaran 17); vector-nya bisa menyimpan lingkaran dan persegi panjang berdampingan karena yang disimpan adalah pointer ke base. `std::numbers::pi` berasal dari `<numbers>` (C++20).

## Template

**Template** menulis kode sekali untuk banyak tipe: `template <typename T> T largest(const std::vector<T>& v)`. Compiler membuat versi terpisah untuk setiap tipe yang dipakai, jadi tidak ada biaya saat berjalan. Template class bekerja dengan cara yang sama: `std::vector<T>` sendiri adalah salah satunya.

```cpp run
#include <iostream>
#include <optional>
#include <string>
#include <vector>

template <typename T>
std::optional<T> largest(const std::vector<T> &items) {
    if (items.empty()) {
        return std::nullopt;
    }
    T best = items[0];
    for (const T &item : items) {
        if (best < item) {
            best = item;
        }
    }
    return best;
}

template <typename T>
class Stack {
  public:
    void push(T value) {
        items_.push_back(std::move(value));
    }
    std::optional<T> pop() {
        if (items_.empty()) {
            return std::nullopt;
        }
        T top = std::move(items_.back());
        items_.pop_back();
        return top;
    }
    std::size_t size() const {
        return items_.size();
    }

  private:
    std::vector<T> items_;
};

int main() {
    std::cout << *largest(std::vector<int>{3, 9, 4}) << ' '
              << *largest(std::vector<std::string>{"kiwi", "apple"}) << ' '
              << largest(std::vector<double>{}).has_value() << '\n';
    Stack<std::string> s;
    s.push("a");
    s.push("b");
    std::cout << *s.pop() << ' ' << s.size() << ' ' << *s.pop() << ' ' << s.pop().has_value()
              << '\n';
}
```
```output
9 kiwi 0
b 1 a 0
```

## Concept

Template tanpa batasan menerima tipe apa saja dan gagal dengan error panjang jauh di dalam ketika tipenya tidak cocok. **Concept** C++20 menamai persyaratannya sejak awal: `template <std::totally_ordered T>` atau milikmu sendiri `concept Priced = requires(const T& t) { { t.price() } -> std::convertible_to<long>; };`. Error-nya lalu menyebut persyaratan mana yang gagal. Concept memberi template "interface" yang diperiksa, seperti yang diberikan fungsi virtual kepada class, tetapi diputuskan saat kompilasi.

Pilih **fungsi virtual** ketika kumpulan tipenya terbuka dan kamu perlu menyimpan tipe campuran bersama-sama; pilih **template dengan concept** ketika tipenya diketahui saat kompilasi dan kamu ingin tanpa overhead.

```cpp run
#include <concepts>
#include <iostream>
#include <string>
#include <vector>

template <typename T>
concept Priced = requires(const T &item) {
    { item.price() } -> std::convertible_to<long>;
};

struct Food {
    std::string name;
    long cost;
    long price() const {
        return cost;
    }
};

struct Ticket {
    int seats;
    long each;
    long price() const {
        return seats * each;
    }
};

template <Priced T>
long total(const std::vector<T> &items) {
    long sum = 0;
    for (const auto &item : items) {
        sum += item.price();
    }
    return sum;
}

int main() {
    std::vector<Food> lunch = {{"nasi", 15000}, {"teh", 5000}};
    std::vector<Ticket> tickets = {{2, 250000}};
    std::cout << total(lunch) << ' ' << total(tickets) << '\n';
    std::cout << std::boolalpha << Priced<Food> << ' ' << Priced<std::string> << '\n';
    // total(std::vector<int>{1, 2}); // error: int does not satisfy Priced
}
```
```output
20000 500000
true false
```

<!-- quiz -->
1. Apa yang dideklarasikan `= 0` setelah fungsi virtual?
   - [x] Fungsi virtual murni yang wajib diimplementasikan setiap anak
   - [ ] Nilai bawaan
   - [ ] Fungsi yang dihapus
   > Class-nya menjadi abstrak.
2. Mengapa menulis `override`?
   - [x] Compiler memeriksa bahwa ia benar-benar meng-override fungsi base
   - [ ] Diwajibkan demi kecepatan
   - [ ] Menjadikan fungsinya privat
   > Salah ketik di signature menjadi error.
3. Mengapa base class polimorfik butuh destruktor virtual?
   - [x] Agar menghapus lewat pointer base menghancurkan seluruh objek turunan
   - [ ] Gaya
   - [ ] Tidak butuh
   > Jika tidak, hanya bagian base yang dihancurkan.
4. Apa yang ditambahkan concept pada template?
   - [x] Persyaratan bernama yang diperiksa saat kompilasi dengan error yang jelas
   - [ ] Pemeriksaan saat berjalan
   - [ ] Dispatch virtual
   > Error menyebut persyaratan yang gagal.
<!-- /quiz -->
