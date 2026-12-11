---
title: Ujian: Class, struct, dan objek
---

<!-- quiz -->
1. Apa itu member initializer list?
   - [x] `: a_(x), b_(y)` setelah signature konstruktor, untuk menginisialisasi member
   - [ ] Daftar method
   - [ ] Sebuah vector
   > Member diinisialisasi sebelum badan konstruktor berjalan.
2. Mengapa member data dibuat privat?
   - [x] Agar hanya method class itu yang bisa mengubahnya dan menjaga aturannya
   - [ ] Demi kecepatan
   - [ ] Diwajibkan
   > Enkapsulasi melindungi invarian.
3. Kapan destruktor berjalan untuk objek lokal?
   - [x] Ketika keluar dari cakupan
   - [ ] Saat program mulai
   - [ ] Hanya jika dipanggil
   > Inilah yang diandalkan RAII.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Tulis `class Account` dengan pemilik dan saldo yang privat, konstruktor yang menerima pemilik, `void deposit(long)`, `bool withdraw(long)` (mengembalikan false dan tidak mengubah apa pun ketika dana kurang), serta getter const. Baris pertama masukan adalah pemiliknya; setiap baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.

```cpp starter
#include <iostream>
#include <string>

class Account {
  public:
    // tulis kodemu di sini
};

int main() {
    std::string owner;
    std::cin >> owner;
    std::cout << owner << ": 0\n";
}
```

```cpp solution
#include <iostream>
#include <string>
#include <utility>

class Account {
  public:
    explicit Account(std::string owner) : owner_(std::move(owner)) {}

    void deposit(long amount) {
        balance_ += amount;
    }

    bool withdraw(long amount) {
        if (amount > balance_) {
            return false;
        }
        balance_ -= amount;
        return true;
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
    std::string owner;
    std::cin >> owner;
    Account acc(owner);
    std::string cmd;
    long n;
    while (std::cin >> cmd >> n) {
        bool ok = true;
        if (cmd == "deposit") {
            acc.deposit(n);
        } else {
            ok = acc.withdraw(n);
        }
        if (ok) {
            std::cout << "ok " << acc.balance() << '\n';
        } else {
            std::cout << "error: insufficient funds (" << acc.balance() << ")\n";
        }
    }
    std::cout << acc.owner() << ": " << acc.balance() << '\n';
}
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Teori.** Member privat berarti saldo hanya bisa berubah lewat `deposit` dan `withdraw`, sehingga aturan "tidak pernah negatif" tidak bisa dilewati. Getter bersifat `const` karena hanya membaca. Member initializer list mengatur `owner_` sebelum badan konstruktor, dan `balance_ = 0` memberi nilai bawaan di dalam class itu sendiri.

**Praktik.** `std::string` langsung dibandingkan dengan `==`.
<!-- /task -->

<!-- task -->
## Tipe uang

Tulis class `Money` yang menyimpan rupiah sebagai `long`, dengan `operator+`, `operator*` dengan integer, `operator<=>` bawaan, dan `operator<<` yang mencetak `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris masukan berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah>` dan `max <baris terbesar>`.

```cpp starter
#include <compare>
#include <iostream>
#include <string>

class Money {
  public:
    explicit Money(long rupiah = 0) : rupiah_(rupiah) {}
    // tulis kodemu di sini

  private:
    long rupiah_;
};

int main() {
    long price, qty;
    while (std::cin >> price >> qty) {
        std::cout << price * qty << '\n';
    }
}
```

```cpp solution
#include <compare>
#include <iostream>
#include <string>

class Money {
  public:
    explicit Money(long rupiah = 0) : rupiah_(rupiah) {}

    Money operator+(Money other) const {
        return Money(rupiah_ + other.rupiah_);
    }
    Money operator*(long n) const {
        return Money(rupiah_ * n);
    }
    auto operator<=>(const Money &) const = default;

    friend std::ostream &operator<<(std::ostream &out, Money m) {
        std::string digits = std::to_string(m.rupiah_), grouped;
        for (std::size_t i = 0; i < digits.size(); ++i) {
            if (i > 0 && (digits.size() - i) % 3 == 0) {
                grouped += '.';
            }
            grouped += digits[i];
        }
        return out << "Rp" << grouped;
    }

  private:
    long rupiah_;
};

int main() {
    long price, qty;
    Money total, best;
    while (std::cin >> price >> qty) {
        Money line = Money(price) * qty;
        std::cout << qty << " x " << Money(price) << " = " << line << '\n';
        total = total + line;
        if (best < line) {
            best = line;
        }
    }
    std::cout << "total " << total << '\n' << "max " << best << '\n';
}
```

```tests
in:
12500 3
5000 2
out:
3 x Rp12.500 = Rp37.500
2 x Rp5.000 = Rp10.000
total Rp47.500
max Rp37.500
---
in:
1250000 1
out:
1 x Rp1.250.000 = Rp1.250.000
total Rp1.250.000
max Rp1.250.000
---
in:
999 1
1 1000
out:
1 x Rp999 = Rp999
1000 x Rp1 = Rp1.000
total Rp1.999
max Rp1.000
```

<!-- explain -->
**Teori.** Operator membuat tipe nilai kecil terbaca alami: `Money(price) * qty`, `total + line`, `best < line`. `operator<=>` bawaan membandingkan berdasarkan satu-satunya member. `operator<<` adalah `friend` agar bisa membaca jumlah yang privat, dan ia mengembalikan stream agar pemanggilan bisa dirangkai.

**Praktik.** Menyisipkan `.` setiap kali jumlah digit yang tersisa merupakan kelipatan tiga mengelompokkan ribuan.
<!-- /task -->
