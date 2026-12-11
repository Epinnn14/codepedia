---
title: Variabel, nilai, dan tipe
level: beginner
minutes: 20
summary: Mendeklarasikan variabel, int, double, char, bool, dan std::string, auto, inisialisasi kurung kurawal dan narrowing, const dan constexpr, ukuran, serta static_cast.
---

## Mendeklarasikan variabel

Variabel punya tipe dan nama: `int count = 3;`. Tipe yang umum: `int` (bilangan bulat), `double` (desimal), `char` (satu karakter), `bool` (`true`/`false`), dan `std::string` (teks, dari `<string>`). `auto` membiarkan compiler menyimpulkan tipe dari nilai awalnya; variabelnya tetap punya satu tipe yang tetap. Variabel lokal bertipe bawaan **tidak** diinisialisasi otomatis, jadi selalu beri nilai.

**Inisialisasi kurung kurawal** `int n{3};` bekerja untuk setiap tipe dan menolak konversi **narrowing** yang kehilangan informasi, seperti memasukkan `2.7` ke `int`.

```cpp run
#include <iostream>
#include <string>

int main() {
    int count = 3;
    count += 1;
    double price{12500.5};
    char grade = 'A';
    bool paid = true;
    std::string name = "Sari";
    auto city = std::string("Bandung"); // auto: std::string
    auto items = 4;                     // auto: int
    std::cout << count << ' ' << price << ' ' << grade << ' ' << paid << ' ' << name << ' ' << city
              << ' ' << items << '\n';
    std::cout << std::boolalpha << paid << ' ' << name.size() << '\n';
}
```
```output
4 12500.5 A 1 Sari Bandung 4
true 4
```

`bool` tercetak sebagai `1` kecuali kamu mengirim `std::boolalpha` ke stream. `name.size()` menanyakan panjang string itu: `std::string` adalah class yang punya method, tidak seperti array karakter di C.

```cpp run
#include <iostream>

int main() {
    int whole{2.7}; // narrowing: rejected by brace initialisation
    std::cout << whole << '\n';
}
```
```output
main.cpp:4:15: error: type 'double' cannot be narrowed to 'int' in initializer list [-Wc++11-narrowing]
    4 |     int whole{2.7}; // narrowing: rejected by brace initialisation
      |               ^~~
main.cpp:4:15: note: insert an explicit cast to silence this issue
    4 |     int whole{2.7}; // narrowing: rejected by brace initialisation
      |               ^~~
      |               static_cast<int>( )
main.cpp:4:15: warning: implicit conversion from 'double' to 'int' changes value from 2.7 to 2 [-Wliteral-conversion]
    4 |     int whole{2.7}; // narrowing: rejected by brace initialisation
      |              ~^~~
1 warning and 1 error generated.
```

Dengan `int whole = 2.7;` pecahannya akan dibuang diam-diam; kurung kurawal mengubahnya menjadi error kompilasi.

## Konstanta dan ukuran

`const` membuat variabel hanya-baca. `constexpr` lebih jauh lagi: nilainya harus diketahui saat kompilasi, sehingga bisa menentukan ukuran array dan dipakai di ekspresi konstan lain. `sizeof` memberi ukuran dalam byte; `<cstdint>` menawarkan ukuran pasti seperti `std::int64_t`, dan `std::numeric_limits<T>` melaporkan rentang sebuah tipe.

## Konversi

Mencampur tipe mengonversi diam-diam (`int` yang bertemu `double` menjadi `double`). Tulis konversi yang kamu maksud dengan `static_cast<T>(nilai)`: mudah dicari dan menolak konversi tak berkaitan yang masih diizinkan cast gaya C.

```cpp run
#include <cstdint>
#include <iostream>
#include <limits>

constexpr double TAX_RATE = 0.11;
constexpr int DAYS = 7;

int main() {
    const int max_users = 100;
    int week[DAYS] = {}; // constexpr can size an array
    std::cout << max_users << ' ' << TAX_RATE << ' ' << sizeof week / sizeof week[0] << '\n';
    std::cout << sizeof(int) << ' ' << sizeof(long long) << ' ' << sizeof(double) << '\n';
    std::cout << std::numeric_limits<int>::max() << '\n';
    std::int64_t population = 8'100'000'000; // ' separates digits
    std::cout << population << '\n';

    int total = 7, people = 2;
    std::cout << total / people << ' ' << static_cast<double>(total) / people << '\n';
    std::cout << static_cast<int>(9.99) << ' ' << static_cast<char>(65) << '\n';
}
```
```output
100 0.11 7
4 8 8
2147483647
8100000000
3 3.5
9 A
```

`7 / 2` bernilai `3` karena kedua operannya `int`; meng-cast salah satunya ke `double` memberi `3.5`. Pemisah digit (`8'100'000'000`) membuat angka panjang mudah dibaca.

<!-- quiz -->
1. Menjadi apa x pada `auto x = 4;`?
   - [x] Sebuah int
   - [ ] Tipe apa saja, bisa diubah nanti
   - [ ] Sebuah string
   > Tipenya tetap setelah disimpulkan.
2. Mengapa `int n{2.7};` gagal dikompilasi?
   - [x] Kurung kurawal menolak konversi narrowing
   - [ ] 2.7 terlalu besar
   - [ ] Kurung kurawal hanya untuk array
   > = akan membuang pecahan diam-diam.
3. Apa beda `const` dan `constexpr`?
   - [x] constexpr harus diketahui saat kompilasi
   - [ ] Tidak ada
   - [ ] const lebih cepat
   > constexpr bisa menentukan ukuran array.
4. Cast mana yang sebaiknya dipakai untuk mengubah int menjadi double secara eksplisit?
   - [x] `static_cast<double>(n)`
   - [ ] Hanya `(double)n`
   - [ ] `reinterpret_cast`
   > Ia diperiksa dan mudah dicari.
<!-- /quiz -->
