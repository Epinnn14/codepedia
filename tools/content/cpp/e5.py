import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

exam(L, 'memory', [
  Q(('What does `std::move(a)` do by itself?', 'Apa yang dilakukan `std::move(a)` dengan sendirinya?'),
    [('Marks a as movable; the move happens when it is assigned or passed on', 'Menandai a agar bisa dipindahkan; pemindahan terjadi saat diberikan atau diteruskan'), ('Deletes a', 'Menghapus a'), ('Copies a', 'Menyalin a')], 0,
    ('It is a cast to an rvalue reference.', 'Ia adalah cast ke rvalue reference.')),
  Q(('Which smart pointer has exactly one owner?', 'Smart pointer mana yang punya tepat satu pemilik?'),
    [('`std::unique_ptr`', '`std::unique_ptr`'), ('`std::shared_ptr`', '`std::shared_ptr`'), ('`std::weak_ptr`', '`std::weak_ptr`')], 0,
    ('It can be moved, not copied.', 'Ia bisa dipindahkan, tidak bisa disalin.')),
  Q(('Why is a dangling reference dangerous?', 'Mengapa referensi yang menggantung berbahaya?'),
    [('It refers to an object that no longer exists', 'Ia merujuk ke objek yang sudah tidak ada'), ('It is slow', 'Lambat'), ('It cannot be printed', 'Tidak bisa dicetak')], 0,
    ('Using it is undefined behaviour.', 'Memakainya adalah undefined behaviour.')),
], [
  T(('Linked stack with unique_ptr', 'Stack berantai dengan unique_ptr'),
    ('''
    Implement a stack of ints as a linked list of nodes owned by `std::unique_ptr<Node>` (each node owns the next). Provide `push`, `pop` returning `std::optional<int>`, `peek` returning `std::optional<int>`, and `size`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <size>`. No `new` or `delete`.
    ''', '''
    Implementasikan stack berisi int sebagai linked list dari node yang dimiliki `std::unique_ptr<Node>` (setiap node memiliki node berikutnya). Sediakan `push`, `pop` yang mengembalikan `std::optional<int>`, `peek` yang mengembalikan `std::optional<int>`, dan `size`. Setiap baris masukan berupa `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <ukuran>`. Tanpa `new` atau `delete`.
    '''),
    X(r'''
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
        @TODO@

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
    '''),
    X(r'''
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
    '''),
    [('push 1\npush 2\npeek\npop\npop\npop\n', 'peeked 2\npopped 2\npopped 1\nempty\nleft 0\n'), ('peek\npush 5\npush 6\npush 7\npop\n', 'empty\npopped 7\nleft 2\n'), ('push -3\n', 'left 1\n')],
    ('''
    **Theory.** Each node owns the next through `std::unique_ptr`, so destroying the top destroys the whole chain and nothing leaks. `push` moves the old top into the new node's `next`; `pop` saves the value, then moves `next` into `top_`, which destroys the old node automatically. Ownership moves; nothing is ever copied.

    **Practice.** `std::optional<int>` replaces the "empty" special case without sentinel values.
    ''', '''
    **Teori.** Setiap node memiliki node berikutnya lewat `std::unique_ptr`, sehingga menghancurkan node teratas menghancurkan seluruh rantai dan tidak ada yang bocor. `push` memindahkan top lama ke `next` milik node baru; `pop` menyimpan nilainya, lalu memindahkan `next` ke `top_`, yang menghancurkan node lama secara otomatis. Kepemilikan berpindah; tidak ada yang pernah disalin.

    **Praktik.** `std::optional<int>` menggantikan kasus khusus "kosong" tanpa nilai penanda.
    ''')),
  T(('Shared playlist', 'Playlist bersama'),
    ('''
    Two users share one playlist through `std::shared_ptr<std::vector<std::string>>`; each user holds a copy of the `shared_ptr`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `owners <use_count>`.
    ''', '''
    Dua pengguna berbagi satu playlist melalui `std::shared_ptr<std::vector<std::string>>`; setiap pengguna memegang salinan `shared_ptr`. Setiap baris masukan berupa `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `owners <use_count>`.
    '''),
    X(r'''
    #include <algorithm>
    #include <iostream>
    #include <memory>
    #include <string>
    #include <vector>

    int main() {
        auto playlist = std::make_shared<std::vector<std::string>>();
        @TODO@
        std::cout << "owners " << playlist.use_count() << '\n';
    }
    '''),
    X(r'''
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
            auto& list = *(user == "a" ? a : b);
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
    '''),
    [('a add Bengawan Solo\nb add Rayuan Pulau Kelapa\na show\n', 'a: Bengawan Solo, Rayuan Pulau Kelapa\nowners 3\n'), ('b show\na remove X\n', 'b: empty\nnot found\nowners 3\n'), ('a add x\nb remove x\na show\nb add y\nb add y\na remove y\nb show\n', 'a: empty\nb: y\nowners 3\n')],
    ('''
    **Theory.** Copying a `std::shared_ptr` shares the same vector and increments the owner count: the original plus `a` and `b` gives 3. Changes made through either user are visible to both because there is only one vector. Without the shared pointer, copying the vector would give each user an independent playlist.

    **Practice.** After `>>` reads the user and command, `std::getline` reads the rest of the same line (empty for `show`), so song titles can contain spaces; dropping the leading space gives the title.
    ''', '''
    **Teori.** Menyalin `std::shared_ptr` berbagi vector yang sama dan menaikkan jumlah pemilik: yang asli ditambah `a` dan `b` menjadi 3. Perubahan lewat pengguna mana pun terlihat oleh keduanya karena hanya ada satu vector. Tanpa shared pointer, menyalin vector akan memberi setiap pengguna playlist yang mandiri.

    **Praktik.** Setelah `>>` membaca user dan perintah, `std::getline` membaca sisa baris yang sama (kosong untuk `show`), sehingga judul lagu boleh berisi spasi; membuang spasi di depannya memberi judulnya.
    ''')),
])

