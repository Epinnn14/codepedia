---
title: Proyek mini: struk belanja
---

Program kecil yang lengkap, memakai isi bab-bab Pemula: membaca input, teks, bilangan bulat, percabangan, loop, dan fungsi. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Struk belanja

Baca daftar belanja lalu cetak struknya.

**Input.** Baris pertama adalah nama toko. Setiap baris sesudahnya adalah satu barang dengan format `nama jumlah harga`, misalnya `rice 2 12500`. Baris kosong diabaikan.

**Aturan.**

- Cetak nama toko dalam huruf kapital lebih dulu.
- Sebuah baris sah jika berisi tepat tiga kata, jumlah dan harganya hanya berisi angka, dan jumlahnya minimal 1. Cetak baris lainnya sebagai `skipped: <barisnya>` dan jangan ikutkan dalam perhitungan apa pun.
- Untuk baris yang sah, cetak `<nama> x<jumlah> @ <harga> = <jumlah kali harga>`.
- Setelah baris terakhir, cetak satu baris berisi sepuluh tanda hubung, `----------`, lalu `items <banyak baris sah>, units <total jumlah>`, `subtotal <total semua baris>`, `discount <d>`, `total <subtotal dikurangi d>`, dan `biggest <nama> <total>` untuk baris dengan total terbesar (yang pertama jika ada yang sama), atau `biggest -` jika tidak ada baris yang sah.
- Diskonnya 10% dari subtotal, dibulatkan ke bawah, jika subtotal minimal 100000, dan 0 jika tidak.

Pakai dua fungsi pembantu, satu untuk memeriksa dan memecah baris dan satu untuk menghitung diskon (namanya mengikuti gaya bahasamu), supaya loop utamanya tetap pendek.

```text
Warung Sari          WARUNG SARI
rice 2 12500         rice x2 @ 12500 = 25000
tea two 5000         skipped: tea two 5000
egg 10 2000          egg x10 @ 2000 = 20000
                     ----------
                     items 2, units 12
                     subtotal 45000
                     discount 0
                     total 45000
                     biggest rice 25000
```

```cpp starter
#include <algorithm>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>

struct Line {
    std::string item;
    long qty = 0;
    long price = 0;
};

// The parsed line, or nothing when it is not a valid item.
std::optional<Line> parse_line(const std::string &line) {
    // tulis kodemu di sini
    return std::nullopt;
}

long discount(long subtotal) {
    // tulis kodemu di sini
    return 0;
}

std::string trim(const std::string &s) {
    auto b = s.find_first_not_of(" \t\r");
    auto e = s.find_last_not_of(" \t\r");
    return b == std::string::npos ? "" : s.substr(b, e - b + 1);
}

int main() {
    std::string raw;
    std::getline(std::cin, raw);
    std::string store = trim(raw);
    std::transform(store.begin(), store.end(), store.begin(), [](unsigned char c) { return std::toupper(c); });
    std::cout << store << '\n';
    while (std::getline(std::cin, raw)) {
        std::string line = trim(raw);
        // tulis kodemu di sini
    }
    std::cout << "----------\n";
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Line {
    std::string item;
    long qty = 0;
    long price = 0;
};

bool all_digits(const std::string &s) {
    return !s.empty() && std::all_of(s.begin(), s.end(), [](unsigned char c) { return std::isdigit(c); });
}

// The parsed line, or nothing when it is not a valid item.
std::optional<Line> parse_line(const std::string &line) {
    std::istringstream in(line);
    std::vector<std::string> parts;
    for (std::string w; in >> w;) {
        parts.push_back(w);
    }
    if (parts.size() != 3 || !all_digits(parts[1]) || !all_digits(parts[2])) {
        return std::nullopt;
    }
    Line l{parts[0], std::stol(parts[1]), std::stol(parts[2])};
    if (l.qty < 1) {
        return std::nullopt;
    }
    return l;
}

long discount(long subtotal) {
    return subtotal >= 100000 ? subtotal / 10 : 0;
}

std::string trim(const std::string &s) {
    auto b = s.find_first_not_of(" \t\r");
    auto e = s.find_last_not_of(" \t\r");
    return b == std::string::npos ? "" : s.substr(b, e - b + 1);
}

int main() {
    std::string raw;
    std::getline(std::cin, raw);
    std::string store = trim(raw);
    std::transform(store.begin(), store.end(), store.begin(), [](unsigned char c) { return std::toupper(c); });
    std::cout << store << '\n';
    long items = 0, units = 0, subtotal = 0;
    std::optional<std::pair<std::string, long>> biggest;
    while (std::getline(std::cin, raw)) {
        std::string line = trim(raw);
        if (line.empty()) {
            continue;
        }
        auto p = parse_line(line);
        if (!p) {
            std::cout << "skipped: " << line << '\n';
            continue;
        }
        long total = p->qty * p->price;
        std::cout << p->item << " x" << p->qty << " @ " << p->price << " = " << total << '\n';
        items++;
        units += p->qty;
        subtotal += total;
        if (!biggest || total > biggest->second) {
            biggest = {p->item, total};
        }
    }
    long off = discount(subtotal);
    std::cout << "----------\n";
    std::cout << "items " << items << ", units " << units << '\n';
    std::cout << "subtotal " << subtotal << '\n';
    std::cout << "discount " << off << '\n';
    std::cout << "total " << subtotal - off << '\n';
    if (biggest) {
        std::cout << "biggest " << biggest->first << ' ' << biggest->second << '\n';
    } else {
        std::cout << "biggest -\n";
    }
}
```

