---
title: Ujian: Variabel, nilai, dan tipe
---

<!-- quiz -->
1. Apa yang dilakukan `int n{3.9};`?
   - [ ] Menyimpan 3
   - [x] Gagal dikompilasi: narrowing
   - [ ] Menyimpan 4
   > `int n = 3.9;` akan diam-diam menyimpan 3.
2. Apa tipe `auto x = 2.5;`?
   - [ ] float
   - [x] double
   - [ ] int
   > Literal desimal bertipe double.
3. Nilai mana yang harus diketahui saat kompilasi?
   - [x] `constexpr int N = 10;`
   - [ ] `const int n = read();`
   - [ ] `int n = 10;`
   > const hanya melarang perubahan.
<!-- /quiz -->

<!-- task -->
## Total belanja

Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah) dan `total <s + t>`. Subtotal bisa melebihi 4 miliar.

```cpp starter
#include <cstdint>
#include <iostream>

int main() {
    std::int64_t price, qty;
    std::cin >> price >> qty;
    // tulis kodemu di sini
    std::cout << price << ' ' << qty << '\n';
}
```

```cpp solution
#include <cstdint>
#include <iostream>

int main() {
    std::int64_t price, qty;
    std::cin >> price >> qty;
    const std::int64_t subtotal = price * qty;
    const std::int64_t tax = subtotal * 11 / 100;
    std::cout << "subtotal " << subtotal << '\n'
              << "tax " << tax << '\n'
              << "total " << subtotal + tax << '\n';
}
```

```tests
in:
12500
3
out:
subtotal 37500
tax 4125
total 41625
---
in:
999
1
out:
subtotal 999
tax 109
total 1108
---
in:
3000000000
4
out:
subtotal 12000000000
tax 1320000000
total 13320000000
```

<!-- explain -->
**Teori.** `int` berukuran 32 bit (sampai sekitar 2,1 miliar), jadi 12 miliar butuh `std::int64_t` dari `<cstdint>`, yang ukurannya sama di setiap platform. Pembagian bilangan bulat memotong, jadi `* 11 / 100` membulatkan ke bawah; mengalikan dulu menjaga ketelitian.

**Praktik.** `const` pada nilai yang dihitung menyatakan nilai itu tidak diubah kemudian.
<!-- /task -->

<!-- task -->
## Tukar dan jelaskan

Baca dua bilangan bulat `a` dan `b` (bisa negatif). Tukar keduanya dengan `std::swap` lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata-rata>` dengan rata-rata satu angka desimal.

```cpp starter
#include <format>
#include <iostream>
#include <utility>

int main() {
    int a, b;
    std::cin >> a >> b;
    // tulis kodemu di sini
    std::cout << a << ' ' << b << '\n';
}
```

```cpp solution
#include <format>
#include <iostream>
#include <utility>

int main() {
    int a, b;
    std::cin >> a >> b;
    std::swap(a, b);
    std::cout << std::format("a={} b={}\n", a, b);
    std::cout << std::format("sum={} average={:.1f}\n", a + b, (a + b) / 2.0);
}
```

```tests
in:
3
8
out:
a=8 b=3
sum=11 average=5.5
---
in:
-4
10
out:
a=10 b=-4
sum=6 average=3.0
---
in:
7
-7
out:
a=-7 b=7
sum=0 average=0.0
```

<!-- explain -->
**Teori.** `std::swap` dari `<utility>` menukar dua variabel (menerima keduanya by reference). Membagi dengan `2.0` membuat pembagian terjadi dalam `double`; `(a + b) / 2` akan memotong 5,5 menjadi 5.

**Praktik.** `{:.1f}` di `std::format` mencetak tepat satu desimal.
<!-- /task -->
