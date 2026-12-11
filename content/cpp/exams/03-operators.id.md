---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `-7 % 2` di C++?
   - [ ] 1
   - [x] -1
   - [ ] 0
   > Sisa bagi mengikuti tanda operan kiri.
2. Bagaimana `std::string` dibandingkan dengan `<`?
   - [x] Menurut abjad berdasarkan byte
   - [ ] Berdasarkan panjang
   - [ ] Berdasarkan alamat
   > Huruf kapital terurut sebelum huruf kecil.
3. Apa yang dikembalikan `std::round(2.5)`?
   - [ ] 2
   - [x] 3
   - [ ] 2.5
   > Setengah dibulatkan menjauhi nol.
<!-- /quiz -->

<!-- task -->
## Pecah waktu

Baca jumlah detik (0 atau lebih, muat di int). Cetak sebagai `H:MM:SS`, jam tanpa nol di depan, sedangkan menit dan detik dua digit.

```cpp starter
#include <format>
#include <iostream>

int main() {
    int total;
    std::cin >> total;
    // tulis kodemu di sini
    std::cout << total << '\n';
}
```

```cpp solution
#include <format>
#include <iostream>

int main() {
    int total;
    std::cin >> total;
    std::cout << std::format("{}:{:02}:{:02}\n", total / 3600, total % 3600 / 60, total % 60);
}
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Teori.** `/` pada integer memberi hasil bagi bulat dan `%` sisanya. `total % 3600 / 60` mengambil sisa setelah jam penuh lalu mengubahnya menjadi menit; `%` dan `/` punya tingkat prioritas yang sama dan dijalankan dari kiri ke kanan.

**Praktik.** `{:02}` mengisi nol sampai dua digit.
<!-- /task -->

<!-- task -->
## Penjumlahan aman

Setiap baris berisi dua angka `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` ketika jumlahnya muat di `std::uint8_t`, selain itu `a+b=overflow`.

```cpp starter
#include <cstdint>
#include <iostream>
#include <limits>

int main() {
    int a, b;
    while (std::cin >> a >> b) {
        // tulis kodemu di sini
        std::cout << a << ' ' << b << '\n';
    }
}
```

```cpp solution
#include <cstdint>
#include <iostream>
#include <limits>

int main() {
    int a, b;
    while (std::cin >> a >> b) {
        constexpr int limit = std::numeric_limits<std::uint8_t>::max();
        std::cout << a << '+' << b << '=';
        if (a > limit - b) {
            std::cout << "overflow\n";
        } else {
            int sum = a + b;
            std::cout << sum << (sum % 2 == 0 ? " even" : " odd") << '\n';
        }
    }
}
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Teori.** `std::numeric_limits<std::uint8_t>::max()` bernilai 255. Menguji `a > limit - b` menyusun ulang `a + b > limit` sehingga pengujiannya sendiri tidak bisa overflow. Membaca ke `int` alih-alih `std::uint8_t` itu penting: `>>` ke `uint8_t` membaca satu **karakter**, bukan angka.

**Praktik.** `while (std::cin >> a >> b)` berhenti di akhir input.
<!-- /task -->
