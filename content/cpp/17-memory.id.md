---
title: Memori, referensi, dan penyalinan
level: advanced
minutes: 35
summary: Stack dan heap, referensi versus pointer, semantik nilai dan salinan, std::unique_ptr dan std::shared_ptr, semantik move, dan rule of zero.
---

## Nilai, referensi, dan pointer

Tipe C++ punya **semantik nilai** secara bawaan: memberikan `std::vector` atau struct menyalin seluruhnya, sehingga kedua variabel mandiri. **Referensi** `T&` adalah nama lain untuk objek yang sudah ada; harus diinisialisasi dan tidak bisa dipindah ke objek lain. **Pointer** `T*` menyimpan alamat, bisa `nullptr`, dan bisa diubah untuk menunjuk ke tempat lain. Utamakan referensi untuk "fungsi ini bekerja pada objek milik pemanggil", dan pointer (biasanya yang pintar) ketika butuh "mungkin tidak ada" atau pemindahan tunjukan.

<!-- diagram: names-objects -->

```cpp run
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<int> a = {1, 2, 3};
    std::vector<int> b = a; // a full copy
    b.push_back(4);
    std::cout << a.size() << ' ' << b.size() << '\n';

    std::vector<int> &r = a; // another name for a
    r.push_back(99);
    std::cout << a.size() << ' ' << a.back() << '\n';

    int x = 10, y = 20;
    int *p = &x;
    *p = 15;
    p = &y; // a pointer can be re-pointed
    *p += 1;
    std::cout << x << ' ' << y << ' ' << (p == &y) << '\n';

    std::string *nothing = nullptr;
    std::cout << (nothing ? "something" : "nullptr") << '\n';
}
```
```output
3 4
4 99
15 21 1
nullptr
```

## Memori heap tanpa new dan delete

Objek yang dibuat dengan `new` tinggal di heap sampai seseorang memanggil `delete`; melupakannya adalah kebocoran, melakukannya dua kali atau memakai objek sesudahnya adalah undefined behaviour. C++ modern menyerahkan tugas itu kepada **smart pointer**:

- `std::unique_ptr<T>` (dari `std::make_unique`) adalah satu-satunya pemilik dan menghapus objeknya ketika keluar dari cakupan. Ia tidak bisa disalin, hanya **dipindahkan**.
- `std::shared_ptr<T>` (dari `std::make_shared`) menghitung pemiliknya dan menghapus objeknya ketika pemilik terakhir hilang.

`new` dan `delete` mentah di kode sehari-hari adalah tanda kode yang bermasalah.

```cpp run
#include <iostream>
#include <memory>
#include <string>
#include <utility>
#include <vector>

struct Noisy {
    std::string name;
    explicit Noisy(std::string n) : name(std::move(n)) {
        std::cout << "create " << name << '\n';
    }
    ~Noisy() {
        std::cout << "destroy " << name << '\n';
    }
};

int main() {
    {
        auto owner = std::make_unique<Noisy>("unique");
        auto new_owner = std::move(owner); // ownership moves, nothing is copied
        std::cout << "owner empty? " << (owner == nullptr) << '\n';
    } // destroyed here, exactly once

    auto shared = std::make_shared<Noisy>("shared");
    {
        auto alias = shared;
        std::cout << "owners " << shared.use_count() << '\n';
    }
    std::cout << "owners " << shared.use_count() << '\n';

    std::vector<std::unique_ptr<Noisy>> list;
    list.push_back(std::make_unique<Noisy>("in a vector"));
    std::cout << "main ends\n";
}
```
```output
create unique
owner empty? 1
destroy unique
create shared
owners 2
owners 1
create in a vector
main ends
destroy in a vector
destroy shared
```

Objek dihancurkan dalam urutan terbalik dari pembuatannya di akhir `main`: pertama elemen vector, lalu `shared`.

## Salinan, move, dan rule of zero

Ketika sebuah class hanya menyimpan member yang berperilaku baik (`std::string`, `std::vector`, smart pointer), operasi salin dan move yang dibuat compiler sudah benar, dan kamu tidak menulis satu pun: **rule of zero**. **Move** (`std::move`) memindahkan sumber daya alih-alih menyalinnya: sumbernya tetap sah tetapi kosong. Jika sebuah class mengelola sumber daya mentah sendiri, ia harus mendefinisikan destruktor serta operasi salin dan move (rule of five), alasan kuat untuk tidak melakukannya.

<!-- diagram: shallow-copy -->

```cpp run
#include <iostream>
#include <string>
#include <utility>
#include <vector>

struct Playlist { // rule of zero: no destructor, copy or move written by hand
    std::string name;
    std::vector<std::string> songs;
};

int main() {
    Playlist mine{"road trip", {"Bengawan Solo", "Kopi Dangdut"}};
    Playlist copy = mine; // deep copy of the name and every song
    copy.songs.push_back("Rayuan Pulau Kelapa");
    std::cout << mine.songs.size() << ' ' << copy.songs.size() << '\n';

    Playlist moved = std::move(mine); // steals the buffers, no song is copied
    std::cout << moved.songs.size() << " songs moved, source now has " << mine.songs.size() << '\n';

    std::vector<std::string> big(3, "x");
    std::vector<std::string> taken = std::move(big);
    big = {"reused"}; // a moved-from object can be assigned again
    std::cout << taken.size() << ' ' << big.size() << '\n';
}
```
```output
2 3
2 songs moved, source now has 0
3 1
```

Karena `std::vector` dan `std::string` menyalin isinya, salinan `Playlist` otomatis menjadi salinan **dalam**. Bug salinan dangkal hanya muncul ketika sebuah class menyimpan pointer mentah, hal yang dihindari oleh rule of zero.

<!-- quiz -->
1. Apa yang dilakukan `std::vector<int> b = a;`?
   - [x] Menyalin semua elemen; a dan b mandiri
   - [ ] Membuat b merujuk ke a
   - [ ] Memindahkan a ke b
   > Semantik nilai.
2. Bisakah `std::unique_ptr` disalin?
   - [ ] Ya
   - [x] Tidak, hanya dipindahkan
   - [ ] Hanya jika const
   > Hanya ada satu pemilik pada satu waktu.
3. Kapan `std::shared_ptr` menghapus objeknya?
   - [x] Ketika shared_ptr terakhir yang memilikinya hilang
   - [ ] Segera
   - [ ] Tidak pernah
   > use_count() melaporkan pemiliknya.
4. Apa itu rule of zero?
   - [x] Pakai member yang mengelola dirinya sendiri, jadi kamu tidak menulis destruktor, salinan, atau move
   - [ ] Inisialisasi semuanya dengan nol
   - [ ] Hindari class
   > Versi yang dibuat compiler sudah benar.
<!-- /quiz -->
