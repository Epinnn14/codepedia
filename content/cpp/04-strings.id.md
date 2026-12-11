---
title: String dan teks
level: beginner
minutes: 25
summary: Dasar std::string, size, substr, find dan replace, penggabungan dan perbandingan, std::string_view, menelusuri karakter, mengubah besar kecil huruf, dan std::format.
---

## std::string

`std::string` memiliki karakter-karakternya dan mengelola memori untukmu: membesar saat kamu menambahkan, menyalin saat kamu menyalinnya, dan membebaskan dirinya ketika keluar dari cakupan. Member yang berguna: `size()`, `empty()`, `substr(pos, len)`, `find(teks)` (mengembalikan `std::string::npos` jika tidak ada), `replace`, `starts_with` dan `ends_with` (C++20), `+` dan `+=` untuk menggabungkan. Mengindeks dengan `[i]` memberi sebuah `char`; `at(i)` memeriksa indeksnya.

```cpp run
#include <iostream>
#include <string>

int main() {
    std::string email = "sari.dewi@example.com";
    auto at = email.find('@');
    std::cout << email.size() << ' ' << at << '\n';
    std::cout << email.substr(0, at) << " | " << email.substr(at + 1) << '\n';
    std::cout << std::boolalpha << email.ends_with(".com") << ' '
              << (email.find("xyz") == std::string::npos) << '\n';

    std::string greeting = "Hello";
    greeting += ", ";
    greeting = greeting + "World";
    greeting.replace(0, 5, "Halo");
    std::cout << greeting << ' ' << greeting[0] << ' ' << greeting.back() << '\n';

    std::string copy = greeting; // an independent copy
    copy[0] = 'h';
    std::cout << greeting << " / " << copy << '\n';
}
```
```output
21 9
sari.dewi | example.com
true true
Halo, World H d
Halo, World / halo, World
```

Menyalin `std::string` menyalin karakter-karakternya, jadi mengubah `copy` tidak menyentuh `greeting`. Posisi berupa nilai `std::size_t` yang dihitung dari 0.

## Menelusuri dan mengubah besar kecil huruf

`for` berbasis rentang mengunjungi setiap karakter. Fungsi `<cctype>` seperti `std::toupper` dan `std::isdigit` bekerja pada karakter tunggal (cast ke `unsigned char` dulu), dan `<algorithm>` menerapkannya ke seluruh string dengan `std::transform`. Seperti C, fungsi-fungsi ini bekerja per byte, jadi huruf UTF-8 seperti `é` memakai dua byte.

```cpp run
#include <algorithm>
#include <cctype>
#include <iostream>
#include <string>

int main() {
    std::string text = "Halo, Dunia 2026";
    int digits = 0;
    for (char c : text) {
        if (std::isdigit(static_cast<unsigned char>(c))) {
            ++digits;
        }
    }
    std::string upper = text;
    std::transform(upper.begin(), upper.end(), upper.begin(),
                   [](unsigned char c) { return static_cast<char>(std::toupper(c)); });
    std::string reversed(text.rbegin(), text.rend());
    std::cout << upper << ", " << digits << " digits\n" << reversed << '\n';
    std::cout << std::string(10, '-') << '\n';
    std::cout << std::string("café").size() << " bytes\n";
}
```
```output
HALO, DUNIA 2026, 4 digits
6202 ainuD ,olaH
----------
5 bytes
```

`std::string(text.rbegin(), text.rend())` membangun string dari rentang karakter yang terbalik, dan `std::string(10, '-')` mengulang sebuah karakter. Lambda `[](unsigned char c) { … }` adalah fungsi kecil sebaris (pelajaran 16).

## string_view dan format

`std::string_view` adalah **tampilan** ringan atas karakter yang dimiliki pihak lain: tanpa salinan, tanpa alokasi. Pakai untuk parameter fungsi yang hanya membaca teks; ia menerima `std::string`, literal, dan bagian dari string. Jangan pernah menyimpan `string_view` lebih lama dari teks yang ditunjuknya. `std::format` menyusun string dengan lebar, perataan, dan presisi: `{:<8}` rata kiri dalam 8 kolom, `{:>6.2f}` rata kanan untuk angka dengan 2 desimal.

```cpp run
#include <format>
#include <iostream>
#include <string>
#include <string_view>

int count_char(std::string_view text, char wanted) {
    int n = 0;
    for (char c : text) {
        n += c == wanted;
    }
    return n;
}

int main() {
    std::string sentence = "banana bread";
    std::cout << count_char(sentence, 'a') << ' ' << count_char("abracadabra", 'a') << '\n';
    std::string_view first_word = std::string_view(sentence).substr(0, 6);
    std::cout << first_word << ' ' << first_word.size() << '\n';

    std::cout << std::format("{:<8}|{:>6.2f}|{:^7}|{:x}\n", "tea", 4.5, "mid", 255);
    std::string label = std::format("order-{:03}", 7);
    std::cout << label << '\n';
}
```
```output
4 5
banana 6
tea     |  4.50|  mid  |ff
order-007
```

<!-- quiz -->
1. Apa yang dikembalikan `s.find("x")` ketika "x" tidak ada di s?
   - [ ] -1
   - [x] `std::string::npos`
   - [ ] 0
   > Bandingkan hasilnya dengan npos.
2. Apa yang terjadi pada `a` ketika kamu mengubah `b` setelah `std::string b = a;`?
   - [ ] a ikut berubah
   - [x] Tidak ada, b adalah salinan terpisah
   - [ ] Error kompilasi
   > std::string punya semantik nilai.
3. Kapan `std::string_view` menjadi tipe parameter yang baik?
   - [x] Ketika fungsi hanya membaca teks
   - [ ] Ketika ia menyimpan teks untuk nanti
   - [ ] Tidak pernah
   > Sebuah view tidak boleh hidup lebih lama dari teksnya.
4. Apa yang dilakukan `{:>6.2f}` di std::format?
   - [x] Rata kanan dalam 6 kolom dengan 2 desimal
   - [ ] Mencetak 6 desimal
   - [ ] Rata kiri
   > Perataan, lebar, presisi, tipe.
<!-- /quiz -->
