---
title: Proyek mini: buku kas dengan undo
---

Program lengkap yang memakai isi bab-bab Mahir: fungsi sebagai nilai, referensi dan salinan, serta menjaga data tetap benar saat ada yang gagal. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku kas dengan undo

Kelola rekening sebuah toko kecil dan jawab perintah, satu per baris (baris kosong diabaikan). Setiap rekening adalah list perubahan bertanda; saldonya adalah jumlah semua perubahan itu.

**Perintah.**

- `open <nama> <jumlah>` membuka rekening dengan perubahan pertama `+jumlah`.
- `deposit <nama> <jumlah>` menambahkan `+jumlah`; `withdraw <nama> <jumlah>` menambahkan `-jumlah`.
- `transfer <dari> <ke> <jumlah>` menambahkan `-jumlah` ke rekening pertama dan `+jumlah` ke rekening kedua.
- `undo` membatalkan perintah terakhir yang mengubah sesuatu dan mencetak `undone <perintah itu>`, kata-katanya digabung dengan satu spasi. Beberapa `undo` berturut-turut mundur lebih jauh.
- `history <nama>` mencetak `<nama>: ` lalu perubahan beserta tandanya, digabung dengan `, `, misalnya `sari: +100, -30, +20`.
- `report` mencetak `<nama> <saldo>` untuk setiap rekening, saldo tertinggi lebih dulu dan saldo yang sama diurutkan menurut abjad, lalu `total <jumlah semua saldo>`. Jika belum ada rekening, cetak `(no accounts)`.

Perintah yang mengubah data (open, deposit, withdraw, transfer) tidak mencetak apa pun. Setelah perintah terakhir, cetak `accounts <banyak rekening>`.

**Error** mencetak satu baris, tidak mengubah apa pun, dan tidak bisa di-undo. Periksa dengan urutan ini:

1. `error: unknown command <kata>`,
2. `error: usage: <perintah dan kata-katanya>` jika banyaknya kata salah, misalnya `usage: transfer <from> <to> <amount>` atau `usage: undo`,
3. `error: bad amount <x>` jika jumlahnya bukan bilangan bulat 1 sampai 999999 yang hanya ditulis dengan angka,
4. `error: account exists <nama>` (open), `error: no account <nama>` (perintah lainnya, nama pertama lebih dulu),
5. `error: same account` jika transfer menyebut rekening yang sama dua kali,
6. `error: insufficient funds <nama>` jika withdraw atau transfer membuat saldo menjadi negatif,
7. `error: nothing to undo`.

Bangun `undo` dari snapshot: sebelum sebuah perintah mengubah apa pun, simpan salinan semua rekening bersama perintahnya, lalu `undo` mengembalikan salinan terakhir. Salinannya harus dalam (salin list-nya juga, bukan hanya map-nya), kalau tidak perubahan berikutnya ikut masuk ke salinan. Pakai alat fungsional bahasamu (map, filter, sum, sort dengan key) untuk `history` dan `report`.