exam(L, 'concurrency', [
  Q(('What does `std::lock_guard lock(m);` guarantee?', 'Apa yang dijamin `std::lock_guard lock(m);`?'),
    [('m is unlocked when lock goes out of scope', 'm dibuka ketika lock keluar dari cakupan'), ('m is never locked', 'm tidak pernah dikunci'), ('Threads run faster', 'Thread berjalan lebih cepat')], 0,
    ('RAII for mutexes.', 'RAII untuk mutex.')),
  Q(('What does `std::atomic<int>::fetch_add(1)` return?', 'Apa yang dikembalikan `std::atomic<int>::fetch_add(1)`?'),
    [('The old value', 'Nilai lama'), ('The new value', 'Nilai baru'), ('void', 'void')], 0,
    ('Add 1 for the new value.', 'Tambahkan 1 untuk nilai baru.')),
  Q(('What does `co_yield` do in a coroutine?', 'Apa yang dilakukan `co_yield` di dalam coroutine?'),
    [('Hands out a value and suspends until resumed', 'Menyerahkan sebuah nilai lalu menangguhkan diri sampai dilanjutkan'), ('Ends the program', 'Mengakhiri program'), ('Starts a thread', 'Memulai thread')], 0,
    ('Locals survive until it resumes.', 'Variabel lokal bertahan sampai ia dilanjutkan.')),
], [
  T(('Round-robin scheduler', 'Penjadwal round-robin'),
    ('''
    Simulate cooperative tasks. Each input line is `name work`. The scheduler gives each unfinished task, in input order, a slice of at most 3 units per round. Print `<name> ran <units>, <left> left` for every slice, and `<name> finished at round <r>` when a task's work reaches 0. Finish with `rounds <r>`.
    ''', '''
    Simulasikan task kooperatif. Setiap baris masukan berisi `nama kerja`. Penjadwal memberi setiap task yang belum selesai, sesuai urutan masukan, jatah paling banyak 3 unit per putaran. Cetak `<nama> ran <unit>, <sisa> left` untuk setiap jatah, dan `<nama> finished at round <r>` ketika kerja sebuah task mencapai 0. Akhiri dengan `rounds <r>`.
    '''),
    X(r'''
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
        @TODO@
        std::cout << "rounds 0\n";
    }
    '''),
    X(r'''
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
        while (std::ranges::any_of(tasks, [](const Task& x) { return x.left > 0; })) {
            ++round;
            for (auto& task : tasks) {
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
    '''),
    [('a 4\nb 2\n', 'a ran 3, 1 left\nb ran 2, 0 left\nb finished at round 1\na ran 1, 0 left\na finished at round 2\nrounds 2\n'),
     ('solo 7\n', 'solo ran 3, 4 left\nsolo ran 3, 1 left\nsolo ran 1, 0 left\nsolo finished at round 3\nrounds 3\n'),
     ('x 3\ny 3\nz 1\n', 'x ran 3, 0 left\nx finished at round 1\ny ran 3, 0 left\ny finished at round 1\nz ran 1, 0 left\nz finished at round 1\nrounds 1\n')],
    ('''
    **Theory.** Cooperative multitasking gives each task a turn and trusts it to stop after a small slice; each task's progress lives in its own struct, so it resumes exactly where it stopped, which is what a coroutine's saved state does automatically. Only one task runs at a time, so no locks are needed.

    **Practice.** `std::ranges::any_of` states the loop condition directly: keep going while any task has work left.
    ''', '''
    **Teori.** Multitasking kooperatif memberi setiap task giliran dan memercayainya berhenti setelah jatah kecil; kemajuan setiap task tinggal di struct-nya sendiri, sehingga ia melanjutkan tepat dari tempat ia berhenti, persis yang dilakukan state tersimpan sebuah coroutine secara otomatis. Hanya satu task yang berjalan pada satu waktu, jadi tidak butuh lock.

    **Praktik.** `std::ranges::any_of` menyatakan kondisi loop secara langsung: terus berjalan selama masih ada task yang punya sisa kerja.
    ''')),
  T(('Atomic counters', 'Penghitung atomik'),
    ('''
    A server counts visits with one `std::atomic<int>` per page in a fixed list: `/home`, `/shop`, `/cart`, `/help`. Each input line is a path; increment its counter with `fetch_add` and print `<path> #<n>` with the page's new count, or `<path> 404` for unknown paths. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.
    ''', '''
    Sebuah server menghitung kunjungan dengan satu `std::atomic<int>` per halaman dalam daftar tetap: `/home`, `/shop`, `/cart`, `/help`. Setiap baris masukan adalah sebuah path; tambah penghitungnya dengan `fetch_add` lalu cetak `<path> #<n>` dengan jumlah baru halaman itu, atau `<path> 404` untuk path yang tidak dikenal. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah>`.
    '''),
    X(r'''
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
            @TODO@
            std::cout << path << '\n';
        }
    }
    '''),
    X(r'''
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
    '''),
    [('/home\n/shop\n/home\n', '/home #1\n/shop #1\n/home #2\n/home 2\n/shop 1\ntotal 3\n'), ('/admin\n', '/admin 404\ntotal 0\n'), ('/help\n/cart\n/x\n/help\n', '/help #1\n/cart #1\n/x 404\n/help #2\n/cart 1\n/help 2\ntotal 3\n')],
    ('''
    **Theory.** `fetch_add` performs read, add and write as one indivisible step and returns the **old** value, so adding 1 gives this visit's number. With several request threads, a plain `int` counter could lose updates; the atomic cannot. `load` reads a consistent value for the summary.

    **Practice.** `std::array<std::atomic<int>, 4> counts{}` value-initialises every counter to zero.
    ''', '''
    **Teori.** `fetch_add` melakukan baca, tambah, dan tulis sebagai satu langkah yang tidak terbagi dan mengembalikan nilai **lama**, jadi menambahkan 1 memberi nomor kunjungan ini. Dengan beberapa thread permintaan, penghitung `int` biasa bisa kehilangan pembaruan; yang atomik tidak. `load` membaca nilai yang konsisten untuk ringkasannya.

    **Praktik.** `std::array<std::atomic<int>, 4> counts{}` menginisialisasi setiap penghitung dengan nol.
    ''')),
])

