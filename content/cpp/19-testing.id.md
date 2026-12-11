---
title: Testing dan debugging
level: advanced
minutes: 25
summary: Unit test dengan framework seperti GoogleTest atau Catch2, fungsi bantu tes kecil dengan template dan std::source_location, static_assert untuk pemeriksaan saat kompilasi, sanitizer, dan output debugging.
---

## Framework tes

Proyek C++ menguji dengan pustaka: **GoogleTest** dan **Catch2** paling umum, dan `ctest` dari CMake menjalankannya. Sebuah tes memanggil kode dengan input yang diketahui lalu memeriksa hasilnya dengan macro seperti `EXPECT_EQ(hasil, harapan)`, yang mencetak kedua nilai serta barisnya saat gagal. Simpan logika di fungsi yang menerima input dan mengembalikan output agar mudah diuji.

```cpp
#include <gtest/gtest.h>
#include "discount.hpp"

TEST(Discount, TenPercent) {
    EXPECT_EQ(discount(50000, 10), 45000);
}

TEST(Discount, ZeroPercentKeepsPrice) {
    EXPECT_EQ(discount(1000, 0), 1000);
}
```

## Fungsi bantu tes kecil

Runner di sini tidak punya framework, tetapi gagasan intinya muat dalam beberapa baris: template fungsi membandingkan dua nilai apa pun yang bisa dibandingkan, dan `std::source_location` (C++20) melaporkan file dan baris pemanggil tanpa macro.

```cpp run
#include <iostream>
#include <source_location>
#include <string>

int tests_run = 0, tests_failed = 0;

template <typename A, typename B>
void check_eq(const A &got, const B &want,
              std::source_location where = std::source_location::current()) {
    ++tests_run;
    if (!(got == want)) {
        ++tests_failed;
        std::cout << "FAIL line " << where.line() << ": got " << got << ", want " << want << '\n';
    }
}

long discount(long price, int percent) {
    return price - price * percent / 100;
}

std::string initials(const std::string &name) {
    std::string out;
    bool start = true;
    for (char c : name) {
        if (c == ' ') {
            start = true;
        } else if (start) {
            out += c;
            out += '.';
            start = false;
        }
    }
    return out;
}

int main() {
    check_eq(discount(50000, 10), 45000);
    check_eq(discount(999, 50), 499);
    check_eq(initials("budi santoso"), "B.S.");
    check_eq(initials("Ana"), "A.");
    std::cout << tests_run << " run, " << tests_failed << " failed\n";
    return tests_failed != 0;
}
```
```output
FAIL line 38: got 500, want 499
FAIL line 39: got b.s., want B.S.
4 run, 2 failed
```

Kegagalan pertama ada di harapannya: `discount(999, 50)` membulatkan potongannya ke bawah, jadi harganya 500. Yang kedua ada di kodenya: `initials` menyalin huruf pertama apa adanya, sementara tesnya mengharapkan huruf kapital. Tes yang gagal berarti kodenya atau tesnya yang salah, dan mencetak kedua nilai menunjukkan yang mana.

## Pemeriksaan saat kompilasi dan perkakas

- `static_assert(kondisi)` memeriksa fakta saat kompilasi, termasuk hasil fungsi `constexpr`, sehingga sebagian tes tidak memakan biaya saat berjalan.
- Kompilasi dengan `-Wall -Wextra` dan perlakukan warning sebagai error.
- Di desktop, `-fsanitize=address,undefined` melaporkan akses di luar batas, use-after-free, kebocoran, dan overflow bertanda beserta stack trace; debugger (`gdb`, `lldb`, atau yang ada di IDE-mu) berhenti di titik kegagalan.

```cpp run
#include <iostream>

constexpr long long factorial(int n) {
    return n <= 1 ? 1 : n * factorial(n - 1);
}

constexpr bool is_leap(int year) {
    return (year % 4 == 0 && year % 100 != 0) || year % 400 == 0;
}

static_assert(factorial(5) == 120);
static_assert(is_leap(2024) && !is_leap(1900) && is_leap(2000));

#define TRACE(x) (std::cerr << "[line " << __LINE__ << "] " #x " = " << (x) << '\n')

int main() {
    int total = 0;
    for (int year = 2023; year <= 2026; ++year) {
        TRACE(is_leap(year));
        total += is_leap(year) ? 366 : 365;
    }
    std::cout << "days " << total << ", 20! = " << factorial(20) << '\n';
}
```
```output
days 1461, 20! = 2432902008176640000
[line 19] is_leap(year) = 0
[line 19] is_leap(year) = 1
[line 19] is_leap(year) = 0
[line 19] is_leap(year) = 0
```

Baris `static_assert` sudah diperiksa compiler; jika `is_leap` punya bug, programnya tidak akan terkompilasi. Baris trace masuk ke `std::cerr`, yang muncul setelah output biasa di sini.

<!-- quiz -->
1. Pustaka mana yang umum dipakai untuk unit test C++?
   - [x] GoogleTest dan Catch2
   - [ ] <iostream>
   - [ ] Hanya CMake
   > ctest menjalankannya.
2. Apa yang diberikan `std::source_location::current()` sebagai argumen bawaan?
   - [x] File dan baris pemanggil
   - [ ] Waktu sekarang
   - [ ] Baris fungsinya sendiri
   > Cara tanpa macro untuk melaporkan di mana pemeriksaan gagal.
3. Kapan `static_assert(factorial(5) == 120)` diperiksa?
   - [x] Saat kompilasi
   - [ ] Saat berjalan
   - [ ] Tidak pernah
   > factorial harus constexpr.
4. Apa yang ditemukan `-fsanitize=address`?
   - [x] Akses di luar batas, use-after-free, dan kebocoran
   - [ ] Masalah gaya
   - [ ] Kode yang lambat
   > Beserta stack trace.
<!-- /quiz -->
