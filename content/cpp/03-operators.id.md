---
title: Operator dan ekspresi
level: beginner
minutes: 20
summary: Aritmetika dan pembagian bilangan bulat, %, increment dan assignment gabungan, perbandingan dan logika dengan short-circuit, operator bitwise, overflow, dan <cmath>.
---

## Aritmetika

`+ - * /` mengikuti prioritas yang biasa; membagi dua bilangan bulat memotong ke arah nol, dan `%` memberi sisa bagi dengan tanda operan kirinya. `x += 5` memperbarui di tempat dan `++x` menambah satu. `<cmath>` menyediakan `std::pow`, `std::sqrt`, `std::round`, `std::abs`, dan kawan-kawannya untuk `double`.

```cpp run
#include <cmath>
#include <format>
#include <iostream>

int main() {
    std::cout << 17 + 5 << ' ' << 17 - 5 << ' ' << 17 * 5 << ' ' << 17 / 5 << ' ' << 17 % 5 << '\n';
    std::cout << -7 / 2 << ' ' << -7 % 2 << ' ' << 17 / 5.0 << '\n';
    std::cout << std::pow(2, 10) << ' ' << std::sqrt(81.0) << ' ' << std::round(2.5) << ' '
              << std::abs(-4) << '\n';
    int stock = 10;
    stock -= 3;
    stock *= 2;
    ++stock;
    std::cout << stock << '\n';
    int seconds = 3725;
    std::cout << std::format("{}:{:02}:{:02}\n", seconds / 3600, seconds % 3600 / 60, seconds % 60);
}
```
```output
22 12 85 3 2
-3 -1 3.4
1024 9 3 4
15
1:02:05
```

`std::round(2.5)` membulatkan setengah menjauhi nol, menghasilkan 3. `{:02}` di `std::format` mengisi nol sampai dua digit.

## Perbandingan dan logika

Perbandingan menghasilkan `bool`. `&&`, `||`, dan `!` menggabungkannya dan melakukan **short-circuit**: sisi kanan `a && b` tidak dievaluasi ketika `a` salah, sehingga penjaga seperti `n != 0 && total / n > 10` aman. C++20 menambahkan perbandingan tiga arah `<=>` (pelajaran 11).

```cpp run
#include <iostream>
#include <string>

int main() {
    int age = 20, n = 0, total = 50;
    std::cout << std::boolalpha;
    std::cout << (age >= 18) << ' ' << (age == 21) << ' ' << (age != 21) << '\n';
    std::cout << (age > 18 && age < 30) << ' ' << (age < 13 || age > 60) << ' ' << !(age > 18)
              << '\n';
    if (n != 0 && total / n > 10) {
        std::cout << "high average\n";
    } else {
        std::cout << "no average\n";
    }
    std::string a = "apple", b = "banana";
    std::cout << (a < b) << ' ' << (a == "apple") << '\n'; // strings compare by content
}
```
```output
true false true
true false false
no average
true true
```

Berbeda dengan string C, `std::string` dibandingkan berdasarkan isinya dengan `==` dan `<`.

## Bit dan overflow

`& | ^ ~ << >>` bekerja pada bit-bit individual, berguna untuk flag. Tipe unsigned berputar saat overflow; overflow bertanda adalah undefined behaviour, jadi periksa sebelum menghitung ketika nilainya bisa membesar. `std::numeric_limits<int>::max()` memberi tahu batasnya.

```cpp run
#include <cstdint>
#include <iostream>
#include <limits>

enum Permission : unsigned { READ = 1, WRITE = 2, EXEC = 4 };

int main() {
    unsigned perms = READ | WRITE;
    std::cout << perms << ' ' << ((perms & WRITE) != 0) << ' ' << ((perms & EXEC) != 0) << '\n';
    perms &= ~WRITE;
    std::cout << perms << ' ' << (1 << 10) << ' ' << (0x2A ^ 0xFF) << '\n';

    std::uint8_t level = 255;
    ++level;
    std::cout << "wrapped to " << static_cast<int>(level) << '\n';

    int big = std::numeric_limits<int>::max() - 5, step = 10;
    if (big > std::numeric_limits<int>::max() - step) {
        std::cout << "adding " << step << " would overflow\n";
    }
}
```
```output
3 1 0
1 1024 213
wrapped to 0
adding 10 would overflow
```

`std::uint8_t` adalah tipe karakter, jadi `static_cast<int>` dibutuhkan untuk mencetaknya sebagai angka.

<!-- quiz -->
1. Berapa `17 / 5` di C++?
   - [ ] 3.4
   - [x] 3
   - [ ] 4
   > Kedua operan int.
2. Mengapa `n != 0 && total / n > 10` aman untuk n = 0?
   - [x] && melakukan short-circuit
   - [ ] Pembagian dengan nol mengembalikan 0
   - [ ] Tidak aman
   > Pembagiannya tidak pernah berjalan.
3. Bagaimana `std::string` dibandingkan dengan `==`?
   - [x] Berdasarkan isi
   - [ ] Berdasarkan alamat
   - [ ] Tidak bisa
   > Tidak seperti array char di C.
4. Apakah overflow integer bertanda terdefinisi?
   - [ ] Ya, berputar
   - [x] Tidak, itu undefined behaviour
   - [ ] Melempar exception
   > Unsigned berputar.
<!-- /quiz -->
