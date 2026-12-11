---
title: Catatan Tugas dalam C++
level: intermediate
minutes: 20
summary: Program daftar tugas lengkap yang memakai sebagian besar isi dua puluh pelajaran, dengan peta dari setiap bagian kode kembali ke pelajarannya.
---

## Apa yang dilakukan program ini

Catatan Tugas adalah daftar tugas yang kamu kendalikan dengan perintah yang diketik. Program membaca satu perintah per baris, mencetak hasilnya, dan menyimpan tugas di memori. Program yang sama ada di setiap bahasa di situs ini, dengan perintah yang sama, sehingga kamu bisa membandingkan cara tiap bahasa memecahkan masalah yang sama.

Perintahnya berbahasa Inggris, seperti kebanyakan program sungguhan:

| Perintah | Fungsinya |
| --- | --- |
| `add Beli beras #rumah !high` | menambah tugas; kata yang diawali `#` adalah tag, `!high` atau `!low` mengatur prioritas |
| `list` atau `list #rumah` | menampilkan tugas, yang belum selesai lebih dulu, lalu menurut prioritas |
| `done 1`, `undo 1` | menandai tugas selesai atau belum selesai |
| `remove 1` | menghapus tugas |
| `find beras` | mencari di judul dan tag |
| `stats` | menghitung tugas menurut status dan tag |
| `export` | mencetak setiap tugas sebagai satu baris JSON |
| `help` | menampilkan daftar perintah |

Baris yang diawali `//` diabaikan, jadi kamu bisa menaruh catatan di input. Kesalahan seperti `done 9` atau perintah yang tidak dikenal mencetak baris `error:` dan program tetap berjalan.

## Cara program disusun

Program dipecah sehingga setiap bagian punya satu tugas:

