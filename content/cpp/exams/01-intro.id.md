---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Header mana yang menyediakan `std::cout`?
   - [x] `<iostream>`
   - [ ] `<stdio.h>`
   - [ ] `<string>`
   > <format> menyediakan std::format.
2. Apa yang dikembalikan `std::format("{} + {}", 2, 3)`?
   - [x] String "2 + 3"
   - [ ] 5
   - [ ] Langsung mencetak
   > Kirim ke std::cout untuk mencetak.
3. Apa yang terjadi pada `v.at(5)` untuk vector berisi 2 elemen di halaman ini?
   - [x] Program berhenti dengan pesan out_of_range
   - [ ] Mengembalikan 0
   - [ ] Membaca sampah
   > Dengan exception menyala, ia akan melempar.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to C++.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.

```cpp starter
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::getline(std::cin, name);
    // tulis kodemu di sini
    std::cout << name << '\n';
}
```

```cpp solution
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::getline(std::cin, name);
    std::cout << "Hello, " << name << "!\n";
    std::cout << "Welcome to C++.\n";
    std::cout << name << " has " << name.size() << " characters.\n";
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to C++.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to C++.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to C++.
Al has 2 characters.
```

<!-- explain -->
**Teori.** `std::getline` membaca seluruh baris tanpa karakter baris barunya, jadi nama berspasi tetap utuh; `std::cin >> name` akan berhenti di spasi pertama. `name.size()` menghitung byte, yang sama dengan jumlah karakter untuk nama ASCII.

**Praktik.** `<<` merangkai beberapa nilai dalam satu pernyataan.
<!-- /task -->

<!-- task -->
## Nama dalam kotak

Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.

```cpp starter
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::getline(std::cin, name);
    // tulis kodemu di sini
    std::cout << "| " << name << " |\n";
}
```

```cpp solution
#include <iostream>
#include <string>

int main() {
    std::string name;
    std::getline(std::cin, name);
    const std::string edge = "+" + std::string(name.size() + 2, '-') + "+";
    std::cout << edge << '\n' << "| " << name << " |\n" << edge << '\n';
}
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Teori.** `std::string(jumlah, ch)` membangun string berisi satu karakter yang diulang, dan `+` menggabungkan string. Membangun garis tepi sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

**Praktik.** `const` mendokumentasikan bahwa garis tepinya tidak berubah setelah dibangun.
<!-- /task -->
