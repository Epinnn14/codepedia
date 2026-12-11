---
title: Ujian: File dan format data
---

<!-- quiz -->
1. Bagaimana membuka file untuk menambahkan di akhirnya?
   - [x] `std::ofstream f(name, std::ios::app)`
   - [ ] `std::ofstream f(name)`
   - [ ] `std::ifstream f(name)`
   > Tanpa app file-nya dikosongkan.
2. Bagaimana memastikan data sudah tertulis sebelum dibaca kembali?
   - [x] Biarkan ofstream keluar dari cakupan (atau panggil close)
   - [ ] Tunggu satu detik
   - [ ] Tidak perlu apa-apa
   > Destruktor mengirim buffer dan menutup.
3. Di mana `std::getline(in, cell, ',')` berhenti?
   - [x] Koma berikutnya (atau akhir input)
   - [ ] Spasi berikutnya
   - [ ] Hanya di akhir file
   > Argumen ketiga adalah pemisahnya.
<!-- /quiz -->

<!-- task -->
## Simpan dan muat ulang catatan

Tulis setiap baris masukan yang tidak kosong (setelah membuang spasi di kedua ujung) ke `notes.txt` sebagai `<n>. <teks>`. Lalu buka file itu dalam mode append dan tambahkan `(<jumlah> notes)`. Terakhir baca file itu kembali lalu cetak apa adanya.

```cpp starter
#include <fstream>
#include <iostream>
#include <string>

int main() {
    std::ofstream out("notes.txt");
    std::string line;
    while (std::getline(std::cin, line)) {
        // tulis kodemu di sini
    }
}
```

```cpp solution
#include <fstream>
#include <iostream>
#include <string>

std::string trim(const std::string &s) {
    auto first = s.find_first_not_of(' ');
    if (first == std::string::npos) {
        return "";
    }
    auto last = s.find_last_not_of(' ');
    return s.substr(first, last - first + 1);
}

int main() {
    int count = 0;
    {
        std::ofstream out("notes.txt");
        std::string line;
        while (std::getline(std::cin, line)) {
            if (auto text = trim(line); !text.empty()) {
                out << ++count << ". " << text << '\n';
            }
        }
    }
    {
        std::ofstream more("notes.txt", std::ios::app);
        more << '(' << count << " notes)\n";
    }
    std::ifstream in("notes.txt");
    std::string line;
    while (std::getline(in, line)) {
        std::cout << line << '\n';
    }
}
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Teori.** Setiap stream hidup di bloknya sendiri, sehingga destruktornya mengirim buffer dan menutup file sebelum stream berikutnya membukanya: RAII alih-alih pemanggilan `close` yang eksplisit. Mode bawaan mengosongkan file, `std::ios::app` menambahkan di akhir. `find_first_not_of` dan `find_last_not_of` menemukan teks di antara spasi.

**Praktik.** `if` dengan penginisialisasi menjaga `text` tetap lokal bagi cabang yang memakainya.
<!-- /task -->

<!-- task -->
## Ringkasan CSV

Masukannya adalah teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan angka; selain itu dihitung buruk. Cetak `<kota> avg <a>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.

```cpp starter
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>

int main() {
    {
        std::ofstream out("temps.csv");
        out << std::cin.rdbuf(); // copy all input into the file
    }
    // tulis kodemu di sini
}
```

```cpp solution
#include <charconv>
#include <format>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <utility>

int main() {
    {
        std::ofstream out("temps.csv");
        out << std::cin.rdbuf(); // copy all input into the file
    }
    std::ifstream in("temps.csv");
    std::string line;
    std::getline(in, line); // header
    std::map<std::string, std::pair<double, int>> cities;
    int bad = 0;
    while (std::getline(in, line)) {
        std::istringstream fields(line);
        std::string city, temp, extra;
        double t = 0;
        bool ok = std::getline(fields, city, ',') && std::getline(fields, temp, ',') &&
                  !std::getline(fields, extra);
        if (ok) {
            auto [end, error] = std::from_chars(temp.data(), temp.data() + temp.size(), t);
            ok = error == std::errc() && end == temp.data() + temp.size();
        }
        if (!ok) {
            ++bad;
            continue;
        }
        auto &[sum, count] = cities[city];
        sum += t;
        ++count;
    }
    for (const auto &[city, data] : cities) {
        std::cout << std::format("{} avg {:.1f}\n", city, data.first / data.second);
    }
    std::cout << "bad lines: " << bad << '\n';
}
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Teori.** `std::getline(fields, cell, ',')` memecah baris di koma; pembacaan ketiga yang berhasil berarti ada field tambahan, jadi barisnya buruk. `std::from_chars` untuk `double` mem-parse suhu secara ketat. `std::map<kota, pair<jumlah, banyaknya>>` mengumpulkan rata-rata dan menjaga kota tetap terurut, dan structured binding dengan `auto&` memperbarui pair-nya di tempat.

**Praktik.** `out << std::cin.rdbuf()` menyalin seluruh stream input ke file dalam satu pernyataan.
<!-- /task -->