```tests
in:
Warung Sari
rice 2 12500
tea two 5000
egg 10 2000
out:
WARUNG SARI
rice x2 @ 12500 = 25000
skipped: tea two 5000
egg x10 @ 2000 = 20000
----------
items 2, units 12
subtotal 45000
discount 0
total 45000
biggest rice 25000
---
in:
Toko Budi
laptop 1 95000
mouse 2 5000
out:
TOKO BUDI
laptop x1 @ 95000 = 95000
mouse x2 @ 5000 = 10000
----------
items 2, units 3
subtotal 105000
discount 10500
total 94500
biggest laptop 95000
---
in:
kios
pen 0 3000
book 2
cup -1 500
out:
KIOS
skipped: pen 0 3000
skipped: book 2
skipped: cup -1 500
----------
items 0, units 0
subtotal 0
discount 0
total 0
biggest -
---
in:
Pasar Pagi
a 1 50000

b 2 25000
out:
PASAR PAGI
a x1 @ 50000 = 50000
b x2 @ 25000 = 50000
----------
items 2, units 3
subtotal 100000
discount 10000
total 90000
biggest a 50000
```

<!-- explain -->
**Teori.** Program ini membaca input dalam satu putaran. Semua yang dibutuhkan ringkasan (berapa baris, berapa unit, subtotal, baris terbesar) disimpan di variabel yang dideklarasikan sebelum loop dan diperbarui sekali untuk setiap baris yang sah, jadi tidak ada yang perlu disimpan atau dibaca dua kali. Memeriksa baris di fungsi tersendiri menjaga aturannya di satu tempat: loop utama hanya bertanya "apakah baris ini sah?" lalu mencetaknya atau melewatinya. Diskon adalah fungsi murni dari subtotal, sehingga mudah diuji sendiri: 99999 menghasilkan 0, 100000 menghasilkan 10000.

**Praktik.** Pecah baris berdasarkan spasi dan periksa banyaknya kata sebelum melihat isinya, lalu pastikan jumlah dan harga hanya berisi angka sebelum diubah menjadi bilangan, supaya `two` atau `-1` tidak pernah sampai ke konversi. Untuk baris terbesar, bandingkan dengan `>`, bukan `>=`: dengan begitu baris berikutnya yang totalnya sama tidak menggantikan baris pertama. Cetak ringkasan hanya setelah loop selesai.
<!-- /task -->
