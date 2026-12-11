---
title: Class, struct, dan objek
level: intermediate
minutes: 30
summary: Class dengan data privat dan method publik, konstruktor dan member initializer list, fungsi member const, operator overloading, enum class, serta destruktor dengan RAII.
---

## Class

`class` membungkus data (**member**) dengan fungsi-fungsi yang bekerja padanya (**method**). Member `private:` hanya bisa disentuh method milik class itu sendiri, member `public:` oleh siapa saja; `struct` sama saja dengan public sebagai bawaannya. **Konstruktor** bernama sama dengan class-nya dan menyiapkan objek yang sah, idealnya dengan **member initializer list** (`: owner_(owner), balance_(0)`). Method yang hanya membaca ditandai `const`, sehingga bisa dipanggil pada objek `const`.

<!-- diagram: class-instances -->

```cpp run
#include <iostream>
#include <optional>
#include <string>

class Account {
  public:
    explicit Account(std::string owner) : owner_(std::move(owner)) {}

    void deposit(long amount) {
        balance_ += amount;
    }

    std::optional<std::string> withdraw(long amount) {
        if (amount > balance_) {
            return "only " + std::to_string(balance_) + " available";
        }
        balance_ -= amount;
        return std::nullopt;
    }

    long balance() const {
        return balance_;
    }
    const std::string &owner() const {
        return owner_;
    }

  private:
    std::string owner_;
    long balance_ = 0;
};

int main() {
    Account nina("Nina");
    nina.deposit(75000);
    if (auto err = nina.withdraw(100000)) {
        std::cout << "error: " << *err << '\n';
    }
    nina.withdraw(25000);
    std::cout << nina.owner() << ": " << nina.balance() << '\n';
    // nina.balance_ = 1000000; // error: 'balance_' is a private member
    Account copy = nina; // copies every member
    copy.deposit(1);
    std::cout << nina.balance() << ' ' << copy.balance() << '\n';
}
```
```output
error: only 75000 available
Nina: 50000
50000 50001
```

Menjaga `balance_` tetap privat berarti satu-satunya cara mengubahnya adalah lewat `deposit` dan `withdraw`, sehingga aturannya (tidak boleh saldo negatif) tidak bisa dilewati. `explicit` mencegah compiler mengubah string biasa menjadi `Account` secara tidak sengaja. Garis bawah di akhir nama adalah kebiasaan penamaan yang umum untuk member privat.

## Operator dan enum class

Class bisa mendefinisikan operator: `operator==`, `operator+`, dan `operator<<` untuk mencetak dengan `std::cout`. `operator<=>` dari C++20 dengan `= default` membuat keenam perbandingan dari member-membernya secara berurutan. Pakai `enum class` untuk sekumpulan status bernama yang tetap.

```cpp run
#include <compare>
#include <iostream>

class Money {
  public:
    constexpr explicit Money(long rupiah) : rupiah_(rupiah) {}
    Money operator+(Money other) const {
        return Money(rupiah_ + other.rupiah_);
    }
    auto operator<=>(const Money &) const = default;
    friend std::ostream &operator<<(std::ostream &out, Money m) {
        return out << "Rp" << m.rupiah_;
    }

  private:
    long rupiah_;
};

enum class Size { Small, Medium, Large };

Money price(Size s) {
    switch (s) {
        case Size::Small: return Money(15000);
        case Size::Medium: return Money(20000);
        case Size::Large: return Money(26000);
    }
    return Money(0);
}

int main() {
    Money total = price(Size::Medium) + price(Size::Large);
    std::cout << total << '\n';
    std::cout << std::boolalpha << (price(Size::Small) < price(Size::Medium)) << ' '
              << (total == Money(46000)) << '\n';
}
```
```output
Rp46000
true true
```

`friend` membuat `operator<<` yang bukan member bisa membaca `rupiah_`. Karena `Money` adalah tipe tersendiri, kamu tidak bisa mengirim `long` biasa di tempat yang mengharapkan uang.

## Destruktor dan RAII

**Destruktor** `~NamaClass()` berjalan otomatis ketika objek keluar dari cakupan, dalam urutan terbalik dari pembuatannya. C++ membangun pengelolaan sumber daya di atas hal ini: objek memperoleh sumber daya (memori, file, lock) di konstruktornya dan melepaskannya di destruktornya. Pola ini disebut **RAII** (Resource Acquisition Is Initialisation), dan itulah sebabnya `std::string`, `std::vector`, dan `std::ofstream` membersihkan dirinya sendiri tanpa pemanggilan `free` atau `close`.

```cpp run
#include <iostream>
#include <string>

class Timer {
  public:
    explicit Timer(std::string name) : name_(std::move(name)) {
        std::cout << "start " << name_ << '\n';
    }
    ~Timer() {
        std::cout << "stop " << name_ << '\n';
    }

  private:
    std::string name_;
};

void work() {
    Timer t("work");
    std::cout << "  working\n";
    if (true) {
        Timer inner("inner step");
        std::cout << "  inner work\n";
    } // inner is destroyed here
    std::cout << "  returning\n";
} // t is destroyed here, on every way out of the function

int main() {
    Timer total("main");
    work();
    std::cout << "main ends\n";
}
```
```output
start main
start work
  working
start inner step
  inner work
stop inner step
  returning
stop work
main ends
stop main
```

<!-- quiz -->
1. Siapa yang bisa mengakses member `private`?
   - [x] Hanya method milik class itu (dan friend-nya)
   - [ ] Semua orang
   - [ ] Hanya main
   > Member struct publik secara bawaan.
2. Mengapa menandai method dengan `const`?
   - [x] Ia berjanji tidak mengubah objek dan bisa dipakai pada objek const
   - [ ] Lebih cepat
   - [ ] Menjadikannya static
   > Getter biasanya const.
3. Apa yang kamu dapat dari `auto operator<=>(const T&) const = default;`?
   - [x] Semua perbandingan, member demi member
   - [ ] Konstruktor salinan
   - [ ] Pencetakan
   > Operator spaceship C++20.
4. Apa itu RAII?
   - [x] Memperoleh sumber daya di konstruktor dan melepaskannya di destruktor
   - [ ] Algoritma pengurutan
   - [ ] Sejenis pointer
   > Pembersihan terjadi di setiap jalan keluar dari cakupan.
<!-- /quiz -->
