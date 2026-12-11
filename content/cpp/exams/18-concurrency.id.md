---
title: Ujian: Konkurensi dan async
---

<!-- quiz -->
1. Apa yang dijamin `std::lock_guard lock(m);`?
   - [x] m dibuka ketika lock keluar dari cakupan
   - [ ] m tidak pernah dikunci
   - [ ] Thread berjalan lebih cepat
   > RAII untuk mutex.
2. Apa yang dikembalikan `std::atomic<int>::fetch_add(1)`?
   - [x] Nilai lama
   - [ ] Nilai baru
   - [ ] void
   > Tambahkan 1 untuk nilai baru.
3. Apa yang dilakukan `co_yield` di dalam coroutine?
   - [x] Menyerahkan sebuah nilai lalu menangguhkan diri sampai dilanjutkan
   - [ ] Mengakhiri program
   - [ ] Memulai thread
   > Variabel lokal bertahan sampai ia dilanjutkan.
<!-- /quiz -->

<!-- task -->
## Penjadwal round-robin

Simulasikan task kooperatif. Setiap baris masukan berisi `nama kerja`. Penjadwal memberi setiap task yang belum selesai, sesuai urutan masukan, jatah paling banyak 3 unit per putaran. Cetak `<nama> ran <unit>, <sisa> left` untuk setiap jatah, dan `<nama> finished at round <r>` ketika kerja sebuah task mencapai 0. Akhiri dengan `rounds <r>`.

```cpp starter
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Task {
    std::string name;
    int left;
};

int main() {
    std::vector<Task> tasks;
    Task t;
    while (std::cin >> t.name >> t.left) {
        tasks.push_back(t);
    }
    // tulis kodemu di sini
    std::cout << "rounds 0\n";
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Task {
    std::string name;
    int left;
};

int main() {
    std::vector<Task> tasks;
    Task t;
    while (std::cin >> t.name >> t.left) {
        tasks.push_back(t);
    }
    int round = 0;
    while (std::ranges::any_of(tasks, [](const Task &x) { return x.left > 0; })) {
        ++round;
        for (auto &task : tasks) {
            if (task.left == 0) {
                continue;
            }
            int slice = std::min(task.left, 3);
            task.left -= slice;
            std::cout << task.name << " ran " << slice << ", " << task.left << " left\n";
            if (task.left == 0) {
                std::cout << task.name << " finished at round " << round << '\n';
            }
        }
    }
    std::cout << "rounds " << round << '\n';
}
```

```tests
in:
a 4
b 2
out:
a ran 3, 1 left
b ran 2, 0 left
b finished at round 1
a ran 1, 0 left
a finished at round 2
rounds 2
---
in:
solo 7
out:
solo ran 3, 4 left
solo ran 3, 1 left
solo ran 1, 0 left
solo finished at round 3
rounds 3
---
in:
x 3
y 3
z 1
out:
x ran 3, 0 left
x finished at round 1
y ran 3, 0 left
y finished at round 1
z ran 1, 0 left
z finished at round 1
rounds 1
```

<!-- explain -->
**Teori.** Multitasking kooperatif memberi setiap task giliran dan memercayainya berhenti setelah jatah kecil; kemajuan setiap task tinggal di struct-nya sendiri, sehingga ia melanjutkan tepat dari tempat ia berhenti, persis yang dilakukan state tersimpan sebuah coroutine secara otomatis. Hanya satu task yang berjalan pada satu waktu, jadi tidak butuh lock.

**Praktik.** `std::ranges::any_of` menyatakan kondisi loop secara langsung: terus berjalan selama masih ada task yang punya sisa kerja.
<!-- /task -->

<!-- task -->
## Penghitung atomik

Sebuah server menghitung kunjungan dengan satu `std::atomic<int>` per halaman dalam daftar tetap: `/home`, `/shop`, `/cart`, `/help`. Setiap baris masukan adalah sebuah path; tambah penghitungnya dengan `fetch_add` lalu cetak `<path> #<n>` dengan jumlah baru halaman itu, atau `<path> 404` untuk path yang tidak dikenal. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah>`.

```cpp starter
#include <array>
#include <atomic>
#include <iostream>
#include <string>
#include <string_view>

constexpr std::array<std::string_view, 4> PAGES = {"/home", "/shop", "/cart", "/help"};
std::array<std::atomic<int>, 4> counts{};

int main() {
    std::string path;
    while (std::cin >> path) {
        // tulis kodemu di sini
        std::cout << path << '\n';
    }
}
```

```cpp solution
#include <array>
#include <atomic>
#include <iostream>
#include <string>
#include <string_view>

constexpr std::array<std::string_view, 4> PAGES = {"/home", "/shop", "/cart", "/help"};
std::array<std::atomic<int>, 4> counts{};

int find_page(std::string_view path) {
    for (std::size_t i = 0; i < PAGES.size(); ++i) {
        if (PAGES[i] == path) {
            return static_cast<int>(i);
        }
    }
    return -1;
}

int main() {
    std::string path;
    while (std::cin >> path) {
        int i = find_page(path);
        if (i < 0) {
            std::cout << path << " 404\n";
            continue;
        }
        std::cout << path << " #" << counts[i].fetch_add(1) + 1 << '\n';
    }
    int total = 0;
    for (std::size_t i = 0; i < PAGES.size(); ++i) {
        int c = counts[i].load();
        if (c > 0) {
            std::cout << PAGES[i] << ' ' << c << '\n';
        }
        total += c;
    }
    std::cout << "total " << total << '\n';
}
```

```tests
in:
/home
/shop
/home
out:
/home #1
/shop #1
/home #2
/home 2
/shop 1
total 3
---
in:
/admin
out:
/admin 404
total 0
---
in:
/help
/cart
/x
/help
out:
/help #1
/cart #1
/x 404
/help #2
/cart 1
/help 2
total 3
```

<!-- explain -->
**Teori.** `fetch_add` melakukan baca, tambah, dan tulis sebagai satu langkah yang tidak terbagi dan mengembalikan nilai **lama**, jadi menambahkan 1 memberi nomor kunjungan ini. Dengan beberapa thread permintaan, penghitung `int` biasa bisa kehilangan pembaruan; yang atomik tidak. `load` membaca nilai yang konsisten untuk ringkasannya.

**Praktik.** `std::array<std::atomic<int>, 4> counts{}` menginisialisasi setiap penghitung dengan nol.
<!-- /task -->
