---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Apa yang dikembalikan `s.substr(2, 3)` untuk s = "abcdefg"?
   - [x] "cde"
   - [ ] "bcd"
   - [ ] "cd"
   > Mulai di indeks 2, ambil 3 karakter.
2. Apa yang dimiliki `std::string_view`?
   - [x] Tidak ada, ia melihat karakter yang dimiliki pihak lain
   - [ ] Salinan teks
   - [ ] Sebuah file
   > Ia tidak boleh hidup lebih lama dari teksnya.
3. Bagaimana menguji apakah `s` berisi "abc"?
   - [x] `s.find("abc") != std::string::npos`
   - [ ] `s == "abc"`
   - [ ] `s.size() > 3`
   > C++23 menambahkan contains().
<!-- /quiz -->

<!-- task -->
## Inisial dan huruf kapital

Baca nama lengkap (huruf ASCII, kata dipisahkan satu spasi atau lebih). Cetak nama dalam title case (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.

```cpp starter
#include <cctype>
#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::string line;
    std::getline(std::cin, line);
    // tulis kodemu di sini
    std::cout << line << '\n';
}
```

```cpp solution
#include <cctype>
#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream words(line);
    std::string word, titled, initials;
    while (words >> word) {
        for (std::size_t i = 0; i < word.size(); ++i) {
            auto c = static_cast<unsigned char>(word[i]);
            word[i] = static_cast<char>(i == 0 ? std::toupper(c) : std::tolower(c));
        }
        titled += (titled.empty() ? "" : " ") + word;
        initials += word[0];
        initials += '.';
    }
    std::cout << titled << '\n' << initials << '\n';
}
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Teori.** `>>` dari `std::istringstream` melewati whitespace sebanyak apa pun, jadi ia memecah kata dan meringkas spasi berlebih dengan sendirinya. Setiap karakter di-cast ke `unsigned char` sebelum `std::toupper`/`std::tolower`, yang menghindari undefined behaviour untuk byte di atas 127.

**Praktik.** Menambahkan pemisah hanya ketika `titled` tidak kosong menghindari spasi di awal.
<!-- /task -->

<!-- task -->
## Cek palindrom

Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan besar kecil huruf. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.

```cpp starter
#include <algorithm>
#include <cctype>
#include <iostream>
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
#include <algorithm>
#include <cctype>
#include <iostream>
#include <string>

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::string clean;
        for (unsigned char c : line) {
            if (std::isalnum(c)) {
                clean += static_cast<char>(std::tolower(c));
            }
        }
        bool same = std::equal(clean.begin(), clean.begin() + clean.size() / 2, clean.rbegin());
        std::cout << (same ? "yes" : "no") << '\n';
    }
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Teori.** Pertama bangun salinan yang bersih dan berhuruf kecil; lalu `std::equal` membandingkan separuh pertama dengan string yang dibaca terbalik lewat iterator terbalik (`rbegin`), tanpa perlu salinan terbalik.

**Praktik.** Loop dengan `unsigned char c` langsung memberi fungsi ctype nilai yang aman.
<!-- /task -->