exam(L, 'testing', [
  Q(('Why does a test helper print both the actual and expected values?', 'Mengapa fungsi bantu tes mencetak nilai sebenarnya dan nilai yang diharapkan?'),
    [('So you can tell whether the code or the test is wrong', 'Agar kamu bisa tahu apakah kodenya atau tesnya yang salah'), ('For speed', 'Demi kecepatan'), ('It is required', 'Diwajibkan')], 0,
    ('EXPECT_EQ does the same.', 'EXPECT_EQ melakukan hal yang sama.')),
  Q(('When is `static_assert(f(3) == 9)` evaluated?', 'Kapan `static_assert(f(3) == 9)` dievaluasi?'),
    [('At compile time, f must be constexpr', 'Saat kompilasi, f harus constexpr'), ('At run time', 'Saat berjalan'), ('Never', 'Tidak pernah')], 0,
    ('A failure stops compilation.', 'Kegagalan menghentikan kompilasi.')),
  Q(('What does `std::source_location::current()` used as a default argument record?', 'Apa yang dicatat `std::source_location::current()` yang dipakai sebagai argumen bawaan?'),
    [('Where the function was called from', 'Dari mana fungsinya dipanggil'), ('The current time', 'Waktu sekarang'), ('The function name only', 'Hanya nama fungsi')], 0,
    ('A macro-free __LINE__.', '__LINE__ tanpa macro.')),
], [
  T(('Fix the bill splitter', 'Perbaiki pembagi tagihan'),
    ('''
    `split_bill(total, people)` should return `std::optional<std::vector<long>>`: each person's share, where the first `total % people` people pay one more so the shares add up to the total, or `std::nullopt` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the function so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.
    ''', '''
    `split_bill(total, people)` seharusnya mengembalikan `std::optional<std::vector<long>>`: bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak sehingga jumlah bagian sama dengan total, atau `std::nullopt` untuk 0 orang. Starter berisi versi bermasalah dan runner tes yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki fungsinya agar semua tes lulus. Lalu, untuk setiap baris masukan `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris runner harus tetap pertama.
    '''),
    X(r'''
    #include <iostream>
    #include <optional>
    #include <vector>

    std::optional<std::vector<long>> split_bill(long total, int people) {
        @TODO@
        return std::vector<long>(people, total / people);
    }

    int run_tests() {
        int passed = 0;
        passed += split_bill(100, 4) == std::optional(std::vector<long>{25, 25, 25, 25});
        passed += split_bill(10, 3) == std::optional(std::vector<long>{4, 3, 3});
        passed += split_bill(5, 0) == std::nullopt;
        return passed;
    }

    int main() {
        std::cout << "tests " << run_tests() << "/3\n";
    }
    '''),
    X(r'''
    #include <iostream>
    #include <optional>
    #include <vector>

    std::optional<std::vector<long>> split_bill(long total, int people) {
        if (people <= 0) {
            return std::nullopt;
        }
        std::vector<long> shares(people, total / people);
        for (long i = 0; i < total % people; ++i) {
            ++shares[i];
        }
        return shares;
    }

    int run_tests() {
        int passed = 0;
        passed += split_bill(100, 4) == std::optional(std::vector<long>{25, 25, 25, 25});
        passed += split_bill(10, 3) == std::optional(std::vector<long>{4, 3, 3});
        passed += split_bill(5, 0) == std::nullopt;
        return passed;
    }

    int main() {
        std::cout << "tests " << run_tests() << "/3\n";
        long total;
        int people;
        while (std::cin >> total >> people) {
            if (auto shares = split_bill(total, people)) {
                for (std::size_t i = 0; i < shares->size(); ++i) {
                    std::cout << (i ? " " : "") << (*shares)[i];
                }
                std::cout << '\n';
            } else {
                std::cout << "error: no people\n";
            }
        }
    }
    '''),
    [('100 3\n', 'tests 3/3\n34 33 33\n'), ('7 0\n9 9\n', 'tests 3/3\nerror: no people\n1 1 1 1 1 1 1 1 1\n'), ('2 5\n', 'tests 3/3\n1 1 0 0 0\n')],
    ('''
    **Theory.** The buggy version only divides, so 10 / 3 gives three shares of 3 and one rupiah disappears; with 0 people it divides by zero, which is undefined behaviour (it stops the starter here). The tests encode both rules, and `std::optional` turns "no people" into a value the caller must check. Adding 1 to the first `total % people` shares fixes the sum.

    **Practice.** `std::optional` and `std::vector` both support `==`, so a whole expected result can be compared in one expression.
    ''', '''
    **Teori.** Versi yang bermasalah hanya membagi, sehingga 10 / 3 memberi tiga bagian bernilai 3 dan satu rupiah hilang; dengan 0 orang ia membagi dengan nol, yang merupakan undefined behaviour (di sini menghentikan starter-nya). Tes-tesnya mengodekan kedua aturan, dan `std::optional` mengubah "tidak ada orang" menjadi nilai yang wajib diperiksa pemanggil. Menambahkan 1 ke `total % people` bagian pertama memperbaiki jumlahnya.

    **Praktik.** `std::optional` dan `std::vector` sama-sama mendukung `==`, sehingga seluruh hasil yang diharapkan bisa dibandingkan dalam satu ekspresi.
    ''')),
  T(('Check helper', 'Fungsi bantu pemeriksa'),
    ('''
    Write a function template `check(name, got, want)` that prints `ok <name>` when the values are equal, or `FAIL <name>: got <got>, want <want>`, and updates passed and failed counters. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it, call `check`, and finish with `<passed> passed, <failed> failed`.
    ''', '''
    Tulis template fungsi `check(name, got, want)` yang mencetak `ok <nama>` ketika nilainya sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan memperbarui penghitung lulus dan gagal. Setiap baris masukan berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` dengan bilangan bulat (yang pertama boleh negatif). Evaluasi ekspresinya, panggil `check`, dan akhiri dengan `<lulus> passed, <gagal> failed`.
    '''),
    X(r'''
    #include <cstdint>
    #include <iostream>
    #include <string>

    int passed = 0, failed = 0;

    @TODO@

    int main() {
        std::string name;
        std::int64_t a, b, want;
        char op;
        while (std::cin >> name >> a >> op >> b >> want) {
            std::cout << name << '\n';
        }
    }
    '''),
    X(r'''
    #include <cstdint>
    #include <iostream>
    #include <string>

    int passed = 0, failed = 0;

    template <typename T>
    void check(const std::string& name, const T& got, const T& want) {
        if (got == want) {
            ++passed;
            std::cout << "ok " << name << '\n';
        } else {
            ++failed;
            std::cout << "FAIL " << name << ": got " << got << ", want " << want << '\n';
        }
    }

    std::int64_t eval(std::int64_t a, char op, std::int64_t b) {
        switch (op) {
            case '+': return a + b;
            case '-': return a - b;
            default: return a * b;
        }
    }

    int main() {
        std::string name;
        std::int64_t a, b, want;
        char op;
        while (std::cin >> name >> a >> op >> b >> want) {
            check(name, eval(a, op, b), want);
        }
        std::cout << passed << " passed, " << failed << " failed\n";
    }
    '''),
    [('add 2+3 5\nmul 4*5 21\n', 'ok add\nFAIL mul: got 20, want 21\n1 passed, 1 failed\n'), ('neg -3+1 -2\nsub 10-15 -5\n', 'ok neg\nok sub\n2 passed, 0 failed\n'), ('big 100000*100000 10000000000\n', 'ok big\n1 passed, 0 failed\n')],
    ('''
    **Theory.** A template lets one `check` compare any type with `==` and `<<`, the same shape as `EXPECT_EQ` in GoogleTest. It reports both values on failure and counts results instead of stopping, so every test runs. `>>` reads `10-15` as 10, `-`, 15 because each extraction stops where its type ends.

    **Practice.** `std::int64_t` holds 10¹⁰, which overflows a 32-bit `int`.
    ''', '''
    **Teori.** Template membuat satu `check` bisa membandingkan tipe apa pun dengan `==` dan `<<`, bentuk yang sama dengan `EXPECT_EQ` di GoogleTest. Ia melaporkan kedua nilai saat gagal dan menghitung hasil alih-alih berhenti, sehingga setiap tes berjalan. `>>` membaca `10-15` sebagai 10, `-`, 15 karena setiap pengambilan berhenti di tempat tipenya berakhir.

    **Praktik.** `std::int64_t` menampung 10¹⁰, yang membuat `int` 32-bit overflow.
    ''')),
])