```cpp starter
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <optional>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

using Accounts = std::map<std::string, std::vector<int>>; // name -> signed changes
using Error = std::optional<std::string>;

const std::map<std::string, std::pair<std::string, size_t>> COMMANDS = {
    {"open", {"open <name> <amount>", 2}},
    {"deposit", {"deposit <name> <amount>", 2}},
    {"withdraw", {"withdraw <name> <amount>", 2}},
    {"transfer", {"transfer <from> <to> <amount>", 3}},
    {"undo", {"undo", 0}},
    {"history", {"history <name>", 1}},
    {"report", {"report", 0}},
};

// a whole number from 1 to 999999 written with digits only, or -1
int amount(const std::string &text) {
    // tulis kodemu di sini
    return -1;
}

struct Ledger {
    Accounts accounts;
    std::vector<std::pair<std::string, Accounts>> undo; // command line, accounts before it

    // a copy that shares nothing with the accounts
    Accounts snapshot() const {
        // tulis kodemu di sini
        return {};
    }

    int balance(const std::string &name) const {
        // tulis kodemu di sini
        return 0;
    }

    std::vector<std::string> ranking() const {
        // tulis kodemu di sini
        return {};
    }
};

// carries out one command, adding the lines to print to out; returns an error or nothing
Error run(Ledger &ledger, const std::vector<std::string> &words, std::vector<std::string> &out) {
    // tulis kodemu di sini
    return std::nullopt;
}

int main() {
    Ledger ledger;
    std::string line;
    while (std::getline(std::cin, line)) {
        std::istringstream in(line);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        std::vector<std::string> out;
        if (auto err = run(ledger, words, out)) {
            std::cout << "error: " << *err << "\n";
            continue;
        }
        for (const auto &s : out) {
            std::cout << s << "\n";
        }
    }
    std::cout << "accounts " << ledger.accounts.size() << "\n";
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
#include <utility>
#include <vector>

using Accounts = std::map<std::string, std::vector<int>>; // name -> signed changes
using Error = std::optional<std::string>;

const std::map<std::string, std::pair<std::string, size_t>> COMMANDS = {
    {"open", {"open <name> <amount>", 2}},
    {"deposit", {"deposit <name> <amount>", 2}},
    {"withdraw", {"withdraw <name> <amount>", 2}},
    {"transfer", {"transfer <from> <to> <amount>", 3}},
    {"undo", {"undo", 0}},
    {"history", {"history <name>", 1}},
    {"report", {"report", 0}},
};

// a whole number from 1 to 999999 written with digits only, or -1
int amount(const std::string &text) {
    if (text.empty() || text.size() > 6 || !std::all_of(text.begin(), text.end(), [](char c) { return c >= '0' && c <= '9'; })) {
        return -1;
    }
    int n = std::stoi(text);
    return n >= 1 ? n : -1;
}

struct Ledger {
    Accounts accounts;
    std::vector<std::pair<std::string, Accounts>> undo; // command line, accounts before it

    // a copy that shares nothing with the accounts: copying a map of vectors copies the vectors too
    Accounts snapshot() const {
        return accounts;
    }

    int balance(const std::string &name) const {
        const auto &c = accounts.at(name);
        return std::accumulate(c.begin(), c.end(), 0);
    }

    std::vector<std::string> ranking() const {
        std::vector<std::string> names;
        for (const auto &[name, changes] : accounts) {
            names.push_back(name);
        }
        std::sort(names.begin(), names.end(), [this](const std::string &x, const std::string &y) {
            return balance(x) != balance(y) ? balance(x) > balance(y) : x < y;
        });
        return names;
    }
};

std::string signed_text(int c) {
    return (c > 0 ? "+" : "") + std::to_string(c);
}

// carries out one command, adding the lines to print to out; returns an error or nothing
Error run(Ledger &ledger, const std::vector<std::string> &words, std::vector<std::string> &out) {
    const std::string &command = words[0];
    auto found = COMMANDS.find(command);
    if (found == COMMANDS.end()) {
        return "unknown command " + command;
    }
    if (words.size() - 1 != found->second.second) {
        return "usage: " + found->second.first;
    }
    Accounts &acc = ledger.accounts;
    auto need = [&](const std::string &name) -> Error {
        if (!acc.count(name)) {
            return "no account " + name;
        }
        return std::nullopt;
    };
    if (command == "undo") {
        if (ledger.undo.empty()) {
            return "nothing to undo";
        }
        auto [line, before] = ledger.undo.back();
        ledger.undo.pop_back();
        ledger.accounts = before;
        out.push_back("undone " + line);
        return std::nullopt;
    }
    if (command == "history") {
        if (auto err = need(words[1])) {
            return err;
        }
        std::string text = words[1] + ":";
        const auto &changes = acc.at(words[1]);
        for (size_t i = 0; i < changes.size(); i++) {
            text += (i > 0 ? ", " : " ") + signed_text(changes[i]);
        }
        out.push_back(text);
        return std::nullopt;
    }
    if (command == "report") {
        if (acc.empty()) {
            out.push_back("(no accounts)");
            return std::nullopt;
        }
        int total = 0;
        for (const auto &name : ledger.ranking()) {
            out.push_back(name + " " + std::to_string(ledger.balance(name)));
            total += ledger.balance(name);
        }
        out.push_back("total " + std::to_string(total));
        return std::nullopt;
    }
    int a = amount(words.back());
    if (a < 0) {
        return "bad amount " + words.back();
    }
    Accounts before = ledger.snapshot();
    if (command == "open") {
        if (acc.count(words[1])) {
            return "account exists " + words[1];
        }
        acc[words[1]] = {a};
    } else if (command == "deposit") {
        if (auto err = need(words[1])) {
            return err;
        }
        acc[words[1]].push_back(a);
    } else if (command == "withdraw") {
        if (auto err = need(words[1])) {
            return err;
        }
        if (ledger.balance(words[1]) < a) {
            return "insufficient funds " + words[1];
        }
        acc[words[1]].push_back(-a);
    } else {
        const std::string &src = words[1], &dst = words[2];
        if (auto err = need(src)) {
            return err;
        }
        if (auto err = need(dst)) {
            return err;
        }
        if (src == dst) {
            return "same account";
        }
        if (ledger.balance(src) < a) {
            return "insufficient funds " + src;
        }
        acc[src].push_back(-a);
        acc[dst].push_back(a);
    }
    std::string line = words[0];
    for (size_t i = 1; i < words.size(); i++) {
        line += " " + words[i];
    }
    ledger.undo.emplace_back(line, before);
    return std::nullopt;
}

int main() {
    Ledger ledger;
    std::string line;
    while (std::getline(std::cin, line)) {
        std::istringstream in(line);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        std::vector<std::string> out;
        if (auto err = run(ledger, words, out)) {
            std::cout << "error: " << *err << "\n";
            continue;
        }
        for (const auto &s : out) {
            std::cout << s << "\n";
        }
    }
    std::cout << "accounts " << ledger.accounts.size() << "\n";
}
```

