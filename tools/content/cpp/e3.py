import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

exam(L, 'collections', [
  Q(('What does `v.erase(v.begin() + 1)` remove?', 'Apa yang dihapus `v.erase(v.begin() + 1)`?'),
    [('The element at index 1', 'Elemen di indeks 1'), ('The first element', 'Elemen pertama'), ('Everything after index 1', 'Semua setelah indeks 1')], 0,
    ('Later elements shift left.', 'Elemen setelahnya bergeser ke kiri.')),
  Q(('Which algorithm keeps equal elements in their original order?', 'Algoritma mana yang mempertahankan urutan asli elemen yang sama?'),
    [('`std::stable_sort`', '`std::stable_sort`'), ('`std::sort`', '`std::sort`'), ('`std::unique`', '`std::unique`')], 0,
    ('std::sort makes no such promise.', 'std::sort tidak menjanjikan hal itu.')),
  Q(('What does `std::unique` do on its own?', 'Apa yang dilakukan `std::unique` sendirian?'),
    [('Moves consecutive duplicates to the end and returns where they start', 'Memindahkan duplikat berurutan ke akhir dan mengembalikan tempat mereka dimulai'), ('Deletes all duplicates', 'Menghapus semua duplikat'), ('Sorts', 'Mengurutkan')], 0,
    ('Follow it with erase.', 'Lanjutkan dengan erase.')),
], [
  T(('Leaderboard', 'Papan peringkat'),
    ('''
    Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).
    ''', '''
    Setiap baris berisi `nama skor`. Cetak pemain terurut berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat (1, 2, 2, 4).
    '''),
    X(r'''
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
        @TODO@
        std::cout << players.size() << '\n';
    }
    '''),
    X(r'''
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
        std::ranges::sort(players, [](const Player& a, const Player& b) {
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
    '''),
    [('ana 80\nbudi 95\ncici 80\ndedi 70\n', '1. budi 95\n2. ana 80\n2. cici 80\n4. dedi 70\n'), ('solo 10\n', '1. solo 10\n'), ('z 5\ny 5\nx 5\n', '1. x 5\n1. y 5\n1. z 5\n')],
    ('''
    **Theory.** The comparison lambda returns `true` when `a` should come first: higher score first, then smaller name. Shared ranks ("competition ranking") change only when the score differs from the previous player, and then jump to position `i + 1`.

    **Practice.** `std::ranges::sort` takes the whole container; no `begin()`/`end()` needed.
    ''', '''
    **Teori.** Lambda pembanding mengembalikan `true` ketika `a` harus berada lebih dulu: skor lebih tinggi dulu, lalu nama yang lebih kecil. Peringkat bersama ("competition ranking") hanya berubah ketika skornya berbeda dari pemain sebelumnya, lalu melompat ke posisi `i + 1`.

    **Praktik.** `std::ranges::sort` menerima seluruh container; tidak perlu `begin()`/`end()`.
    ''')),
  T(('Rotate and window', 'Putar dan jendela'),
    ('''
    The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.
    ''', '''
    Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang diputar ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 angka berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai angka yang dipisah spasi.
    '''),
    X(r'''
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
        @TODO@
    }
    '''),
    X(r'''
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
    '''),
    [('1 2 3 4 5\n2\n', '3 4 5 1 2\n12\n'), ('4 -1\n5\n', '-1 4\ntoo short\n'), ('-3 -2 -9 -1\n4\n', '-3 -2 -9 -1\n-12\n')],
    ('''
    **Theory.** `std::ranges::rotate(v, middle)` moves `middle` to the front in place; `k % size` handles `k` larger than the list, and an empty list is skipped because `% 0` is undefined. The window loop starts `best` from the first window rather than 0, so all-negative inputs still work.

    **Practice.** Copy before rotating so the window sums use the original order.
    ''', '''
    **Teori.** `std::ranges::rotate(v, tengah)` memindahkan `tengah` ke depan di tempat; `k % size` menangani `k` yang lebih besar dari list-nya, dan list kosong dilewati karena `% 0` tidak terdefinisi. Loop jendela memulai `best` dari jendela pertama, bukan 0, sehingga input yang semuanya negatif tetap benar.

    **Praktik.** Salin sebelum memutar agar jumlah jendela memakai urutan asli.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('What does `++counts[word]` do for a new word?', 'Apa yang dilakukan `++counts[word]` untuk kata baru?'),
    [('Inserts it with 0, then increments to 1', 'Menyisipkannya dengan 0, lalu menaikkan menjadi 1'), ('Fails', 'Gagal'), ('Nothing', 'Tidak ada')], 0,
    ('operator[] creates missing entries.', 'operator[] membuat entri yang belum ada.')),
  Q(('Which container gives sorted unique values?', 'Container mana yang memberi nilai unik terurut?'),
    [('`std::set`', '`std::set`'), ('`std::unordered_set`', '`std::unordered_set`'), ('`std::vector`', '`std::vector`')], 0,
    ('unordered_set has no order.', 'unordered_set tidak punya urutan.')),
  Q(('How do you check for a key without inserting it?', 'Bagaimana memeriksa kunci tanpa menyisipkannya?'),
    [('`m.contains(k)` or `m.find(k) != m.end()`', '`m.contains(k)` atau `m.find(k) != m.end()`'), ('`m[k]`', '`m[k]`'), ('`m.at(k)` always', 'Selalu `m.at(k)`')], 0,
    ('at stops the program here if the key is missing.', 'at menghentikan program di sini jika kuncinya tidak ada.')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>`, ties broken alphabetically. Print fewer if there are fewer distinct words.
    ''', '''
    Baca seluruh teks. Hitung kata tanpa membedakan besar kecil huruf, dengan kata berupa deretan huruf ASCII (selain huruf memisahkan kata). Cetak 3 yang paling sering sebagai `<kata> <jumlah>`, seri diputus menurut abjad. Cetak lebih sedikit jika kata berbeda lebih sedikit.
    '''),
    X(r'''
    #include <algorithm>
    #include <cctype>
    #include <iostream>
    #include <map>
    #include <string>
    #include <vector>

    int main() {
        std::map<std::string, int> counts;
        @TODO@
        std::cout << counts.size() << '\n';
    }
    '''),
    X(r'''
    #include <algorithm>
    #include <cctype>
    #include <iostream>
    #include <map>
    #include <string>
    #include <vector>

    int main() {
        std::map<std::string, int> counts;
        std::string word;
        char c;
        while (std::cin.get(c)) {
            auto u = static_cast<unsigned char>(c);
            if (std::isalpha(u)) {
                word += static_cast<char>(std::tolower(u));
            } else if (!word.empty()) {
                ++counts[word];
                word.clear();
            }
        }
        if (!word.empty()) {
            ++counts[word];
        }
        std::vector<std::pair<std::string, int>> top(counts.begin(), counts.end());
        std::ranges::stable_sort(top, [](const auto& a, const auto& b) { return a.second > b.second; });
        for (std::size_t i = 0; i < top.size() && i < 3; ++i) {
            std::cout << top[i].first << ' ' << top[i].second << '\n';
        }
    }
    '''),
    [('the cat and the hat. The END\n', 'the 3\nand 1\ncat 1\n'), ('Go go GO!\nrust\n', 'go 3\nrust 1\n'), ("it's a dog-eat-dog world, a dog's world\n", 'dog 3\na 2\ns 2\n')],
    ('''
    **Theory.** `std::cin.get(c)` reads every character, including spaces and punctuation, so letters can be collected into words by hand. `std::map` keeps words alphabetical; copying the pairs into a vector and `stable_sort`-ing by count keeps that alphabetical order among ties.

    **Practice.** Count the last word if the text does not end with a separator.
    ''', '''
    **Teori.** `std::cin.get(c)` membaca setiap karakter, termasuk spasi dan tanda baca, sehingga huruf bisa dikumpulkan menjadi kata secara manual. `std::map` menjaga kata tetap menurut abjad; menyalin pasangannya ke vector lalu `stable_sort` berdasarkan jumlah mempertahankan urutan abjad itu di antara yang seri.

    **Praktik.** Hitung kata terakhir jika teksnya tidak diakhiri pemisah.
    ''')),
  T(('Class overlap', 'Irisan kelas'),
    ('''
    The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use `std::set` and the set algorithms.
    ''', '''
    Baris pertama mendaftar siswa di kelas A, baris kedua di kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing berisi nama terurut yang dipisah `, `, atau `-` ketika kosong. Pakai `std::set` dan algoritma set.
    '''),
    X(r'''
    #include <algorithm>
    #include <iostream>
    #include <iterator>
    #include <set>
    #include <sstream>
    #include <string>
    #include <vector>

    std::set<std::string> read_set() {
        std::string line;
        std::getline(std::cin, line);
        std::istringstream in(line);
        std::set<std::string> s;
        for (std::string w; in >> w;) {
            s.insert(w);
        }
        return s;
    }

    int main() {
        auto a = read_set();
        auto b = read_set();
        @TODO@
        std::cout << a.size() << ' ' << b.size() << '\n';
    }
    '''),
    X(r'''
    #include <algorithm>
    #include <iostream>
    #include <iterator>
    #include <set>
    #include <sstream>
    #include <string>
    #include <vector>

    std::set<std::string> read_set() {
        std::string line;
        std::getline(std::cin, line);
        std::istringstream in(line);
        std::set<std::string> s;
        for (std::string w; in >> w;) {
            s.insert(w);
        }
        return s;
    }

    void show(const std::string& label, const std::vector<std::string>& names) {
        std::cout << label << ": ";
        if (names.empty()) {
            std::cout << '-';
        }
        for (std::size_t i = 0; i < names.size(); ++i) {
            std::cout << (i ? ", " : "") << names[i];
        }
        std::cout << '\n';
    }

    int main() {
        auto a = read_set();
        auto b = read_set();
        std::vector<std::string> both, only_a, only_b;
        std::ranges::set_intersection(a, b, std::back_inserter(both));
        std::ranges::set_difference(a, b, std::back_inserter(only_a));
        std::ranges::set_difference(b, a, std::back_inserter(only_b));
        show("both", both);
        show("only A", only_a);
        show("only B", only_b);
    }
    '''),
    [('ana budi cici\ncici dedi ana\n', 'both: ana, cici\nonly A: budi\nonly B: dedi\n'), ('x x y\ny\n', 'both: y\nonly A: x\nonly B: -\n'), ('\nzed amy\n', 'both: -\nonly A: -\nonly B: amy, zed\n')],
    ('''
    **Theory.** A `std::set` drops repeats and keeps names sorted, which is exactly what the set algorithms need: they walk two sorted ranges once. `std::back_inserter` appends each result to a vector.

    **Practice.** One `show` helper formats all three lines, including the empty case.
    ''', '''
    **Teori.** `std::set` membuang pengulangan dan menjaga nama tetap terurut, persis yang dibutuhkan algoritma set: keduanya menelusuri dua rentang terurut sekali saja. `std::back_inserter` menambahkan setiap hasil ke sebuah vector.

    **Praktik.** Satu fungsi bantu `show` memformat ketiga baris, termasuk kasus kosong.
    ''')),
])