exam(L, 'idioms', [
  Q(('Which parameter type is best for read-only text?', 'Tipe parameter mana yang terbaik untuk teks yang hanya dibaca?'),
    [('`std::string_view`', '`std::string_view`'), ('`std::string`', '`std::string`'), ('`char*`', '`char*`')], 0,
    ('No copy, accepts literals and strings.', 'Tanpa salinan, menerima literal dan string.')),
  Q(('What is the rule of zero?', 'Apa itu rule of zero?'),
    [('Let members manage resources so you write no destructor or copy functions', 'Biarkan member mengelola sumber daya sehingga kamu tidak menulis destruktor atau fungsi salin'), ('Start counting at zero', 'Mulai menghitung dari nol'), ('Initialise to zero', 'Inisialisasi dengan nol')], 0,
    ('Containers and smart pointers already do it right.', 'Container dan smart pointer sudah melakukannya dengan benar.')),
  Q(('Why prefer an algorithm such as `std::ranges::count_if` over a hand-written loop?', 'Mengapa lebih memilih algoritma seperti `std::ranges::count_if` daripada loop yang ditulis tangan?'),
    [('It names the intent and avoids index mistakes', 'Ia menamai maksudnya dan menghindari kesalahan indeks'), ('Loops are forbidden', 'Loop dilarang'), ('It is always faster', 'Selalu lebih cepat')], 0,
    ('Readers see what, not how.', 'Pembaca melihat apa, bukan bagaimana.')),
], [
  T(('Refactor to idioms', 'Refaktor ke idiom'),
    ('''
    The starter works but is written like C (raw array, index loops, a magic sentinel for the maximum). Rewrite `std::string summary(std::span<const long> nums)` idiomatically: algorithms, `std::optional` or `max_element` instead of a sentinel, and `std::format`. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that are clean integers, and print the summary.
    ''', '''
    Starter-nya berjalan tetapi ditulis seperti C (array mentah, loop indeks, penanda ajaib untuk maksimum). Tulis ulang `std::string summary(std::span<const long> nums)` secara idiomatis: algoritma, `std::optional` atau `max_element` alih-alih penanda, dan `std::format`. Fungsi itu mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berupa `-` ketika kosong. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat bersih, lalu cetak ringkasannya.
    '''),
    X(r'''
    #include <cstdlib>
    #include <iostream>
    #include <span>
    #include <string>
    #include <vector>

    std::string summary(std::span<const long> nums) {
        long sum = 0, max = -999999999;
        int evens = 0;
        for (std::size_t i = 0; i < nums.size(); i++) {
            sum = sum + nums[i];
            if (nums[i] > max) max = nums[i];
            if (nums[i] % 2 == 0) evens = evens + 1;
        }
        @TODO@
        return "count=" + std::to_string(nums.size()) + " sum=" + std::to_string(sum) + " max=" +
               (nums.size() == 0 ? std::string("-") : std::to_string(max)) + " evens=" + std::to_string(evens);
    }

    int main() {
        std::vector<long> nums;
        std::string line;
        while (std::getline(std::cin, line)) {
            char* end;
            long v = std::strtol(line.c_str(), &end, 10);
            if (end != line.c_str() && *end == '\0') nums.push_back(v);
        }
        std::cout << summary(nums) << '\n';
    }
    '''),
    X(r'''
    #include <algorithm>
    #include <charconv>
    #include <format>
    #include <iostream>
    #include <numeric>
    #include <optional>
    #include <span>
    #include <string>
    #include <string_view>
    #include <vector>

    std::optional<long> parse_long(std::string_view text) {
        long value = 0;
        auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
        if (error != std::errc() || end != text.data() + text.size()) {
            return std::nullopt;
        }
        return value;
    }

    std::string summary(std::span<const long> nums) {
        const long sum = std::accumulate(nums.begin(), nums.end(), 0L);
        const auto evens = std::ranges::count_if(nums, [](long n) { return n % 2 == 0; });
        const auto max = std::ranges::max_element(nums);
        const std::string max_text = max == nums.end() ? "-" : std::to_string(*max);
        return std::format("count={} sum={} max={} evens={}", nums.size(), sum, max_text, evens);
    }

    int main() {
        std::vector<long> nums;
        for (std::string line; std::getline(std::cin, line);) {
            if (auto v = parse_long(line)) {
                nums.push_back(*v);
            }
        }
        std::cout << summary(nums) << '\n';
    }
    '''),
    [('4\nx\n-7\n10\n', 'count=3 sum=7 max=10 evens=2\n'), ('a\nb\n', 'count=0 sum=0 max=- evens=0\n'), ('-2000000000\n-4\n3.5\n', 'count=2 sum=-2000000004 max=-4 evens=2\n')],
    ('''
    **Theory.** The starter's `-999999999` sentinel breaks for inputs below it, like -2 000 000 000; `std::ranges::max_element` returns `end()` for an empty range instead, so no magic number is needed. Each statistic is one named algorithm, `std::span<const long>` accepts the vector without copying, and parsing lives in a small `parse_long` that returns `std::optional`.

    **Practice.** `-4 % 2` is 0 in C++, so negative even numbers count.
    ''', '''
    **Teori.** Penanda `-999999999` di starter rusak untuk input di bawahnya, seperti -2 000 000 000; `std::ranges::max_element` mengembalikan `end()` untuk rentang kosong, jadi tidak butuh angka ajaib. Setiap statistik adalah satu algoritma bernama, `std::span<const long>` menerima vector tanpa menyalin, dan parsing tinggal di `parse_long` kecil yang mengembalikan `std::optional`.

    **Praktik.** `-4 % 2` bernilai 0 di C++, jadi bilangan genap negatif ikut terhitung. Pakai `std::int64_t` ketika ukurannya penting.
    ''')),
  T(('Orders with defaults', 'Pesanan dengan nilai bawaan'),
    ('''
    Define `struct Order { std::string item = "unknown"; int qty = 1; bool express = false; std::optional<std::string> note; };`. Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); missing keys keep the defaults, unknown keys and bad numbers are ignored. Print `<qty>x <item>`, followed by ` (express)` when express is `true`, then ` - <note>` when a note is present.
    ''', '''
    Definisikan `struct Order { std::string item = "unknown"; int qty = 1; bool express = false; std::optional<std::string> note; };`. Setiap baris masukan berisi pasangan `kunci=nilai` yang dipisah spasi (`item`, `qty`, `express`, `note`); kunci yang tidak ada mempertahankan nilai bawaan, kunci yang tidak dikenal dan angka yang salah diabaikan. Cetak `<qty>x <item>`, diikuti ` (express)` ketika express bernilai `true`, lalu ` - <note>` ketika ada note.
    '''),
    X(r'''
    #include <charconv>
    #include <iostream>
    #include <optional>
    #include <sstream>
    #include <string>

    struct Order {
        std::string item = "unknown";
        int qty = 1;
        bool express = false;
        std::optional<std::string> note;
    };

    int main() {
        for (std::string line; std::getline(std::cin, line);) {
            Order o;
            @TODO@
            std::cout << o.qty << "x " << o.item << '\n';
        }
    }
    '''),
    X(r'''
    #include <charconv>
    #include <iostream>
    #include <optional>
    #include <sstream>
    #include <string>

    struct Order {
        std::string item = "unknown";
        int qty = 1;
        bool express = false;
        std::optional<std::string> note;
    };

    void apply(Order& o, const std::string& key, const std::string& value) {
        if (key == "item") {
            o.item = value;
        } else if (key == "qty") {
            int q = 0;
            auto [end, error] = std::from_chars(value.data(), value.data() + value.size(), q);
            if (error == std::errc() && end == value.data() + value.size()) {
                o.qty = q;
            }
        } else if (key == "express") {
            o.express = value == "true";
        } else if (key == "note") {
            o.note = value;
        }
    }

    int main() {
        for (std::string line; std::getline(std::cin, line);) {
            Order o;
            std::istringstream pairs(line);
            for (std::string pair; pairs >> pair;) {
                if (auto eq = pair.find('='); eq != std::string::npos) {
                    apply(o, pair.substr(0, eq), pair.substr(eq + 1));
                }
            }
            std::cout << o.qty << "x " << o.item << (o.express ? " (express)" : "");
            if (o.note) {
                std::cout << " - " << *o.note;
            }
            std::cout << '\n';
        }
    }
    '''),
    [('item=tea qty=2\n', '2x tea\n'), ('item=cake express=true note=birthday\nqty=3\n', '1x cake (express) - birthday\n3x unknown\n'), ('color=red qty=x item=rice\nexpress=false\n', '1x rice\n1x unknown\n')],
    ('''
    **Theory.** Default member initialisers put sensible starting values in the type itself, so `Order o;` is always complete and parsing only overrides what the line mentions. `std::optional<std::string>` makes "no note" explicit instead of overloading an empty string. Declaring `line` and `pair` inside their `for` statements keeps each variable's scope as small as possible.

    **Practice.** An `if` with an initialiser keeps `eq` local to the one test that uses it.
    ''', '''
    **Teori.** Penginisialisasi member bawaan menaruh nilai awal yang masuk akal di tipe itu sendiri, sehingga `Order o;` selalu lengkap dan parsing hanya menimpa yang disebut barisnya. `std::optional<std::string>` membuat "tanpa catatan" menjadi eksplisit alih-alih membebani string kosong dengan makna. Mendeklarasikan `line` dan `pair` di dalam pernyataan `for` masing-masing menjaga cakupan setiap variabel sekecil mungkin.

    **Praktik.** `if` dengan penginisialisasi menjaga `eq` tetap lokal bagi satu pengujian yang memakainya.
    ''')),
])
