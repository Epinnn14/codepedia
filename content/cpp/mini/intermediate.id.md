---
title: Proyek mini: buku nilai
---

Program lengkap yang memakai isi bab-bab Menengah: list, map, class atau struct, dan error. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku nilai

Simpan nilai-nilai sebuah kelas dan jawab perintah, satu per baris (baris kosong diabaikan).

**Perintah.**

- `add <nama> <nilai>` menambahkan nilai dari 0 sampai 100 untuk seorang siswa, dan membuat siswa itu jika baru pertama kali muncul. Tidak mencetak apa pun.
- `remove <nama>` menghapus siswa dan mencetak `removed <nama>`.
- `top <k>` mencetak `top: ` lalu nama k siswa teratas dalam peringkat, digabung dengan `, `.
- `report` mencetak satu baris per siswa, sesuai urutan peringkat: `<nama> avg <rata-rata> best <nilai tertinggi> n <banyak nilai>`.

Setelah perintah terakhir, cetak `students <banyak siswa>`.

**Peringkat.** Rata-rata tertinggi lebih dulu; rata-rata yang sama diurutkan menurut abjad nama.

**Rata-rata.** Satu angka desimal, setengah dibulatkan ke atas, hanya dengan bilangan bulat: hitung `a10 = (jumlah * 10 + n / 2) / n` dengan pembagian bilangan bulat, lalu cetak `a10 / 10`, titik, dan `a10 % 10`. Nilai 1, 2, dan 2 menghasilkan `1.7`.

**Error** mencetak satu baris, lalu program lanjut ke perintah berikutnya:

- `error: bad score <x>` jika nilainya bukan bilangan bulat dari 0 sampai 100,
- `error: no student <nama>` jika `remove` menyebut siswa yang tidak ada,
- `error: bad number <k>` jika k bukan bilangan bulat minimal 1,
- `error: usage: add <name> <score>` (atau `usage: remove <name>`, `usage: top <k>`) jika banyaknya kata dalam perintah salah,
- `error: unknown command <kata>` untuk perintah lainnya.

`top` dan `report` mencetak `(no students)` jika buku nilainya kosong.

Bangun dari tiga bagian: tipe siswa (nama, nilai, rata-rata, baris laporan), tipe buku nilai yang menyimpan siswa di dalam map, dan fungsi `run` yang menjalankan satu perintah lalu mengembalikan baris-baris untuk dicetak. Laporkan masalah sebagai error (exception, atau nilai error di Go, Rust, C, dan C++) dan cetak semuanya di satu tempat, yaitu loop utama.

```cpp starter
#include <iostream>
#include <map>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Student {
    std::string name;
    std::vector<int> scores;

    // Ten times the average, rounded half up: 85.5 is 855.
    int average10() const {
        // tulis kodemu di sini
        return 0;
    }

    std::string line() const {
        // tulis kodemu di sini
        return name;
    }
};

// Exceptions are off in this compiler, so every operation that can fail returns its error message.
using Error = std::optional<std::string>;

class Gradebook {
  public:
    Error add(const std::string &name, const std::string &text) {
        // tulis kodemu di sini
        return std::nullopt;
    }

    Error remove(const std::string &name) {
        // tulis kodemu di sini
        return std::nullopt;
    }

    std::vector<const Student *> ranking() const {
        // tulis kodemu di sini
        return {};
    }

    size_t size() const { return students_.size(); }

  private:
    std::map<std::string, Student> students_;
};

// Carries out one command, printing its lines; returns the error message if it fails.
Error run(Gradebook &book, const std::vector<std::string> &words) {
    // tulis kodemu di sini
    return std::nullopt;
}

int main() {
    Gradebook book;
    for (std::string raw; std::getline(std::cin, raw);) {
        std::istringstream in(raw);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        if (auto err = run(book, words)) {
            std::cout << "error: " << *err << '\n';
        }
    }
    std::cout << "students " << book.size() << '\n';
}
```