exam(L, 'oop', [
  Q(('What is a member initialiser list?', 'Apa itu member initializer list?'),
    [('`: a_(x), b_(y)` after the constructor signature, initialising members', '`: a_(x), b_(y)` setelah signature konstruktor, untuk menginisialisasi member'), ('A list of methods', 'Daftar method'), ('A vector', 'Sebuah vector')], 0,
    ('Members are initialised before the body runs.', 'Member diinisialisasi sebelum badan konstruktor berjalan.')),
  Q(('Why make data members private?', 'Mengapa member data dibuat privat?'),
    [('So only the class\'s methods can change them and keep the rules', 'Agar hanya method class itu yang bisa mengubahnya dan menjaga aturannya'), ('For speed', 'Demi kecepatan'), ('It is required', 'Diwajibkan')], 0,
    ('Encapsulation protects invariants.', 'Enkapsulasi melindungi invarian.')),
  Q(('When does a destructor run for a local object?', 'Kapan destruktor berjalan untuk objek lokal?'),
    [('When it goes out of scope', 'Ketika keluar dari cakupan'), ('At program start', 'Saat program mulai'), ('Only if called', 'Hanya jika dipanggil')], 0,
    ('This is what RAII relies on.', 'Inilah yang diandalkan RAII.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Write `class Account` with a private owner and balance, a constructor taking the owner, `void deposit(long)`, `bool withdraw(long)` (returns false and changes nothing when funds are short), and const getters. The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.
    ''', '''
    Tulis `class Account` dengan pemilik dan saldo yang privat, konstruktor yang menerima pemilik, `void deposit(long)`, `bool withdraw(long)` (mengembalikan false dan tidak mengubah apa pun ketika dana kurang), serta getter const. Baris pertama masukan adalah pemiliknya; setiap baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.
    '''),
    X(r'''
    #include <iostream>
    #include <string>

    class Account {
    public:
        @TODO@
    };

    int main() {
        std::string owner;
        std::cin >> owner;
        std::cout << owner << ": 0\n";
    }
    '''),
    X(r'''
    #include <iostream>
    #include <string>
    #include <utility>

    class Account {
    public:
        explicit Account(std::string owner) : owner_(std::move(owner)) {}

        void deposit(long amount) {
            balance_ += amount;
        }

        bool withdraw(long amount) {
            if (amount > balance_) {
                return false;
            }
            balance_ -= amount;
            return true;
        }

        long balance() const {
            return balance_;
        }
        const std::string& owner() const {
            return owner_;
        }

    private:
        std::string owner_;
        long balance_ = 0;
    };

    int main() {
        std::string owner;
        std::cin >> owner;
        Account acc(owner);
        std::string cmd;
        long n;
        while (std::cin >> cmd >> n) {
            bool ok = true;
            if (cmd == "deposit") {
                acc.deposit(n);
            } else {
                ok = acc.withdraw(n);
            }
            if (ok) {
                std::cout << "ok " << acc.balance() << '\n';
            } else {
                std::cout << "error: insufficient funds (" << acc.balance() << ")\n";
            }
        }
        std::cout << acc.owner() << ": " << acc.balance() << '\n';
    }
    '''),
    [('Nina\ndeposit 100\nwithdraw 30\nwithdraw 100\n', 'ok 100\nok 70\nerror: insufficient funds (70)\nNina: 70\n'), ('Budi\n', 'Budi: 0\n'), ('Sari\nwithdraw 1\ndeposit 5\nwithdraw 5\n', 'error: insufficient funds (0)\nok 5\nok 0\nSari: 0\n')],
    ('''
    **Theory.** Private members mean the balance can only change through `deposit` and `withdraw`, so the "never negative" rule cannot be bypassed. Getters are `const` because they only read. The member initialiser list sets `owner_` before the constructor body, and `balance_ = 0` gives a default in the class itself.

    **Practice.** `std::string` compares with `==` directly.
    ''', '''
    **Teori.** Member privat berarti saldo hanya bisa berubah lewat `deposit` dan `withdraw`, sehingga aturan "tidak pernah negatif" tidak bisa dilewati. Getter bersifat `const` karena hanya membaca. Member initializer list mengatur `owner_` sebelum badan konstruktor, dan `balance_ = 0` memberi nilai bawaan di dalam class itu sendiri.

    **Praktik.** `std::string` langsung dibandingkan dengan `==`.
    ''')),
  T(('Money type', 'Tipe uang'),
    ('''
    Write a class `Money` holding rupiah as a `long`, with `operator+`, `operator*` by an integer, a defaulted `operator<=>`, and `operator<<` that prints `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.
    ''', '''
    Tulis class `Money` yang menyimpan rupiah sebagai `long`, dengan `operator+`, `operator*` dengan integer, `operator<=>` bawaan, dan `operator<<` yang mencetak `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris masukan berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah>` dan `max <baris terbesar>`.
    '''),
    X(r'''
    #include <compare>
    #include <iostream>
    #include <string>

    class Money {
    public:
        explicit Money(long rupiah = 0) : rupiah_(rupiah) {}
        @TODO@

    private:
        long rupiah_;
    };

    int main() {
        long price, qty;
        while (std::cin >> price >> qty) {
            std::cout << price * qty << '\n';
        }
    }
    '''),
    X(r'''
    #include <compare>
    #include <iostream>
    #include <string>

    class Money {
    public:
        explicit Money(long rupiah = 0) : rupiah_(rupiah) {}

        Money operator+(Money other) const {
            return Money(rupiah_ + other.rupiah_);
        }
        Money operator*(long n) const {
            return Money(rupiah_ * n);
        }
        auto operator<=>(const Money&) const = default;

        friend std::ostream& operator<<(std::ostream& out, Money m) {
            std::string digits = std::to_string(m.rupiah_), grouped;
            for (std::size_t i = 0; i < digits.size(); ++i) {
                if (i > 0 && (digits.size() - i) % 3 == 0) {
                    grouped += '.';
                }
                grouped += digits[i];
            }
            return out << "Rp" << grouped;
        }

    private:
        long rupiah_;
    };

    int main() {
        long price, qty;
        Money total, best;
        while (std::cin >> price >> qty) {
            Money line = Money(price) * qty;
            std::cout << qty << " x " << Money(price) << " = " << line << '\n';
            total = total + line;
            if (best < line) {
                best = line;
            }
        }
        std::cout << "total " << total << '\n' << "max " << best << '\n';
    }
    '''),
    [('12500 3\n5000 2\n', '3 x Rp12.500 = Rp37.500\n2 x Rp5.000 = Rp10.000\ntotal Rp47.500\nmax Rp37.500\n'), ('1250000 1\n', '1 x Rp1.250.000 = Rp1.250.000\ntotal Rp1.250.000\nmax Rp1.250.000\n'), ('999 1\n1 1000\n', '1 x Rp999 = Rp999\n1000 x Rp1 = Rp1.000\ntotal Rp1.999\nmax Rp1.000\n')],
    ('''
    **Theory.** Operators make a small value type read naturally: `Money(price) * qty`, `total + line`, `best < line`. The defaulted `operator<=>` compares by the single member. `operator<<` is a `friend` so it can read the private amount, and it returns the stream so calls can be chained.

    **Practice.** Inserting a `.` whenever the number of remaining digits is a multiple of three groups the thousands.
    ''', '''
    **Teori.** Operator membuat tipe nilai kecil terbaca alami: `Money(price) * qty`, `total + line`, `best < line`. `operator<=>` bawaan membandingkan berdasarkan satu-satunya member. `operator<<` adalah `friend` agar bisa membaca jumlah yang privat, dan ia mengembalikan stream agar pemanggilan bisa dirangkai.

    **Praktik.** Menyisipkan `.` setiap kali jumlah digit yang tersisa merupakan kelipatan tiga mengelompokkan ribuan.
    ''')),
])

exam(L, 'interfaces', [
  Q(('What makes a class abstract?', 'Apa yang membuat sebuah class menjadi abstrak?'),
    [('At least one pure virtual function (`= 0`)', 'Setidaknya satu fungsi virtual murni (`= 0`)'), ('The abstract keyword', 'Kata kunci abstract'), ('Private members', 'Member privat')], 0,
    ('It cannot be instantiated.', 'Ia tidak bisa dibuat objeknya.')),
  Q(('Why store derived objects as `std::unique_ptr<Base>` in a vector?', 'Mengapa objek turunan disimpan sebagai `std::unique_ptr<Base>` di vector?'),
    [('Different derived types can share one container and are deleted automatically', 'Tipe turunan yang berbeda bisa berbagi satu container dan dihapus otomatis'), ('It is faster than values', 'Lebih cepat daripada nilai'), ('Required by virtual', 'Diwajibkan oleh virtual')], 0,
    ('Storing Base by value would slice the objects.', 'Menyimpan Base sebagai nilai akan memotong objeknya.')),
  Q(('What does `template <std::integral T>` mean?', 'Apa arti `template <std::integral T>`?'),
    [('T must be an integer type', 'T harus bertipe integer'), ('T is an int variable', 'T adalah variabel int'), ('Any T', 'T apa saja')], 0,
    ('A standard concept from <concepts>.', 'Concept standar dari <concepts>.')),
], [
  T(('Priced items', 'Barang berharga'),
    ('''
    Write an abstract class `Priced` with pure virtual `long price() const` and `std::string label() const`, and a non-virtual `std::string line() const` returning `<label>: <price>`. Derive `Food` (label is the name) and `Ticket` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them as `std::vector<std::unique_ptr<Priced>>`, print each `line()`, then `total <sum>`.
    ''', '''
    Tulis class abstrak `Priced` dengan virtual murni `long price() const` dan `std::string label() const`, serta `std::string line() const` yang bukan virtual dan mengembalikan `<label>: <harga>`. Turunkan `Food` (label adalah namanya) dan `Ticket` (label `<acara> x<kursi>`, harga kursi × each). Baris masukan berupa `food NAMA HARGA` atau `ticket ACARA KURSI EACH`. Simpan sebagai `std::vector<std::unique_ptr<Priced>>`, cetak setiap `line()`, lalu `total <jumlah>`.
    '''),
    X(r'''
    #include <iostream>
    #include <memory>
    #include <string>
    #include <vector>

    class Priced {
    public:
        virtual ~Priced() = default;
        @TODO@
    };

    int main() {
        std::vector<std::unique_ptr<Priced>> items;
        std::string kind;
        while (std::cin >> kind) {
            std::string rest;
            std::getline(std::cin, rest);
        }
        std::cout << "total 0\n";
    }
    '''),
    X(r'''
    #include <iostream>
    #include <memory>
    #include <string>
    #include <vector>

    class Priced {
    public:
        virtual ~Priced() = default;
        virtual long price() const = 0;
        virtual std::string label() const = 0;
        std::string line() const {
            return label() + ": " + std::to_string(price());
        }
    };

    class Food : public Priced {
    public:
        Food(std::string name, long price) : name_(std::move(name)), price_(price) {}
        long price() const override {
            return price_;
        }
        std::string label() const override {
            return name_;
        }

    private:
        std::string name_;
        long price_;
    };

    class Ticket : public Priced {
    public:
        Ticket(std::string event, long seats, long each) : event_(std::move(event)), seats_(seats), each_(each) {}
        long price() const override {
            return seats_ * each_;
        }
        std::string label() const override {
            return event_ + " x" + std::to_string(seats_);
        }

    private:
        std::string event_;
        long seats_, each_;
    };

    int main() {
        std::vector<std::unique_ptr<Priced>> items;
        std::string kind, name;
        while (std::cin >> kind >> name) {
            long a, b;
            if (kind == "food") {
                std::cin >> a;
                items.push_back(std::make_unique<Food>(name, a));
            } else {
                std::cin >> a >> b;
                items.push_back(std::make_unique<Ticket>(name, a, b));
            }
        }
        long total = 0;
        for (const auto& item : items) {
            std::cout << item->line() << '\n';
            total += item->price();
        }
        std::cout << "total " << total << '\n';
    }
    '''),
    [('food nasi 15000\nticket concert 2 250000\n', 'nasi: 15000\nconcert x2: 500000\ntotal 515000\n'), ('ticket film 3 40000\n', 'film x3: 120000\ntotal 120000\n'), ('food teh 5000\nfood kopi 12000\n', 'teh: 5000\nkopi: 12000\ntotal 17000\n')],
    ('''
    **Theory.** `line()` is written once in the base class and works for every subclass because it calls the virtual `label()` and `price()`, which dispatch to the right implementation at run time. The virtual destructor makes deleting through `std::unique_ptr<Priced>` destroy the whole object.

    **Practice.** `override` makes the compiler confirm each method really overrides one in `Priced`.
    ''', '''
    **Teori.** `line()` ditulis sekali di base class dan bekerja untuk setiap subclass karena memanggil `label()` dan `price()` yang virtual, yang diarahkan ke implementasi yang tepat saat berjalan. Destruktor virtual membuat penghapusan lewat `std::unique_ptr<Priced>` menghancurkan seluruh objek.

    **Praktik.** `override` membuat compiler memastikan setiap method benar-benar meng-override method di `Priced`.
    ''')),
  T(('Generic largest', 'Terbesar generik'),
    ('''
    Write `template <std::totally_ordered T> std::optional<T> largest(const std::vector<T>& v)` returning the largest element (the first one on ties) or `std::nullopt`. The input has three lines: integers, then decimals, then words (any may be empty). Print `largest: <value>` or `largest: none` for each line.
    ''', '''
    Tulis `template <std::totally_ordered T> std::optional<T> largest(const std::vector<T>& v)` yang mengembalikan elemen terbesar (yang pertama bila seri) atau `std::nullopt`. Masukan terdiri dari tiga baris: bilangan bulat, lalu desimal, lalu kata (masing-masing boleh kosong). Cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.
    '''),
    X(r'''
    #include <concepts>
    #include <iostream>
    #include <optional>
    #include <sstream>
    #include <string>
    #include <vector>

    template <std::totally_ordered T>
    std::optional<T> largest(const std::vector<T>& v) {
        @TODO@
        return std::nullopt;
    }

    int main() {
        std::string line;
        while (std::getline(std::cin, line)) {
            std::cout << "largest: none\n";
        }
    }
    '''),
    X(r'''
    #include <concepts>
    #include <iostream>
    #include <optional>
    #include <sstream>
    #include <string>
    #include <vector>

    template <std::totally_ordered T>
    std::optional<T> largest(const std::vector<T>& v) {
        if (v.empty()) {
            return std::nullopt;
        }
        T best = v[0];
        for (const T& x : v) {
            if (best < x) {
                best = x;
            }
        }
        return best;
    }

    template <typename T>
    std::vector<T> read_line() {
        std::string line;
        std::getline(std::cin, line);
        std::istringstream in(line);
        std::vector<T> out;
        for (T x; in >> x;) {
            out.push_back(x);
        }
        return out;
    }

    template <typename T>
    void report(const std::optional<T>& value) {
        if (value) {
            std::cout << "largest: " << *value << '\n';
        } else {
            std::cout << "largest: none\n";
        }
    }

    int main() {
        auto ints = read_line<long>();
        auto reals = read_line<double>();
        auto words = read_line<std::string>();
        report(largest(ints));
        report(largest(reals));
        report(largest(words));
    }
    '''),
    [('3 9 -2\n1.5 0.25\npear apple zebra\n', 'largest: 9\nlargest: 1.5\nlargest: zebra\n'), ('-5\n\nbanana\n', 'largest: -5\nlargest: none\nlargest: banana\n'), ('\n2.75 2.5\nAda ada\n', 'largest: none\nlargest: 2.75\nlargest: ada\n')],
    ('''
    **Theory.** One template works for `long`, `double` and `std::string` because all three satisfy `std::totally_ordered`; passing a type without `<` fails with a clear concept error. Using `best < x` (strictly greater) keeps the first maximum on ties. The helper templates `read_line<T>` and `report<T>` reuse the same idea for input and output.

    **Practice.** `"ada" > "Ada"` because lower-case letters come after capitals in ASCII.
    ''', '''
    **Teori.** Satu template bekerja untuk `long`, `double`, dan `std::string` karena ketiganya memenuhi `std::totally_ordered`; mengirim tipe tanpa `<` gagal dengan error concept yang jelas. Memakai `best < x` (lebih besar secara ketat) mempertahankan maksimum pertama bila seri. Template bantu `read_line<T>` dan `report<T>` memakai ulang gagasan yang sama untuk input dan output.

    **Praktik.** `"ada" > "Ada"` karena huruf kecil berada setelah huruf kapital dalam ASCII.
    ''')),
])