1. **`Task`** adalah struct dengan nilai member bawaan dan dua method const, `line()` dan `json()`, yang menampilkannya.
2. **`TaskList`** adalah class yang memiliki `std::map<int, Task>` privat: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; `add` mengembalikan `std::variant` berisi tugas baru atau sebuah `Error`.
3. **`run()`** mengubah satu perintah menjadi `Result`, yang berisi baris-baris untuk dicetak atau sebuah `Error`. Hanya di sinilah nama-nama perintah dikenal.
4. **`main()`** membaca baris dengan `std::getline`, memecahnya dengan `std::istringstream`, mencetak setiap perintah setelah `>`, dan mengubah `Error` menjadi baris `error:`.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `std::cout`, blok komentar `//` di bagian atas | [Pengenalan dan program pertama](#/cpp/intro) |
| tabel `constexpr std::array` `PRIORITIES`, `MARKS`, dan `HELP` | [Variabel, nilai, dan tipe](#/cpp/variables) |
| persentase yang dibulatkan di `stats()`, `&&` dan `\|\|` di filter find | [Operator dan ekspresi](#/cpp/operators) |
| `std::format("{:>3} …")`, `starts_with`, `substr`, `std::string_view` | [String dan teks](#/cpp/strings) |
| `std::getline` di `main()`, `std::from_chars` untuk id | [Input dan output](#/cpp/input-output) |
| rantai `if` di `run()`, ternary di `line()` | [Kondisi dan keputusan](#/cpp/conditionals) |
| range-for atas kata, tag, dan tugas | [Loop dan perulangan](#/cpp/loops) |
| fungsi bebas `run`, `show`, `lower`, `quote` | [Fungsi](#/cpp/functions) |
| `std::vector<std::string>` berisi kata, `std::erase_if` | [List, array, dan tuple](#/cpp/collections) |
| `std::map<int, Task>` berisi tugas dan `std::map<std::string, int>` berisi hitungan tag | [Map, dictionary, dan set](#/cpp/maps-sets) |
| struct `Task` dan class `TaskList` dengan member privat | [Class, struct, dan objek](#/cpp/oop) |
| `std::ranges::sort` dengan proyeksi, `std::variant` untuk "tugas atau error" | [Interface dan generic](#/cpp/interfaces) |
| nilai `Error` alih-alih exception, `std::get_if` untuk memeriksanya | [Error dan exception](#/cpp/errors) |
| header standar dan namespace anonim untuk semua kecuali `main` | [Modul dan paket](#/cpp/modules) |
| JSON yang ditulis tangan dengan escaping di `quote()` dan literal string mentah | [File dan format data](#/cpp/files) |
| lambda di `std::erase_if`, `count_if`, dan proyeksi pengurutan | [Pemrograman fungsional](#/cpp/functional) |
| `sorted()` mengembalikan pointer ke dalam map, jadi tugas tidak pernah disalin | [Memori, referensi, dan penyalinan](#/cpp/memory) |
| satu thread: setiap perintah selesai sebelum berikutnya | [Konkurensi dan async](#/cpp/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji | [Testing dan debugging](#/cpp/testing) |
| method `const`, tabel `constexpr`, structured binding, tanpa `new` mentah | [Idiom dan gaya](#/cpp/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. Sebuah struct kecil membawa ketiga hasilnya.

```cpp run
#include <algorithm>
#include <array>
#include <iostream>
#include <sstream>
#include <string>
#include <string_view>
#include <vector>

constexpr std::array<std::string_view, 3> PRIORITAS = {"high", "normal", "low"};

struct Hasil {
    std::string judul;
    std::vector<std::string> tag;
    std::string_view prioritas = "normal";
};

Hasil pisah_add(const std::string& baris) {
    Hasil h;
    std::istringstream kata_kata(baris);
    for (std::string k; kata_kata >> k;) {
        std::string sisa = k.substr(1);
        if (k[0] == '#' && !sisa.empty()) {
            h.tag.push_back(sisa);
        } else if (k[0] == '!' && std::ranges::find(PRIORITAS, sisa) != PRIORITAS.end()) {
            h.prioritas = *std::ranges::find(PRIORITAS, sisa);
        } else {
            h.judul += (h.judul.empty() ? "" : " ") + k;
        }
    }
    return h;
}

int main() {
    for (auto baris : {"Beli beras #rumah !high", "Bayar 100! tagihan #"}) {
        auto [judul, tag, prioritas] = pisah_add(baris);
        std::cout << '"' << judul << "\" tag=" << tag.size() << " prioritas=" << prioritas << '\n';
    }
}
```
```output
"Beli beras" tag=1 prioritas=high
"Bayar 100! tagihan #" tag=0 prioritas=normal
```

Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Structured binding membongkar struct yang dikembalikan dalam satu baris.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `std::tuple` dibandingkan elemen demi elemen, jadi proyeksi yang mengembalikan `(done, priority, id)` mengungkapkan ketiga aturan itu dalam satu pengurutan.

```cpp run
#include <algorithm>
#include <iostream>
#include <tuple>
#include <vector>

struct T {
    int id;
    bool selesai;
    int prioritas; // 0 high, 1 normal, 2 low
};

int main() {
    std::vector<T> tugas = {{1, true, 0}, {2, false, 1}, {4, false, 2}, {5, false, 0}};
    std::ranges::sort(tugas, {}, [](const T& t) { return std::tuple(t.selesai, t.prioritas, t.id); });
    for (const auto& t : tugas) {
        std::cout << t.id << ' ';
    }
    std::cout << '\n';
}
```
```output
5 2 4 1 
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get`, dan putuskan apakah judul baru yang kosong harus menjadi `Error`.
2. Ganti indeks prioritas dengan `enum class Priority { High, Normal, Low }` lalu pakai langsung di proyeksi pengurutan (pelajaran 6 dan 11).
3. Simpan tugas ke `tasks.json` dengan nlohmann/json setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).
4. Pindahkan `Task` dan `TaskList` ke `tasks.hpp` dan `tasks.cpp`, bangun dengan CMake, lalu tulis tes GoogleTest untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
