---
title: File dan format data
level: intermediate
minutes: 25
summary: Menulis dengan std::ofstream, membaca baris dengan std::ifstream dan std::getline, mode append, memeriksa apakah file terbuka, mem-parse CSV dengan std::istringstream, dan file biner.
---

## Stream file

`std::ofstream out("notes.txt")` membuka file untuk ditulis (membuat atau mengosongkannya) dan `std::ifstream in("notes.txt")` membuka file untuk dibaca; keduanya berasal dari `<fstream>` dan memakai `<<`, `>>`, serta `std::getline` yang sama seperti konsol. Berikan `std::ios::app` untuk menambahkan di akhir. Stream berubah menjadi `false` ketika file tidak bisa dibuka. Berkat RAII, file menutup dirinya ketika stream keluar dari cakupan, jadi sepasang kurung kurawal sudah cukup untuk memastikan data tertulis sebelum kamu membacanya kembali.

```cpp run
#include <cstdio>
#include <fstream>
#include <iostream>
#include <string>

int main() {
    {
        std::ofstream out("notes.txt");
        out << "buy rice\n"
            << "call Budi\n";
    } // closed and flushed here
    {
        std::ofstream more("notes.txt", std::ios::app);
        more << "pay electricity bill\n";
    }
    std::ifstream in("notes.txt");
    std::string line;
    int n = 0;
    while (std::getline(in, line)) {
        std::cout << ++n << ": " << line << '\n';
    }

    std::ifstream missing("missing.txt");
    if (!missing) {
        std::cout << "missing.txt could not be opened\n";
    }
    std::remove("notes.txt");
}
```
```output
1: buy rice
2: call Budi
3: pay electricity bill
missing.txt could not be opened
```

`std::remove` dari `<cstdio>` menghapus file. Untuk file dan direktori di desktop, `<filesystem>` menambahkan `std::filesystem::exists`, `file_size`, `create_directories`, dan penelusuran direktori.

## Mem-parse CSV

Baca setiap baris dengan `std::getline`, lalu pecah: `std::getline(fields, cell, ',')` membaca sampai koma berikutnya dari sebuah `std::istringstream`. Ubah angka dengan `std::from_chars` (atau `std::stoi` jika exception menyala) dan hitung baris yang tidak cocok. CSV sungguhan dengan field bertanda kutip butuh pustaka.

```cpp run
#include <charconv>
#include <cstdio>
#include <format>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct Sale {
    std::string item;
    int qty;
    long price;
};

bool to_number(const std::string &text, long &out) {
    auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), out);
    return error == std::errc() && end == text.data() + text.size();
}

int main() {
    std::ofstream("sales.csv")
        << "item,qty,price\ntea,2,5000\ncake,1,18000\nbroken line\nrice,3,12000\n";

    std::ifstream in("sales.csv");
    std::string line;
    std::getline(in, line); // header
    std::vector<Sale> sales;
    int line_no = 1;
    while (std::getline(in, line)) {
        ++line_no;
        std::istringstream fields(line);
        std::string item, qty_text, price_text;
        long qty, price;
        if (std::getline(fields, item, ',') && std::getline(fields, qty_text, ',') &&
            std::getline(fields, price_text) && to_number(qty_text, qty) &&
            to_number(price_text, price)) {
            sales.push_back({item, static_cast<int>(qty), price});
        } else {
            std::cout << "line " << line_no << " skipped\n";
        }
    }
    long total = 0;
    for (const auto &s : sales) {
        std::cout << std::format("{:<5}{:>3} x {:>6}\n", s.item, s.qty, s.price);
        total += s.qty * s.price;
    }
    std::cout << "total " << total << '\n';
    std::remove("sales.csv");
}
```
```output
line 4 skipped
tea    2 x   5000
cake   1 x  18000
rice   3 x  12000
total 64000
```

`std::ofstream("sales.csv") << …` menulis lewat stream sementara yang tertutup di akhir pernyataan. Mem-parse ke struct lebih dulu lalu mencetak sesudahnya memisahkan kedua urusan itu.

## File biner

Buka dengan `std::ios::binary` lalu pakai `write` dan `read` dengan jumlah byte untuk menyimpan nilai mentah. Seperti di C, byte-nya bergantung pada mesin (ukuran tipe, urutan byte), jadi file biner cocok untuk cache; untuk bertukar data, utamakan format teks seperti CSV atau JSON (dengan pustaka seperti nlohmann/json).

```cpp run
#include <cstdio>
#include <fstream>
#include <iostream>
#include <vector>

struct Item {
    int id;
    double price;
};

int main() {
    std::vector<Item> items = {{1, 5000}, {2, 18000.5}, {3, 12500}};
    {
        std::ofstream out("items.bin", std::ios::binary);
        out.write(reinterpret_cast<const char *>(items.data()), items.size() * sizeof(Item));
    }
    std::ifstream in("items.bin", std::ios::binary | std::ios::ate); // open at the end
    auto bytes = static_cast<std::size_t>(in.tellg());
    in.seekg(0);
    std::vector<Item> loaded(bytes / sizeof(Item));
    in.read(reinterpret_cast<char *>(loaded.data()), bytes);
    std::cout << bytes << " bytes, " << loaded.size() << " items\n";
    for (const auto &it : loaded) {
        std::cout << '#' << it.id << ' ' << it.price << '\n';
    }
    std::remove("items.bin");
}
```
```output
48 bytes, 3 items
#1 5000
#2 18000.5
#3 12500
```

<!-- quiz -->
1. Apa yang dilakukan `std::ofstream out("a.txt");` pada a.txt yang sudah ada?
   - [x] Mengosongkannya
   - [ ] Menambahkan di akhir
   - [ ] Gagal
   > Berikan std::ios::app untuk menambahkan.
2. Bagaimana kamu tahu stream file gagal dibuka?
   - [x] Stream-nya berubah menjadi false
   - [ ] Selalu melempar exception
   - [ ] Ia mencetak error
   > if (!in) { … }
3. Kapan stream file ditutup?
   - [x] Ketika objek stream dihancurkan (RAII)
   - [ ] Tidak pernah otomatis
   - [ ] Saat program mulai
   > Kamu juga bisa memanggil close() secara eksplisit.
4. Apa yang dibaca `std::getline(fields, cell, ',')`?
   - [x] Sampai koma berikutnya
   - [ ] Satu baris penuh
   - [ ] Satu karakter
   > Argumen ketiga adalah pemisahnya.
<!-- /quiz -->
