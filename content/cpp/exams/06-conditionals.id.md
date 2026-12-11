---
title: Ujian: Kondisi dan keputusan
---

<!-- quiz -->
1. Di mana variabel yang dideklarasikan di `if (auto x = f(); x > 0)` hidup?
   - [x] Hanya di if dan else-nya
   - [ ] Di seluruh fungsi
   - [ ] Secara global
   > if dengan penginisialisasi dari C++17.
2. Bisakah `switch` dipakai pada std::string?
   - [ ] Ya
   - [x] Tidak, hanya tipe integral dan enum
   - [ ] Hanya di C++20
   > Pakai if dengan ==.
3. Apa yang dicegah `enum class`?
   - [x] Konversi diam-diam ke int dan bentrokan nama
   - [ ] Memakai switch
   - [ ] Perbandingan
   > Nilainya ditulis Tipe::Nilai.
<!-- /quiz -->

<!-- task -->
## Nilai huruf

Setiap baris berisi sebuah skor. Cetak `<baris> <huruf>` dengan 85 sampai 100 `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Skor di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`.

```cpp starter
#include <charconv>
#include <iostream>
#include <optional>
#include <string>

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        // tulis kodemu di sini
        std::cout << line << '\n';
    }
}
```

```cpp solution
#include <charconv>
#include <iostream>
#include <optional>
#include <string>

std::optional<int> parse(const std::string &s) {
    int v = 0;
    auto [end, error] = std::from_chars(s.data(), s.data() + s.size(), v);
    if (error != std::errc() || end != s.data() + s.size()) {
        return std::nullopt;
    }
    return v;
}

std::string letter(std::optional<int> score) {
    if (!score || *score < 0 || *score > 100) {
        return "invalid";
    } else if (*score >= 85) {
        return "A";
    } else if (*score >= 70) {
        return "B";
    } else if (*score >= 55) {
        return "C";
    }
    return "D";
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::cout << line << ' ' << letter(parse(line)) << '\n';
    }
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Teori.** `std::optional<int>` memisahkan "bukan angka" dari logika penilaian. Setelah pemeriksaan keabsahan, rantai `else if` dari nilai tertinggi ke bawah hanya butuh batas bawah di setiap cabang, karena skor yang lebih tinggi sudah diambil cabang sebelumnya.

**Praktik.** Uji kedua sisi setiap batas (84 dan 85, 54 dan 55).
<!-- /task -->

<!-- task -->
## Perintah kalkulator

Setiap baris berisi `a op b` dengan bilangan bulat dan karakter operator `+ - * / %`. Pakai `switch` pada operatornya untuk mencetak hasil. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.

```cpp starter
#include <iostream>

int main() {
    long a, b;
    char op;
    while (std::cin >> a >> op >> b) {
        // tulis kodemu di sini
        std::cout << a << op << b << '\n';
    }
}
```

```cpp solution
#include <iostream>

int main() {
    long a, b;
    char op;
    while (std::cin >> a >> op >> b) {
        switch (op) {
            case '+': std::cout << a + b << '\n'; break;
            case '-': std::cout << a - b << '\n'; break;
            case '*': std::cout << a * b << '\n'; break;
            case '/':
            case '%':
                if (b == 0) {
                    std::cout << "error: division by zero\n";
                } else {
                    std::cout << (op == '/' ? a / b : a % b) << '\n';
                }
                break;
            default: std::cout << "error: unknown operator " << op << '\n';
        }
    }
}
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Teori.** `switch` pada `char` langsung melompat ke case yang cocok. Mengelompokkan `'/'` dan `'%'` membuat keduanya berbagi pemeriksaan nol. Pembagian dengan nol adalah undefined behaviour, jadi diperiksa sebelum membagi; pembagian bilangan bulat memotong ke arah nol, jadi -9 / 2 adalah -4.

**Praktik.** `>>` ke `char` melewati whitespace lalu membaca operatornya.
<!-- /task -->
