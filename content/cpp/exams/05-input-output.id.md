---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Apa yang dibaca `std::cin >> word` ke dalam std::string?
   - [x] Satu kata yang dipisahkan whitespace
   - [ ] Satu baris penuh
   - [ ] Satu karakter
   > Pakai std::getline untuk baris penuh.
2. Setelah `std::cin >> n;`, mengapa `std::getline` bisa mengembalikan baris kosong?
   - [x] >> meninggalkan baris baru di stream
   - [ ] getline rusak
   - [ ] n terlalu besar
   > Lewati dengan std::ws.
3. Pengaturan iomanip mana yang tetap aktif setelah dipakai?
   - [x] `std::fixed` dan `std::setprecision`
   - [ ] `std::setw`
   - [ ] Tidak ada
   > setw hanya berlaku untuk nilai berikutnya.
<!-- /quiz -->

<!-- task -->
## Tabel struk

Setiap baris masukan berisi `nama jumlah harga`. Cetak satu baris per item: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 diikuti total keseluruhan rata kanan dalam 8.

```cpp starter
#include <format>
#include <iostream>
#include <string>

int main() {
    std::string name;
    long qty, price, grand = 0;
    while (std::cin >> name >> qty >> price) {
        grand += qty * price;
        // tulis kodemu di sini
    }
    std::cout << grand << '\n';
}
```

```cpp solution
#include <format>
#include <iostream>
#include <string>

int main() {
    std::string name;
    long qty, price, grand = 0;
    while (std::cin >> name >> qty >> price) {
        grand += qty * price;
        std::cout << std::format("{:<8}{:>3} {:>8}\n", name, qty, qty * price);
    }
    std::cout << std::string(20, '-') << '\n' << std::format("{:<12}{:>8}\n", "TOTAL", grand);
}
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Teori.** Dalam field `std::format`, `<` meratakan kiri dan `>` meratakan kanan, dan angkanya adalah lebar minimum. Lebarnya berjumlah: 8 + 3 + 1 + 8 = 20, sama dengan garis pemisah dan baris total `12 + 8`, sehingga kolom-kolomnya sejajar.

**Praktik.** `std::string(20, '-')` mengulang karakter tanpa loop.
<!-- /task -->

<!-- task -->
## Pemeriksa baris

Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` ketika bukan bilangan bulat yang bersih (tanpa spasi, boleh diawali `-`). Lalu cetak `sum <s>` dari angka-angka yang sah.

```cpp starter
#include <charconv>
#include <iostream>
#include <string>

int main() {
    std::string line;
    int n = 0;
    while (std::getline(std::cin, line)) {
        ++n;
        // tulis kodemu di sini
        std::cout << n << ": " << line << '\n';
    }
}
```

```cpp solution
#include <charconv>
#include <iostream>
#include <string>

int main() {
    std::string line;
    int n = 0;
    long sum = 0;
    while (std::getline(std::cin, line)) {
        ++n;
        if (line.empty()) {
            std::cout << n << ": empty\n";
            continue;
        }
        long value = 0;
        auto [end, error] = std::from_chars(line.data(), line.data() + line.size(), value);
        if (error == std::errc() && end == line.data() + line.size()) {
            std::cout << n << ": ok " << value << '\n';
            sum += value;
        } else {
            std::cout << n << ": bad \"" << line << "\"\n";
        }
    }
    std::cout << "sum " << sum << '\n';
}
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: bad "+7"
sum 0
```

<!-- explain -->
**Teori.** `std::from_chars` itu ketat: tidak melewati spasi, tidak menerima tanda `+`, dan melaporkan kode error sekaligus tempat ia berhenti. Mensyaratkan ia berhenti tepat di akhir baris menolak teks yang tersisa. Membaca baris utuh lebih dulu mencegah satu baris buruk memengaruhi sisanya.

**Praktik.** Structured binding membongkar hasilnya menjadi `end` dan `error`.
<!-- /task -->
