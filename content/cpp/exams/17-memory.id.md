---
title: Ujian: Memori, referensi, dan penyalinan
---

<!-- quiz -->
1. Apa yang dilakukan `std::move(a)` dengan sendirinya?
   - [x] Menandai a agar bisa dipindahkan; pemindahan terjadi saat diberikan atau diteruskan
   - [ ] Menghapus a
   - [ ] Menyalin a
   > Ia adalah cast ke rvalue reference.
2. Smart pointer mana yang punya tepat satu pemilik?
   - [x] `std::unique_ptr`
   - [ ] `std::shared_ptr`
   - [ ] `std::weak_ptr`
   > Ia bisa dipindahkan, tidak bisa disalin.
3. Mengapa referensi yang menggantung berbahaya?
   - [x] Ia merujuk ke objek yang sudah tidak ada
   - [ ] Lambat
   - [ ] Tidak bisa dicetak
   > Memakainya adalah undefined behaviour.
<!-- /quiz -->

<!-- task -->
## Stack berantai dengan unique_ptr

Implementasikan stack berisi int sebagai linked list dari node yang dimiliki `std::unique_ptr<Node>` (setiap node memiliki node berikutnya). Sediakan `push`, `pop` yang mengembalikan `std::optional<int>`, `peek` yang mengembalikan `std::optional<int>`, dan `size`. Setiap baris masukan berupa `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <ukuran>`. Tanpa `new` atau `delete`.

```cpp starter
#include <iostream>
#include <memory>
#include <optional>
#include <string>

class Stack {
    struct Node {
        int value;
        std::unique_ptr<Node> next;
    };

  public:
    // tulis kodemu di sini

  private:
    std::unique_ptr<Node> top_;
    std::size_t size_ = 0;
};

int main() {
    std::string cmd;
    while (std::cin >> cmd) {
        if (cmd == "push") {
            int v;
            std::cin >> v;
        }
    }
    std::cout << "left 0\n";
}
```

```cpp solution
#include <iostream>
#include <memory>
#include <optional>
#include <string>
#include <utility>

class Stack {
    struct Node {
        int value;
        std::unique_ptr<Node> next;
    };

  public:
    void push(int value) {
        top_ = std::make_unique<Node>(Node{value, std::move(top_)});
        ++size_;
    }

    std::optional<int> pop() {
        if (!top_) {
            return std::nullopt;
        }
        int value = top_->value;
        top_ = std::move(top_->next); // the old top node is destroyed here
        --size_;
        return value;
    }

    std::optional<int> peek() const {
        return top_ ? std::optional<int>(top_->value) : std::nullopt;
    }

    std::size_t size() const {
        return size_;
    }

  private:
    std::unique_ptr<Node> top_;
    std::size_t size_ = 0;
};

int main() {
    Stack s;
    std::string cmd;
    while (std::cin >> cmd) {
        if (cmd == "push") {
            int v;
            std::cin >> v;
            s.push(v);
        } else if (cmd == "pop") {
            auto v = s.pop();
            v ? std::cout << "popped " << *v << '\n' : std::cout << "empty\n";
        } else {
            auto v = s.peek();
            v ? std::cout << "peeked " << *v << '\n' : std::cout << "empty\n";
        }
    }
    std::cout << "left " << s.size() << '\n';
}
```

```tests
in:
push 1
push 2
peek
pop
pop
pop
out:
peeked 2
popped 2
popped 1
empty
left 0
---
in:
peek
push 5
push 6
push 7
pop
out:
empty
popped 7
left 2
---
in:
push -3
out:
left 1
```

<!-- explain -->
**Teori.** Setiap node memiliki node berikutnya lewat `std::unique_ptr`, sehingga menghancurkan node teratas menghancurkan seluruh rantai dan tidak ada yang bocor. `push` memindahkan top lama ke `next` milik node baru; `pop` menyimpan nilainya, lalu memindahkan `next` ke `top_`, yang menghancurkan node lama secara otomatis. Kepemilikan berpindah; tidak ada yang pernah disalin.

**Praktik.** `std::optional<int>` menggantikan kasus khusus "kosong" tanpa nilai penanda.
<!-- /task -->

<!-- task -->
## Playlist bersama

Dua pengguna berbagi satu playlist melalui `std::shared_ptr<std::vector<std::string>>`; setiap pengguna memegang salinan `shared_ptr`. Setiap baris masukan berupa `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `owners <use_count>`.

```cpp starter
#include <algorithm>
#include <iostream>
#include <memory>
#include <string>
#include <vector>

int main() {
    auto playlist = std::make_shared<std::vector<std::string>>();
    // tulis kodemu di sini
    std::cout << "owners " << playlist.use_count() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <memory>
#include <string>
#include <vector>

int main() {
    auto playlist = std::make_shared<std::vector<std::string>>();
    auto a = playlist, b = playlist;
    std::string user, cmd;
    while (std::cin >> user >> cmd) {
        std::string song;
        std::getline(std::cin, song); // the rest of this line
        if (!song.empty() && song[0] == ' ') {
            song.erase(0, 1);
        }
        auto &list = *(user == "a" ? a : b);
        if (cmd == "add") {
            list.push_back(song);
        } else if (cmd == "remove") {
            auto it = std::ranges::find(list, song);
            if (it == list.end()) {
                std::cout << "not found\n";
            } else {
                list.erase(it);
            }
        } else {
            std::cout << user << ": ";
            if (list.empty()) {
                std::cout << "empty";
            }
            for (std::size_t i = 0; i < list.size(); ++i) {
                std::cout << (i ? ", " : "") << list[i];
            }
            std::cout << '\n';
        }
    }
    std::cout << "owners " << playlist.use_count() << '\n';
}
```

```tests
in:
a add Bengawan Solo
b add Rayuan Pulau Kelapa
a show
out:
a: Bengawan Solo, Rayuan Pulau Kelapa
owners 3
---
in:
b show
a remove X
out:
b: empty
not found
owners 3
---
in:
a add x
b remove x
a show
b add y
b add y
a remove y
b show
out:
a: empty
b: y
owners 3
```

<!-- explain -->
**Teori.** Menyalin `std::shared_ptr` berbagi vector yang sama dan menaikkan jumlah pemilik: yang asli ditambah `a` dan `b` menjadi 3. Perubahan lewat pengguna mana pun terlihat oleh keduanya karena hanya ada satu vector. Tanpa shared pointer, menyalin vector akan memberi setiap pengguna playlist yang mandiri.

**Praktik.** Setelah `>>` membaca user dan perintah, `std::getline` membaca sisa baris yang sama (kosong untuk `show`), sehingga judul lagu boleh berisi spasi; membuang spasi di depannya memberi judulnya.
<!-- /task -->