```tests
in:
open sari 100
open budi 50
deposit budi 70
withdraw sari 30
transfer budi sari 20
history sari
history budi
report
out:
sari: +100, -30, +20
budi: +50, +70, -20
budi 100
sari 90
total 190
accounts 2
---
in:
open ana 10
withdraw ana 11
transfer ana ana 5
transfer ana zed 5
deposit zed 1
open ana 5
deposit ana -3
deposit ana 0
withdraw  ana  4
history ana
fly away
out:
error: insufficient funds ana
error: same account
error: no account zed
error: no account zed
error: account exists ana
error: bad amount -3
error: bad amount 0
ana: +10, -4
error: unknown command fly
accounts 1
---
in:
undo
open x 5
open y 5
deposit x 10
undo
undo
report
history y
undo
report
undo
out:
error: nothing to undo
undone deposit x 10
undone open y 5
x 5
total 5
error: no account y
undone open x 5
(no accounts)
error: nothing to undo
accounts 0
---
in:
open a 7
open b 9
open c 7
transfer b c 2
report
undo extra
report now
history
transfer a b
undo
report
out:
c 9
a 7
b 7
total 23
error: usage: undo
error: usage: report
error: usage: history <name>
error: usage: transfer <from> <to> <amount>
undone transfer b c 2
b 9
a 7
c 7
total 23
accounts 3
```

<!-- explain -->
**Teori.** `undo` bisa bekerja karena setiap perubahan didahului snapshot seluruh buku kas, dan snapshot hanya aman jika tidak berbagi apa pun dengan data yang sedang dipakai. Map menyimpan referensi ke list-listnya: menyalin map saja menghasilkan map baru yang menunjuk ke list yang sama, sehingga deposit berikutnya ikut mengubah salinan "lama", dan `undo` mengembalikan keadaan yang sudah berisi perubahan itu. Salinan dalam (deep copy) juga menyalin setiap list. (Di C array berada di dalam struct, jadi menyalin struct sudah merupakan salinan dalam; di PHP array disalin saat di-assign; di Rust `clone` menyalin semua yang dimilikinya.) Ide kedua adalah memeriksa semuanya sebelum mengubah apa pun: transfer yang gagal di tengah jalan akan membuat uang hilang, jadi semua pemeriksaan dijalankan dulu dan kedua perubahan terjadi bersamaan di akhir.

**Praktik.** Ikuti urutan pemeriksaan persis seperti di daftar; tes bergantung padanya, dan itu urutan yang diharapkan pembaca (apakah ini perintah, apakah lengkap, apakah jumlahnya masuk akal, apakah rekeningnya ada, apakah uangnya cukup). Ambil snapshot sebelum perubahan pertama, tetapi simpan ke tumpukan undo hanya setelah perintahnya berhasil, supaya perintah yang gagal tidak pernah bisa di-undo. Saldo adalah `sum` dari perubahan, `history` adalah `map` dari setiap perubahan ke teks bertanda yang digabung dengan `, `, dan peringkat adalah satu pengurutan dengan dua kunci: saldo yang dinegatifkan, lalu nama.
<!-- /task -->
