---
title: Ujian: List, array, dan tuple
---

<!-- quiz -->
1. Apa yang dihapus `v.erase(v.begin() + 1)`?
   - [x] Elemen di indeks 1
   - [ ] Elemen pertama
   - [ ] Semua setelah indeks 1
   > Elemen setelahnya bergeser ke kiri.
2. Algoritma mana yang mempertahankan urutan asli elemen yang sama?
   - [x] `std::stable_sort`
   - [ ] `std::sort`
   - [ ] `std::unique`
   > std::sort tidak menjanjikan hal itu.
3. Apa yang dilakukan `std::unique` sendirian?
   - [x] Memindahkan duplikat berurutan ke akhir dan mengembalikan tempat mereka dimulai
   - [ ] Menghapus semua duplikat
   - [ ] Mengurutkan
   > Lanjutkan dengan erase.
<!-- /quiz -->

<!-- task -->
## Papan peringkat

Setiap baris berisi `nama skor`. Cetak pemain terurut berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat (1, 2, 2, 4).

```cpp starter
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Player {
    std::string name;
    int score;
};

int main() {
    std::vector<Player> players;
    Player p;
    while (std::cin >> p.name >> p.score) {
        players.push_back(p);
    }
    // tulis kodemu di sini
    std::cout << players.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Player {
    std::string name;
    int score;
};

int main() {
    std::vector<Player> players;
    Player p;
    while (std::cin >> p.name >> p.score) {
        players.push_back(p);
    }
    std::ranges::sort(players, [](const Player &a, const Player &b) {
        return a.score != b.score ? a.score > b.score : a.name < b.name;
    });
    std::size_t rank = 0;
    for (std::size_t i = 0; i < players.size(); ++i) {
        if (i == 0 || players[i].score != players[i - 1].score) {
            rank = i + 1;
        }
        std::cout << rank << ". " << players[i].name << ' ' << players[i].score << '\n';
    }
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Teori.** Lambda pembanding mengembalikan `true` ketika `a` harus berada lebih dulu: skor lebih tinggi dulu, lalu nama yang lebih kecil. Peringkat bersama ("competition ranking") hanya berubah ketika skornya berbeda dari pemain sebelumnya, lalu melompat ke posisi `i + 1`.

**Praktik.** `std::ranges::sort` menerima seluruh container; tidak perlu `begin()`/`end()`.
<!-- /task -->

<!-- task -->
## Putar dan jendela

Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang diputar ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 angka berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai angka yang dipisah spasi.

```cpp starter
#include <algorithm>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

int main() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::vector<long> nums;
    for (long x; in >> x;) {
        nums.push_back(x);
    }
    std::size_t k;
    std::cin >> k;
    // tulis kodemu di sini
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

int main() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::vector<long> nums;
    for (long x; in >> x;) {
        nums.push_back(x);
    }
    std::size_t k;
    std::cin >> k;

    std::vector<long> rotated = nums;
    if (!rotated.empty()) {
        std::ranges::rotate(rotated, rotated.begin() + k % rotated.size());
    }
    for (std::size_t i = 0; i < rotated.size(); ++i) {
        std::cout << (i ? " " : "") << rotated[i];
    }
    std::cout << '\n';
    if (nums.size() < 3) {
        std::cout << "too short\n";
    } else {
        long best = nums[0] + nums[1] + nums[2];
        for (std::size_t i = 1; i + 2 < nums.size(); ++i) {
            best = std::max(best, nums[i] + nums[i + 1] + nums[i + 2]);
        }
        std::cout << best << '\n';
    }
}
```

```tests
in:
1 2 3 4 5
2
out:
3 4 5 1 2
12
---
in:
4 -1
5
out:
-1 4
too short
---
in:
-3 -2 -9 -1
4
out:
-3 -2 -9 -1
-12
```

<!-- explain -->
**Teori.** `std::ranges::rotate(v, tengah)` memindahkan `tengah` ke depan di tempat; `k % size` menangani `k` yang lebih besar dari list-nya, dan list kosong dilewati karena `% 0` tidak terdefinisi. Loop jendela memulai `best` dari jendela pertama, bukan 0, sehingga input yang semuanya negatif tetap benar.

**Praktik.** Salin sebelum memutar agar jumlah jendela memakai urutan asli.
<!-- /task -->
