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

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa C++ ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `TaskList::add(words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di C++:** Exception dimatikan di sini, jadi `add` mengembalikan `std::variant<const Task *, Error>`: tugas baru atau error-nya. `std::ranges::find` mencari prioritasnya, dan `tasks_.emplace(...)` menyimpan tugasnya.

### 2. Mencari tugas lewat id-nya: `TaskList::get(text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di C++:** `std::from_chars` mengubah angkanya tanpa exception dan melaporkan di mana ia berhenti; `nullptr` berarti "tidak ada tugas".

### 3. Menampilkan tugas sebagai satu baris: `Task::line() const`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di C++:** `std::format("{:>3} {} {} {}", ...)` (C++20) menyusun barisnya; `const` menjanjikan method itu tidak mengubah tugasnya.

### 4. Urutan tampilan: `TaskList::sorted() const`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di C++:** `std::ranges::sort(all, {}, [](const Task *t) { return std::tuple(t->done, t->priority, t->id); })` mengurutkan dengan proyeksi: lambda membangun kuncinya, dan tuple dibandingkan item demi item.

### 5. Mencari: `find in run()`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di C++:** `std::erase_if` membuang tugas yang tidak cocok dari salinan daftar yang sudah diurutkan.

### 6. Statistik: `TaskList::stats() const`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di C++:** `std::ranges::count_if` menghitung tugas yang selesai, `std::map` menjaga nama tag tetap urut, dan `std::ranges::stable_sort` berdasarkan jumlah dengan `std::greater{}` menjaga urutan abjad saat jumlahnya sama.

### 7. Ekspor sebagai JSON: `Task::json() and quote()`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di C++:** Pustaka standar tidak punya JSON, jadi `json()` menyusun teksnya dan `quote()` meng-escape-nya.

### 8. Menjalankan satu perintah: `run(tasks, command, args)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di C++:** Ia mengembalikan `std::variant<Lines, Error>`, dan `std::get_if<Error>(&result)` memeriksa mana yang kembali tanpa melempar exception.

### 9. Loop utama: `main()`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di C++:** `std::getline(std::cin, raw)` membaca satu baris dan `std::istringstream` dengan `>>` memecahnya menjadi kata-kata.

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