```cpp solution
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Student {
    std::string name;
    std::vector<int> scores;

    // Ten times the average, rounded half up: 85.5 is 855.
    int average10() const {
        int n = static_cast<int>(scores.size());
        return (std::accumulate(scores.begin(), scores.end(), 0) * 10 + n / 2) / n;
    }

    std::string line() const {
        int a = average10();
        return name + " avg " + std::to_string(a / 10) + "." + std::to_string(a % 10) + " best " +
               std::to_string(*std::max_element(scores.begin(), scores.end())) + " n " + std::to_string(scores.size());
    }
};

// Exceptions are off in this compiler, so every operation that can fail returns its error message.
using Error = std::optional<std::string>;

// the value of a short run of digits, or -1
int whole(const std::string &text) {
    if (text.empty() || text.size() > 6 || !std::all_of(text.begin(), text.end(), [](unsigned char c) { return std::isdigit(c); })) {
        return -1;
    }
    return std::stoi(text);
}

class Gradebook {
  public:
    Error add(const std::string &name, const std::string &text) {
        int score = whole(text);
        if (score < 0 || score > 100) {
            return "bad score " + text;
        }
        auto [it, added] = students_.try_emplace(name, Student{name, {}});
        it->second.scores.push_back(score);
        return std::nullopt;
    }

    Error remove(const std::string &name) {
        if (students_.erase(name) == 0) {
            return "no student " + name;
        }
        return std::nullopt;
    }

    std::vector<const Student *> ranking() const {
        std::vector<const Student *> all;
        for (const auto &[name, s] : students_) {
            all.push_back(&s);
        }
        std::stable_sort(all.begin(), all.end(), [](const Student *a, const Student *b) { return a->average10() > b->average10(); });
        return all; // the map is sorted by name, and the stable sort keeps that order for equal averages
    }

    size_t size() const { return students_.size(); }

  private:
    std::map<std::string, Student> students_;
};

// Carries out one command, printing its lines; returns the error message if it fails.
Error run(Gradebook &book, const std::vector<std::string> &words) {
    const std::string &command = words[0];
    size_t args = words.size() - 1;
    if (command == "add") {
        return args == 2 ? book.add(words[1], words[2]) : Error("usage: add <name> <score>");
    }
    if (command == "remove") {
        if (args != 1) {
            return "usage: remove <name>";
        }
        if (auto err = book.remove(words[1])) {
            return err;
        }
        std::cout << "removed " << words[1] << '\n';
        return std::nullopt;
    }
    if (command == "top") {
        if (args != 1) {
            return "usage: top <k>";
        }
        int k = whole(words[1]);
        if (k < 1) {
            return "bad number " + words[1];
        }
        auto ranked = book.ranking();
        if (ranked.empty()) {
            std::cout << "(no students)\n";
            return std::nullopt;
        }
        std::cout << "top: ";
        for (size_t i = 0; i < ranked.size() && i < static_cast<size_t>(k); ++i) {
            std::cout << (i > 0 ? ", " : "") << ranked[i]->name;
        }
        std::cout << '\n';
        return std::nullopt;
    }
    if (command == "report") {
        auto ranked = book.ranking();
        if (ranked.empty()) {
            std::cout << "(no students)\n";
        }
        for (const Student *s : ranked) {
            std::cout << s->line() << '\n';
        }
        return std::nullopt;
    }
    return "unknown command " + command;
}

int main() {
    Gradebook book;
    for (std::string raw; std::getline(std::cin, raw);) {
        std::istringstream in(raw);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        if (auto err = run(book, words)) {
            std::cout << "error: " << *err << '\n';
        }
    }
    std::cout << "students " << book.size() << '\n';
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Teori.** Setiap bagian punya satu tugas. Siswa tahu nilai-nilainya sendiri dan cara mendeskripsikan dirinya, jadi aturan pembulatan rata-rata hanya ada di satu method. Buku nilai memiliki map dari nama ke siswa: menambah berarti mencari atau membuat siswanya, menghapus berarti memeriksa namanya ada, dan peringkat adalah pengurutan dengan dua kunci (rata-rata menurun, lalu nama menaik). `run` adalah satu-satunya bagian yang tahu kata-kata perintah, dan ia tidak pernah mencetak error sendiri: ia melaporkannya, lalu loop utama mengubah setiap error menjadi baris `error:`. Karena itu satu perintah yang salah tidak pernah menghentikan program.

**Praktik.** Periksa banyaknya kata sebelum memakainya, dan pastikan nilai hanya berisi angka sebelum diubah menjadi bilangan, supaya `abc` atau `-5` menjadi error yang rapi, bukan crash. Simpan rata-rata sebagai bilangan bulat `a10` sampai saat dicetak; membagi dengan desimal lalu memformatnya membulatkan secara berbeda di tiap bahasa. Untuk peringkat, urutkan berdasarkan rata-rata yang dinegatifkan (atau bandingkan rata-ratanya dengan urutan terbalik), lalu berdasarkan nama.
<!-- /task -->
