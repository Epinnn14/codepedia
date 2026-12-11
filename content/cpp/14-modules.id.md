---
title: Modul dan paket
level: intermediate
minutes: 25
summary: File header dan source, deklarasi dan definisi, #pragma once, namespace, internal linkage dengan namespace anonim, variabel inline, modul C++20, dan membangun dengan CMake.
---

## Header, source, dan namespace

Seperti C, pustaka C++ biasanya berupa header (`money.hpp`) berisi deklarasi dan file source (`money.cpp`) berisi definisi; `#pragma once` mencegah header di-include dua kali. C++ menambahkan **namespace**, yang mengelompokkan nama sehingga dua pustaka bisa sama-sama punya fungsi `format`: `money::format` dan `report::format`. Kode di dalam **namespace anonim** (atau yang ditandai `static`) bersifat privat bagi file source-nya.

```cpp
// money.hpp
#pragma once
#include <string>

namespace money {
std::string rupiah(long amount);
inline constexpr long MAX_TRANSFER = 50'000'000; // one definition shared by every file
}

// money.cpp
#include "money.hpp"
namespace {                    // private to money.cpp
std::string group(std::string digits) { … }
}
std::string money::rupiah(long amount) { … }

// main.cpp
#include "money.hpp"
int main() { std::cout << money::rupiah(1250000); }
```

```text
# CMakeLists.txt
cmake_minimum_required(VERSION 3.20)
project(shop CXX)
set(CMAKE_CXX_STANDARD 20)
add_executable(shop main.cpp money.cpp)

$ cmake -B build && cmake --build build && ./build/shop
```

**CMake** adalah alat build yang paling umum: ia mendaftar file source dan pengaturannya sekali lalu membuat file build untuk compiler apa pun. Package manager seperti vcpkg dan Conan mengunduh pustaka. C++20 juga memperkenalkan **modul** (`export module money;` / `import money;`), yang menggantikan header dengan interface terkompilasi dan mempercepat build; dukungan compiler dan perkakasnya masih menyusul, jadi header tetap menjadi kebiasaan.

Runner di halaman ini mengompilasi satu file, jadi contohnya menyatukan bagian-bagian modul tetapi memakai namespace dan namespace anonim seperti pustaka sungguhan.

```cpp run
#include <iostream>
#include <string>

namespace money {
inline constexpr char SEPARATOR = '.';
std::string rupiah(long amount); // the public API
} // namespace money

namespace { // private helpers
std::string group(const std::string &digits) {
    std::string out;
    for (std::size_t i = 0; i < digits.size(); ++i) {
        if (i > 0 && (digits.size() - i) % 3 == 0) {
            out += money::SEPARATOR;
        }
        out += digits[i];
    }
    return out;
}
} // namespace

std::string money::rupiah(long amount) {
    std::string sign = amount < 0 ? "-" : "";
    return sign + "Rp" + group(std::to_string(amount < 0 ? -amount : amount));
}

namespace report {
std::string rupiah(long amount) { // same name, different namespace
    return "IDR " + std::to_string(amount);
}
} // namespace report

int main() {
    for (long a : {0L, 999L, 1250000L, -38500L}) {
        std::cout << money::rupiah(a) << " | " << report::rupiah(a) << '\n';
    }
    using money::rupiah; // bring one name into scope
    std::cout << rupiah(1000) << '\n';
}
```
```output
Rp0 | IDR 0
Rp999 | IDR 999
Rp1.250.000 | IDR 1250000
-Rp38.500 | IDR -38500
Rp1.000
```

`using money::rupiah;` mengimpor satu nama. Hindari `using namespace std;` di header: ia menuangkan setiap nama standar ke setiap file yang meng-include-nya, yang mengundang bentrokan nama.

<!-- quiz -->
1. Masalah apa yang diselesaikan namespace?
   - [x] Dua pustaka memakai nama yang sama
   - [ ] Build yang lambat
   - [ ] Kebocoran memori
   > money::rupiah dan report::rupiah bisa berdampingan.
2. Apa yang dilakukan namespace anonim?
   - [x] Membuat isinya privat bagi file source
   - [ ] Menjadikannya global
   - [ ] Tidak ada
   > Efeknya sama dengan static untuk fungsi.
3. Mengapa menghindari `using namespace std;` di header?
   - [x] Ia membocorkan setiap nama std ke semua file yang meng-include-nya
   - [ ] Lebih lambat
   - [ ] Tidak sah
   > Bentrokan nama menjadi mungkin.
4. Apa yang dilakukan CMake?
   - [x] Mendeskripsikan build sekali dan membuat file build untuk banyak compiler
   - [ ] Ia sebuah compiler
   - [ ] Ia memformat kode
   > add_executable mendaftar source-nya.
<!-- /quiz -->
