---
title: Input dan output
level: beginner
minutes: 25
summary: Membaca dengan std::cin >> dan memeriksa stream, membaca baris dengan std::getline, mem-parse dengan std::istringstream dan std::from_chars, memformat dengan iomanip dan std::format, serta std::cerr.
---

## Membaca nilai

`std::cin >> x` melewati whitespace lalu membaca satu nilai bertipe `x`. Ekspresinya mengembalikan stream, yang berubah menjadi `false` ketika pembacaan gagal (input habis atau teks yang bukan angka), sehingga `while (std::cin >> x)` membaca nilai sampai tidak ada lagi. Setelah gagal, stream tetap dalam keadaan gagal sampai kamu memanggil `std::cin.clear()`.

```cpp run stdin="Sari 24\n1.5 2.25\n3\n"
#include <iostream>
#include <string>

int main() {
    std::string name;
    int age;
    if (!(std::cin >> name >> age)) {
        std::cout << "expected a name and an age\n";
        return 1;
    }
    std::cout << name << " will be " << age + 1 << " next year\n";

    double value, sum = 0;
    int count = 0;
    while (std::cin >> value) {
        sum += value;
        ++count;
    }
    std::cout << count << " numbers, sum " << sum << '\n';
}
```
```output
Sari will be 25 next year
3 numbers, sum 6.75
```

`>>` ke `std::string` membaca satu kata; string-nya membesar sesuai kebutuhan, jadi tidak ada buffer yang bisa meluap.

## Membaca baris

`std::getline(std::cin, line)` membaca seluruh baris tanpa karakter baris barunya, dan juga mengembalikan stream, jadi cocok di dalam `while`. Untuk mem-parse sebuah baris, bungkus dengan `std::istringstream` lalu baca darinya dengan `>>`, atau pakai `std::from_chars` untuk pemeriksaan angka yang ketat yang melaporkan persis di mana parsing berhenti. Mencampur `>>` dan `getline` butuh kehati-hatian: `>>` meninggalkan karakter baris baru, jadi panggil `std::getline` sekali lagi atau pakai `std::ws` untuk melewatinya.

```cpp run stdin="21\n12abc\n\nhello big world\n-4\n"
#include <charconv>
#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::string line;
    int number = 0;
    while (std::getline(std::cin, line)) {
        ++number;
        if (line.empty()) {
            std::cout << number << ": empty\n";
            continue;
        }
        long value = 0;
        auto [end, error] = std::from_chars(line.data(), line.data() + line.size(), value);
        if (error == std::errc() && end == line.data() + line.size()) {
            std::cout << number << ": " << value << " doubled is " << value * 2 << '\n';
            continue;
        }
        std::istringstream words(line);
        std::string word;
        int count = 0;
        while (words >> word) {
            ++count;
        }
        std::cout << number << ": not a number, " << count << " word(s)\n";
    }
}
```
```output
1: 21 doubled is 42
2: not a number, 1 word(s)
3: empty
4: not a number, 3 word(s)
5: -4 doubled is -8
```

`std::from_chars` mengembalikan pointer ke tempat ia berhenti dan sebuah kode error; mensyaratkan ia berhenti di akhir baris menolak `12abc`. Ia tidak melewati spasi dan tidak pernah mengalokasikan memori, sehingga menjadi parser angka tercepat di pustaka standar.

## Memformat output

Manipulator `<iomanip>` mengubah cara nilai berikutnya dicetak: `std::setw(8)` mengatur lebar, `std::left`/`std::right` memilih perataan, `std::fixed << std::setprecision(2)` menetapkan dua desimal. Manipulator ini menempel (kecuali `setw`), hal yang mudah terlupa; `std::format` menjaga format tetap lokal untuk satu pemanggilan dan biasanya lebih jelas. `std::cerr` menulis ke standard error.

```cpp run
#include <format>
#include <iomanip>
#include <iostream>

int main() {
    const char *items[] = {"tea", "fried rice", "cake"};
    int qty[] = {2, 1, 3};
    double price[] = {5000, 25000, 18000.5};

    std::cout << std::left << std::setw(12) << "item" << std::right << std::setw(4) << "qty"
              << std::setw(12) << "total" << '\n';
    std::cout << std::fixed << std::setprecision(2);
    for (int i = 0; i < 3; ++i) {
        std::cout << std::left << std::setw(12) << items[i] << std::right << std::setw(4) << qty[i]
                  << std::setw(12) << qty[i] * price[i] << '\n';
    }
    std::cout << 1.0 / 3 << " (fixed is still on)\n";
    std::cout << std::format("{:<12}{:>4}{:>12.2f}\n", "water", 4, 4 * 3000.0);
    std::cerr << "this line goes to stderr\n";
}
```
```output
item         qty       total
tea            2    10000.00
fried rice     1    25000.00
cake           3    54001.50
0.33 (fixed is still on)
water          4    12000.00
this line goes to stderr
```

<!-- quiz -->
1. Kapan `while (std::cin >> x)` berhenti?
   - [x] Input habis atau nilai yang tidak bisa dibaca sebagai x
   - [ ] Baris kosong
   - [ ] Tidak pernah
   > Stream-nya berubah menjadi false.
2. Apa yang tidak disertakan `std::getline` dari baris?
   - [x] Karakter baris baru
   - [ ] Spasi
   - [ ] Tidak ada
   > >> meninggalkan baris baru di stream.
3. Mengapa memakai `std::from_chars` untuk memvalidasi angka?
   - [x] Ia melaporkan di mana parsing berhenti dan tidak pernah melempar exception
   - [ ] Ia menerima teks apa saja
   - [ ] Ia mencetak error
   > Periksa kode error dan pointer akhirnya.
4. Pengaturan iomanip mana yang kembali setelah satu nilai?
   - [x] `std::setw`
   - [ ] `std::setprecision`
   - [ ] `std::fixed`
   > Yang lain menempel.
<!-- /quiz -->
