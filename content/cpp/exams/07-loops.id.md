---
title: Ujian: Loop dan perulangan
---

<!-- quiz -->
1. Apa yang dilakukan `for (auto& x : v) x *= 2;`?
   - [x] Menggandakan setiap elemen v
   - [ ] Hanya menggandakan salinannya
   - [ ] Error kompilasi
   > auto& merujuk ke setiap elemen.
2. Apa yang salah dengan menghitung mundur `for (std::size_t i = n - 1; i >= 0; --i)`?
   - [x] i >= 0 selalu benar untuk unsigned
   - [ ] Tidak ada
   - [ ] --i tidak sah
   > Pakai i > 0 dengan indeks i - 1.
3. Pernyataan mana yang melompat ke iterasi berikutnya?
   - [x] `continue`
   - [ ] `break`
   - [ ] `return`
   > break keluar dari loop.
<!-- /quiz -->

<!-- task -->
## Tabel perkalian

Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap angka rata kanan dalam 4 kolom.

```cpp starter
#include <format>
#include <iostream>

int main() {
    int n;
    std::cin >> n;
    // tulis kodemu di sini
    std::cout << n << '\n';
}
```

```cpp solution
#include <format>
#include <iostream>

int main() {
    int n;
    std::cin >> n;
    for (int row = 1; row <= n; ++row) {
        for (int col = 1; col <= n; ++col) {
            std::cout << std::format("{:>4}", row * col);
        }
        std::cout << '\n';
    }
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Teori.** Loop dalam berjalan sampai habis untuk setiap putaran loop luar, jadi badannya berjalan n × n kali. Menghitung dari 1 dengan `<=` cocok dengan angka di tabel.

**Praktik.** Baris baru ditaruh setelah loop dalam, sekali per baris.
<!-- /task -->

<!-- task -->
## Langkah Collatz

Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`. Nilainya bisa melebihi 2 miliar.

```cpp starter
#include <algorithm>
#include <cstdint>
#include <iostream>

int main() {
    std::int64_t start;
    while (std::cin >> start) {
        // tulis kodemu di sini
        std::cout << start << '\n';
    }
}
```

```cpp solution
#include <algorithm>
#include <cstdint>
#include <iostream>

int main() {
    std::int64_t start;
    while (std::cin >> start) {
        std::int64_t n = start, peak = start;
        int steps = 0;
        while (n != 1) {
            n = n % 2 == 0 ? n / 2 : 3 * n + 1;
            ++steps;
            peak = std::max(peak, n);
        }
        std::cout << start << ": " << steps << " steps, peak " << peak << '\n';
    }
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Teori.** `while` cocok ketika jumlah putaran tidak diketahui sebelumnya; kondisinya diperiksa lebih dulu, jadi 1 butuh nol langkah. `std::max` menjaga maksimum berjalan.

**Praktik.** `std::int64_t` memberi ruang untuk puncak yang besar.
<!-- /task -->
