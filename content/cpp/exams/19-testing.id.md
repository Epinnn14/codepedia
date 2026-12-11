---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Mengapa fungsi bantu tes mencetak nilai sebenarnya dan nilai yang diharapkan?
   - [x] Agar kamu bisa tahu apakah kodenya atau tesnya yang salah
   - [ ] Demi kecepatan
   - [ ] Diwajibkan
   > EXPECT_EQ melakukan hal yang sama.
2. Kapan `static_assert(f(3) == 9)` dievaluasi?
   - [x] Saat kompilasi, f harus constexpr
   - [ ] Saat berjalan
   - [ ] Tidak pernah
   > Kegagalan menghentikan kompilasi.
3. Apa yang dicatat `std::source_location::current()` yang dipakai sebagai argumen bawaan?
   - [x] Dari mana fungsinya dipanggil
   - [ ] Waktu sekarang
   - [ ] Hanya nama fungsi
   > __LINE__ tanpa macro.
<!-- /quiz -->

<!-- task -->
## Perbaiki pembagi tagihan

`split_bill(total, people)` seharusnya mengembalikan `std::optional<std::vector<long>>`: bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak sehingga jumlah bagian sama dengan total, atau `std::nullopt` untuk 0 orang. Starter berisi versi bermasalah dan runner tes yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki fungsinya agar semua tes lulus. Lalu, untuk setiap baris masukan `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris runner harus tetap pertama.

```cpp starter
#include <iostream>
#include <optional>
#include <vector>

std::optional<std::vector<long>> split_bill(long total, int people) {
    // tulis kodemu di sini
    return std::vector<long>(people, total / people);
}

int run_tests() {
    int passed = 0;
    passed += split_bill(100, 4) == std::optional(std::vector<long>{25, 25, 25, 25});
    passed += split_bill(10, 3) == std::optional(std::vector<long>{4, 3, 3});
    passed += split_bill(5, 0) == std::nullopt;
    return passed;
}

int main() {
    std::cout << "tests " << run_tests() << "/3\n";
}
```

```cpp solution
#include <iostream>
#include <optional>
#include <vector>

std::optional<std::vector<long>> split_bill(long total, int people) {
    if (people <= 0) {
        return std::nullopt;
    }
    std::vector<long> shares(people, total / people);
    for (long i = 0; i < total % people; ++i) {
        ++shares[i];
    }
    return shares;
}

int run_tests() {
    int passed = 0;
    passed += split_bill(100, 4) == std::optional(std::vector<long>{25, 25, 25, 25});
    passed += split_bill(10, 3) == std::optional(std::vector<long>{4, 3, 3});
    passed += split_bill(5, 0) == std::nullopt;
    return passed;
}

int main() {
    std::cout << "tests " << run_tests() << "/3\n";
    long total;
    int people;
    while (std::cin >> total >> people) {
        if (auto shares = split_bill(total, people)) {
            for (std::size_t i = 0; i < shares->size(); ++i) {
                std::cout << (i ? " " : "") << (*shares)[i];
            }
            std::cout << '\n';
        } else {
            std::cout << "error: no people\n";
        }
    }
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Teori.** Versi yang bermasalah hanya membagi, sehingga 10 / 3 memberi tiga bagian bernilai 3 dan satu rupiah hilang; dengan 0 orang ia membagi dengan nol, yang merupakan undefined behaviour (di sini menghentikan starter-nya). Tes-tesnya mengodekan kedua aturan, dan `std::optional` mengubah "tidak ada orang" menjadi nilai yang wajib diperiksa pemanggil. Menambahkan 1 ke `total % people` bagian pertama memperbaiki jumlahnya.

**Praktik.** `std::optional` dan `std::vector` sama-sama mendukung `==`, sehingga seluruh hasil yang diharapkan bisa dibandingkan dalam satu ekspresi.
<!-- /task -->

<!-- task -->
## Fungsi bantu pemeriksa

Tulis template fungsi `check(name, got, want)` yang mencetak `ok <nama>` ketika nilainya sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan memperbarui penghitung lulus dan gagal. Setiap baris masukan berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` dengan bilangan bulat (yang pertama boleh negatif). Evaluasi ekspresinya, panggil `check`, dan akhiri dengan `<lulus> passed, <gagal> failed`.

```cpp starter
#include <cstdint>
#include <iostream>
#include <string>

int passed = 0, failed = 0;

// tulis kodemu di sini

int main() {
    std::string name;
    std::int64_t a, b, want;
    char op;
    while (std::cin >> name >> a >> op >> b >> want) {
        std::cout << name << '\n';
    }
}
```

```cpp solution
#include <cstdint>
#include <iostream>
#include <string>

int passed = 0, failed = 0;

template <typename T>
void check(const std::string &name, const T &got, const T &want) {
    if (got == want) {
        ++passed;
        std::cout << "ok " << name << '\n';
    } else {
        ++failed;
        std::cout << "FAIL " << name << ": got " << got << ", want " << want << '\n';
    }
}

std::int64_t eval(std::int64_t a, char op, std::int64_t b) {
    switch (op) {
        case '+': return a + b;
        case '-': return a - b;
        default: return a * b;
    }
}

int main() {
    std::string name;
    std::int64_t a, b, want;
    char op;
    while (std::cin >> name >> a >> op >> b >> want) {
        check(name, eval(a, op, b), want);
    }
    std::cout << passed << " passed, " << failed << " failed\n";
}
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Teori.** Template membuat satu `check` bisa membandingkan tipe apa pun dengan `==` dan `<<`, bentuk yang sama dengan `EXPECT_EQ` di GoogleTest. Ia melaporkan kedua nilai saat gagal dan menghitung hasil alih-alih berhenti, sehingga setiap tes berjalan. `>>` membaca `10-15` sebagai 10, `-`, 15 karena setiap pengambilan berhenti di tempat tipenya berakhir.

**Praktik.** `std::int64_t` menampung 10¹⁰, yang membuat `int` 32-bit overflow.
<!-- /task -->
