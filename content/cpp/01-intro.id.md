---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Untuk apa C++ dibuat, main dan std::cout, std::format, mengompilasi sebelum menjalankan, membaca error compiler, dan cara pustaka standar menjaga dari sebagian kesalahan.
---

## Apa itu C++

C++ tumbuh dari C pada tahun 1980-an dan menambahkan class, template, pustaka standar yang besar, serta pengelolaan sumber daya otomatis, sambil mempertahankan kecepatan C dan akses langsung ke memori. C++ menggerakkan game engine (Unreal), browser (Chrome, Firefox), database, sistem trading, compiler, dan banyak perangkat lunak yang mementingkan performa. C++ modern (C++11 ke atas) terlihat cukup berbeda dari C++ lama: kamu jarang menulis `new` dan `delete` secara manual.

Di halaman ini programmu dikompilasi sebagai C++20 oleh compiler `clang` sungguhan yang dibangun untuk WebAssembly. Dua fitur dimatikan di sini agar program tetap kecil: **exception** dan informasi tipe saat berjalan (RTTI). Pelajaran 13 menunjukkan cara menangani error dengan dan tanpa exception.

<!-- diagram: how-code-runs -->

## Program pertamamu

Program C++ dimulai di `int main()`. `#include <iostream>` membawa pustaka stream; `std::cout << nilai` mengirim nilai ke standard output, dan `<<` bisa dirangkai. `std::` adalah namespace pustaka standar. `'\n'` mengakhiri baris. Sejak C++20, `std::format` dari `<format>` menyusun teks dengan placeholder `{}`, seperti `format` di Python.

```cpp run
#include <format>
#include <iostream>

int main() {
    std::cout << "hello what can we build now?\n";
    int year = 2026;
    std::cout << 20 << " lessons in " << year << '\n';
    std::cout << std::format("{} lessons in {}\n", 20, year);
    std::cout << "no newline, ";
    std::cout << "then one" << std::endl; // endl also flushes the output
    return 0;
}
```
```output
hello what can we build now?
20 lessons in 2026
20 lessons in 2026
no newline, then one
```

Mengembalikan `0` dari `main` berarti berhasil; `main` adalah satu-satunya fungsi yang `return`-nya boleh dihilangkan. Utamakan `'\n'` daripada `std::endl`, yang juga mengosongkan buffer dan lebih lambat di dalam loop.

## Komentar dan error kompilasi

Komentar `//` berlaku sampai akhir baris dan `/* … */` bisa membentang beberapa baris. C++ dikompilasi menjadi kode mesin sebelum berjalan: compiler memeriksa sintaks dan tipe, dan ketika menolak ia mencetak file, baris, dan kolom, masalahnya, serta sering kali sebuah petunjuk.

```cpp run
#include <iostream>
#include <string>

// Adds 11% tax to a price in rupiah.
int with_tax(int price) {
    return price + price * 11 / 100;
}

int main() {
    std::cout << "start\n";
    std::string price = "12500";
    int total = with_tax(price);
    std::cout << total << '\n';
}
```
```output
main.cpp:12:17: error: no matching function for call to 'with_tax'
   12 |     int total = with_tax(price);
      |                 ^~~~~~~~
main.cpp:5:5: note: candidate function not viable: no known conversion from 'std::string' (aka 'basic_string<char>') to 'int' for 1st argument
    5 | int with_tax(int price) {
      |     ^        ~~~~~~~~~
1 error generated.
```

Compiler menjelaskan bahwa tidak ada konversi yang mengubah `std::string` menjadi `int`, lalu menunjuk argumennya. Tidak ada yang berjalan, jadi `start` tidak tercetak. Kode yang banyak memakai template bisa menghasilkan pesan panjang: baca error **pertama** lebih dulu, karena error berikutnya sering hanya akibat dari yang pertama.

## Jaring pengaman dan undefined behaviour

Seperti C, C++ tidak memeriksa sebagian besar kesalahan saat berjalan: membaca melewati akhir array dengan `[]` adalah undefined behaviour. Pustaka standar menawarkan alternatif yang diperiksa: `v.at(i)` memeriksa indeksnya. Biasanya ia melempar exception; di sini, dengan exception dimatikan, ia menghentikan program dengan pesan, yang tetap jauh lebih baik daripada diam-diam membaca sampah.

```cpp run
#include <iostream>
#include <vector>

int main() {
    std::vector<int> scores = {90, 75};
    std::cout << "first " << scores.at(0) << ", size " << scores.size() << '\n';
    std::cout << "before\n";
    std::cout << scores.at(2) << '\n'; // index 2 does not exist
    std::cout << "never printed\n";
}
```
```output
first 90, size 2
out_of_range was thrown in -fno-exceptions mode with message "vector"
```

Pesannya menyebut masalahnya (`out_of_range`) dan program berhenti. Pada build desktop biasa, baris yang sama melempar exception yang bisa ditangkap.

<!-- quiz -->
1. Di mana program C++ dimulai?
   - [x] Di `int main()`
   - [ ] Di class pertama
   - [ ] Di `#include`
   > main boleh tidak menulis pernyataan return.
2. Apa arti `std::` di `std::cout`?
   - [x] Namespace pustaka standar
   - [ ] Sebuah tipe
   - [ ] Komentar
   > Nama dikelompokkan dalam namespace.
3. Apa tambahan `v.at(i)` dibanding `v[i]`?
   - [x] Pemeriksaan batas
   - [ ] Kecepatan
   - [ ] Tidak ada
   > [] tidak memeriksa.
4. Error mana yang sebaiknya dibaca lebih dulu dalam pesan compiler yang panjang?
   - [ ] Yang terakhir
   - [x] Yang pertama
   - [ ] Yang mana saja
   > Error berikutnya sering hanya lanjutan.
<!-- /quiz -->
