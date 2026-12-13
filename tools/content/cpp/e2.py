import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

exam(L, 'input-output', [
  Q(('What does `std::cin >> word` read into a std::string?', 'Apa yang dibaca `std::cin >> word` ke dalam std::string?'),
    [('One whitespace-separated word', 'Satu kata yang dipisahkan whitespace'), ('A whole line', 'Satu baris penuh'), ('One character', 'Satu karakter')], 0,
    ('Use std::getline for whole lines.', 'Pakai std::getline untuk baris penuh.')),
  Q(('After `std::cin >> n;`, why might `std::getline` return an empty line?', 'Setelah `std::cin >> n;`, mengapa `std::getline` bisa mengembalikan baris kosong?'),
    [('>> leaves the newline in the stream', '>> meninggalkan baris baru di stream'), ('getline is broken', 'getline rusak'), ('n is too big', 'n terlalu besar')], 0,
    ('Skip it with std::ws.', 'Lewati dengan std::ws.')),
  Q(('Which iomanip setting stays active after use?', 'Pengaturan iomanip mana yang tetap aktif setelah dipakai?'),
    [('`std::fixed` and `std::setprecision`', '`std::fixed` dan `std::setprecision`'), ('`std::setw`', '`std::setw`'), ('None', 'Tidak ada')], 0,
    ('setw applies to the next value only.', 'setw hanya berlaku untuk nilai berikutnya.')),
], [
  T(('Receipt table', 'Tabel struk'),
    ('''
    Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.
    ''', '''
    Setiap baris masukan berisi `nama jumlah harga`. Cetak satu baris per item: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 diikuti total keseluruhan rata kanan dalam 8.
    '''),
    X(r'''
    #include <format>
    #include <iostream>
    #include <string>

    int main() {
        std::string name;
        long qty, price, grand = 0;
        while (std::cin >> name >> qty >> price) {
            grand += qty * price;
            @TODO@
        }
        std::cout << grand << '\n';
    }
    '''),
    X(r'''
    #include <format>
    #include <iostream>
    #include <string>

    int main() {
        std::string name;
        long qty, price, grand = 0;
        while (std::cin >> name >> qty >> price) {
            grand += qty * price;
            std::cout << std::format("{:<8}{:>3} {:>8}\n", name, qty, qty * price);
        }
        std::cout << std::string(20, '-') << '\n' << std::format("{:<12}{:>8}\n", "TOTAL", grand);
    }
    '''),
    [('tea 2 5000\ncake 1 18000\n', 'tea       2    10000\ncake      1    18000\n--------------------\nTOTAL          28000\n'),
     ('rice 10 12500\n', 'rice     10   125000\n--------------------\nTOTAL         125000\n'),
     ('a 1 1\nb 2 2\nc 3 3\n', 'a         1        1\nb         2        4\nc         3        9\n--------------------\nTOTAL             14\n')],
    ('''
    **Theory.** In a `std::format` field, `<` aligns left and `>` right, and the number is the minimum width. The widths add up: 8 + 3 + 1 + 8 = 20, matching the separator and the `12 + 8` total line, so the columns line up.

    **Practice.** `std::string(20, '-')` repeats a character without a loop.
    ''', '''
    **Teori.** Dalam field `std::format`, `<` meratakan kiri dan `>` meratakan kanan, dan angkanya adalah lebar minimum. Lebarnya berjumlah: 8 + 3 + 1 + 8 = 20, sama dengan garis pemisah dan baris total `12 + 8`, sehingga kolom-kolomnya sejajar.

    **Praktik.** `std::string(20, '-')` mengulang karakter tanpa loop.
    ''')),
  T(('Line checker', 'Pemeriksa baris'),
    ('''
    Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (no spaces, an optional leading `-`). Then print `sum <s>` of the valid numbers.
    ''', '''
    Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` ketika bukan bilangan bulat yang bersih (tanpa spasi, boleh diawali `-`). Lalu cetak `sum <s>` dari angka-angka yang sah.
    '''),
    X(r'''
    #include <charconv>
    #include <iostream>
    #include <string>

    int main() {
        std::string line;
        int n = 0;
        while (std::getline(std::cin, line)) {
            ++n;
            @TODO@
            std::cout << n << ": " << line << '\n';
        }
    }
    '''),
    X(r'''
    #include <charconv>
    #include <iostream>
    #include <string>

    int main() {
        std::string line;
        int n = 0;
        long sum = 0;
        while (std::getline(std::cin, line)) {
            ++n;
            if (line.empty()) {
                std::cout << n << ": empty\n";
                continue;
            }
            long value = 0;
            auto [end, error] = std::from_chars(line.data(), line.data() + line.size(), value);
            if (error == std::errc() && end == line.data() + line.size()) {
                std::cout << n << ": ok " << value << '\n';
                sum += value;
            } else {
                std::cout << n << ": bad \"" << line << "\"\n";
            }
        }
        std::cout << "sum " << sum << '\n';
    }
    '''),
    [('21\n12abc\n\n-4\n', '1: ok 21\n2: bad "12abc"\n3: empty\n4: ok -4\nsum 17\n'), ('x\n', '1: bad "x"\nsum 0\n'), (' 5\n5 \n+7\n', '1: bad " 5"\n2: bad "5 "\n3: bad "+7"\nsum 0\n')],
    ('''
    **Theory.** `std::from_chars` is strict: it does not skip spaces, does not accept a `+` sign, and reports both an error code and where it stopped. Requiring it to stop exactly at the end of the line rejects trailing text. Reading whole lines first keeps one bad line from affecting the rest.

    **Practice.** Structured bindings unpack the result into `end` and `error`.
    ''', '''
    **Teori.** `std::from_chars` itu ketat: tidak melewati spasi, tidak menerima tanda `+`, dan melaporkan kode error sekaligus tempat ia berhenti. Mensyaratkan ia berhenti tepat di akhir baris menolak teks yang tersisa. Membaca baris utuh lebih dulu mencegah satu baris buruk memengaruhi sisanya.

    **Praktik.** Structured binding membongkar hasilnya menjadi `end` dan `error`.
    ''')),
])

exam(L, 'conditionals', [
  Q(('Where does a variable declared in `if (auto x = f(); x > 0)` live?', 'Di mana variabel yang dideklarasikan di `if (auto x = f(); x > 0)` hidup?'),
    [('Only in the if and its else', 'Hanya di if dan else-nya'), ('In the whole function', 'Di seluruh fungsi'), ('Globally', 'Secara global')], 0,
    ('A C++17 if with an initialiser.', 'if dengan penginisialisasi dari C++17.')),
  Q(('Can you `switch` on a std::string?', 'Bisakah `switch` dipakai pada std::string?'),
    [('Yes', 'Ya'), ('No, only integral and enum types', 'Tidak, hanya tipe integral dan enum'), ('Only in C++20', 'Hanya di C++20')], 1,
    ('Use if with ==.', 'Pakai if dengan ==.')),
  Q(('What does `enum class` prevent?', 'Apa yang dicegah `enum class`?'),
    [('Silent conversion to int and name clashes', 'Konversi diam-diam ke int dan bentrokan nama'), ('Using switch', 'Memakai switch'), ('Comparisons', 'Perbandingan')], 0,
    ('Values are written Type::Value.', 'Nilainya ditulis Tipe::Nilai.')),
], [
  T(('Grade letters', 'Nilai huruf'),
    ('''
    Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`.
    ''', '''
    Setiap baris berisi sebuah skor. Cetak `<baris> <huruf>` dengan 85 sampai 100 `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Skor di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`.
    '''),
    X(r'''
    #include <charconv>
    #include <iostream>
    #include <optional>
    #include <string>

    int main() {
        std::string line;
        while (std::getline(std::cin, line)) {
            @TODO@
            std::cout << line << '\n';
        }
    }
    '''),
    X(r'''
    #include <charconv>
    #include <iostream>
    #include <optional>
    #include <string>

    std::optional<int> parse(const std::string& s) {
        int v = 0;
        auto [end, error] = std::from_chars(s.data(), s.data() + s.size(), v);
        if (error != std::errc() || end != s.data() + s.size()) {
            return std::nullopt;
        }
        return v;
    }

    std::string letter(std::optional<int> score) {
        if (!score || *score < 0 || *score > 100) {
            return "invalid";
        } else if (*score >= 85) {
            return "A";
        } else if (*score >= 70) {
            return "B";
        } else if (*score >= 55) {
            return "C";
        }
        return "D";
    }

    int main() {
        std::string line;
        while (std::getline(std::cin, line)) {
            std::cout << line << ' ' << letter(parse(line)) << '\n';
        }
    }
    '''),
    [('90\n70\n69\n0\n', '90 A\n70 B\n69 C\n0 D\n'), ('101\n-5\nabc\n', '101 invalid\n-5 invalid\nabc invalid\n'), ('85\n84\n55\n54\n100\n', '85 A\n84 B\n55 C\n54 D\n100 A\n')],
    ('''
    **Theory.** `std::optional<int>` separates "not a number" from the grading logic. After the validity check, an `else if` chain from the highest grade down only needs a lower bound per branch, because higher scores were taken by earlier branches.

    **Practice.** Test both sides of every boundary (84 and 85, 54 and 55).
    ''', '''
    **Teori.** `std::optional<int>` memisahkan "bukan angka" dari logika penilaian. Setelah pemeriksaan keabsahan, rantai `else if` dari nilai tertinggi ke bawah hanya butuh batas bawah di setiap cabang, karena skor yang lebih tinggi sudah diambil cabang sebelumnya.

    **Praktik.** Uji kedua sisi setiap batas (84 dan 85, 54 dan 55).
    ''')),
  T(('Calculator commands', 'Perintah kalkulator'),
    ('''
    Each line is `a op b` with integers and an operator character `+ - * / %`. Use a `switch` on the operator to print the result. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.
    ''', '''
    Setiap baris berisi `a op b` dengan bilangan bulat dan karakter operator `+ - * / %`. Pakai `switch` pada operatornya untuk mencetak hasil. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.
    '''),
    X(r'''
    #include <iostream>

    int main() {
        long a, b;
        char op;
        while (std::cin >> a >> op >> b) {
            @TODO@
            std::cout << a << op << b << '\n';
        }
    }
    '''),
    X(r'''
    #include <iostream>

    int main() {
        long a, b;
        char op;
        while (std::cin >> a >> op >> b) {
            switch (op) {
                case '+': std::cout << a + b << '\n'; break;
                case '-': std::cout << a - b << '\n'; break;
                case '*': std::cout << a * b << '\n'; break;
                case '/':
                case '%':
                    if (b == 0) {
                        std::cout << "error: division by zero\n";
                    } else {
                        std::cout << (op == '/' ? a / b : a % b) << '\n';
                    }
                    break;
                default: std::cout << "error: unknown operator " << op << '\n';
            }
        }
    }
    '''),
    [('3 + 4\n10 / 3\n', '7\n3\n'), ('7 % 0\n2 ^ 3\n', 'error: division by zero\nerror: unknown operator ^\n'), ('-9 / 2\n-9 % 2\n6 * 7\n', '-4\n-1\n42\n')],
    ('''
    **Theory.** `switch` on a `char` jumps straight to the matching case. Grouping `'/'` and `'%'` lets them share the zero check. Division by zero is undefined behaviour, so it is checked before dividing; integer division truncates toward zero, so -9 / 2 is -4.

    **Practice.** `>>` into a `char` skips whitespace and reads the operator.
    ''', '''
    **Teori.** `switch` pada `char` langsung melompat ke case yang cocok. Mengelompokkan `'/'` dan `'%'` membuat keduanya berbagi pemeriksaan nol. Pembagian dengan nol adalah undefined behaviour, jadi diperiksa sebelum membagi; pembagian bilangan bulat memotong ke arah nol, jadi -9 / 2 adalah -4.

    **Praktik.** `>>` ke `char` melewati whitespace lalu membaca operatornya.
    ''')),
])

exam(L, 'loops', [
  Q(('What does `for (auto& x : v) x *= 2;` do?', 'Apa yang dilakukan `for (auto& x : v) x *= 2;`?'),
    [('Doubles every element of v', 'Menggandakan setiap elemen v'), ('Doubles copies only', 'Hanya menggandakan salinannya'), ('Compile error', 'Error kompilasi')], 0,
    ('auto& refers to each element.', 'auto& merujuk ke setiap elemen.')),
  Q(('What is wrong with counting down `for (std::size_t i = n - 1; i >= 0; --i)`?', 'Apa yang salah dengan menghitung mundur `for (std::size_t i = n - 1; i >= 0; --i)`?'),
    [('i >= 0 is always true for unsigned', 'i >= 0 selalu benar untuk unsigned'), ('Nothing', 'Tidak ada'), ('--i is invalid', '--i tidak sah')], 0,
    ('Use i > 0 with index i - 1.', 'Pakai i > 0 dengan indeks i - 1.')),
  Q(('Which statement skips to the next iteration?', 'Pernyataan mana yang melompat ke iterasi berikutnya?'),
    [('`continue`', '`continue`'), ('`break`', '`break`'), ('`return`', '`return`')], 0,
    ('break leaves the loop.', 'break keluar dari loop.')),
], [
  T(('Multiplication table', 'Tabel perkalian'),
    ('''
    Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.
    ''', '''
    Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap angka rata kanan dalam 4 kolom.
    '''),
    X(r'''
    #include <format>
    #include <iostream>

    int main() {
        int n;
        std::cin >> n;
        @TODO@
        std::cout << n << '\n';
    }
    '''),
    X(r'''
    #include <format>
    #include <iostream>

    int main() {
        int n;
        std::cin >> n;
        for (int row = 1; row <= n; ++row) {
            for (int col = 1; col <= n; ++col) {
                std::cout << std::format("{:>4}", row * col);
            }
            std::cout << '\n';
        }
    }
    '''),
    [('3\n', '   1   2   3\n   2   4   6\n   3   6   9\n'), ('1\n', '   1\n'), ('4\n', '   1   2   3   4\n   2   4   6   8\n   3   6   9  12\n   4   8  12  16\n')],
    ('''
    **Theory.** The inner loop runs completely for each turn of the outer one, so the body runs n × n times. Counting from 1 with `<=` matches the table's numbers.

    **Practice.** The newline goes after the inner loop, once per row.
    ''', '''
    **Teori.** Loop dalam berjalan sampai habis untuk setiap putaran loop luar, jadi badannya berjalan n × n kali. Menghitung dari 1 dengan `<=` cocok dengan angka di tabel.

    **Praktik.** Baris baru ditaruh setelah loop dalam, sekali per baris.
    ''')),
  T(('Collatz steps', 'Langkah Collatz'),
    ('''
    Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`. Values can grow beyond 2 billion.
    ''', '''
    Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`. Nilainya bisa melebihi 2 miliar.
    '''),
    X(r'''
    #include <algorithm>
    #include <cstdint>
    #include <iostream>

    int main() {
        std::int64_t start;
        while (std::cin >> start) {
            @TODO@
            std::cout << start << '\n';
        }
    }
    '''),
    X(r'''
    #include <algorithm>
    #include <cstdint>
    #include <iostream>

    int main() {
        std::int64_t start;
        while (std::cin >> start) {
            std::int64_t n = start, peak = start;
            int steps = 0;
            while (n != 1) {
                n = n % 2 == 0 ? n / 2 : 3 * n + 1;
                ++steps;
                peak = std::max(peak, n);
            }
            std::cout << start << ": " << steps << " steps, peak " << peak << '\n';
        }
    }
    '''),
    [('6\n', '6: 8 steps, peak 16\n'), ('1\n7\n', '1: 0 steps, peak 1\n7: 16 steps, peak 52\n'), ('27\n', '27: 111 steps, peak 9232\n')],
    ('''
    **Theory.** `while` fits when the number of turns is not known in advance; the condition is checked first, so 1 takes zero steps. `std::max` keeps a running maximum.

    **Practice.** `std::int64_t` leaves room for large peaks.
    ''', '''
    **Teori.** `while` cocok ketika jumlah putaran tidak diketahui sebelumnya; kondisinya diperiksa lebih dulu, jadi 1 butuh nol langkah. `std::max` menjaga maksimum berjalan.

    **Praktik.** `std::int64_t` memberi ruang untuk puncak yang besar.
    ''')),
])

exam(L, 'functions', [
  Q(('How should a function receive a large vector it only reads?', 'Bagaimana fungsi sebaiknya menerima vector besar yang hanya dibacanya?'),
    [('`const std::vector<int>&`', '`const std::vector<int>&`'), ('`std::vector<int>`', '`std::vector<int>`'), ('`std::vector<int>&`', '`std::vector<int>&`')], 0,
    ('No copy and no changes.', 'Tanpa salinan dan tanpa perubahan.')),
  Q(('What lets two functions share a name?', 'Apa yang membuat dua fungsi bisa berbagi nama?'),
    [('Different parameter types (overloading)', 'Tipe parameter berbeda (overloading)'), ('Different return types only', 'Hanya tipe kembalian berbeda'), ('Nothing', 'Tidak ada')], 0,
    ('The return type alone is not enough.', 'Tipe kembalian saja tidak cukup.')),
  Q(('What is a clean way to return min and max together?', 'Apa cara yang bersih untuk mengembalikan min dan max bersamaan?'),
    [('Return a struct or pair and use structured bindings', 'Kembalikan struct atau pair lalu pakai structured binding'), ('Two return statements', 'Dua pernyataan return'), ('Global variables', 'Variabel global')], 0,
    ('auto [lo, hi] = f();', 'auto [lo, hi] = f();')),
], [
  T(('Prime checker', 'Pengecek bilangan prima'),
    ('''
    Write `bool is_prime(std::int64_t n)` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.
    ''', '''
    Tulis `bool is_prime(std::int64_t n)` lalu pakai: untuk setiap angka masukan `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua angka, cetak `primes: <jumlah>`.
    '''),
    X(r'''
    #include <cstdint>
    #include <iostream>

    bool is_prime(std::int64_t n) {
        @TODO@
        return n == 2;
    }

    int main() {
        std::int64_t n;
        while (std::cin >> n) {
            std::cout << n << ' ' << is_prime(n) << '\n';
        }
    }
    '''),
    X(r'''
    #include <cstdint>
    #include <iostream>

    bool is_prime(std::int64_t n) {
        if (n < 2) {
            return false;
        }
        for (std::int64_t d = 2; d * d <= n; ++d) {
            if (n % d == 0) {
                return false;
            }
        }
        return true;
    }

    int main() {
        std::int64_t n;
        int count = 0;
        while (std::cin >> n) {
            bool prime = is_prime(n);
            count += prime;
            std::cout << n << (prime ? " prime" : " not prime") << '\n';
        }
        std::cout << "primes: " << count << '\n';
    }
    '''),
    [('2\n9\n13\n', '2 prime\n9 not prime\n13 prime\nprimes: 2\n'), ('0\n1\n', '0 not prime\n1 not prime\nprimes: 0\n'), ('97\n1000000007\n1000000008\n', '97 prime\n1000000007 prime\n1000000008 not prime\nprimes: 2\n')],
    ('''
    **Theory.** A divisor above √n pairs with one below √n, so testing while `d * d <= n` is enough: about 31 623 tries for 1 000 000 007. Returning `false` as soon as a divisor is found keeps the function short.

    **Practice.** Handle 0 and 1 first; `count += prime` adds 1 or 0 because `bool` converts to an integer.
    ''', '''
    **Teori.** Pembagi di atas √n berpasangan dengan pembagi di bawah √n, jadi menguji selama `d * d <= n` sudah cukup: sekitar 31 623 percobaan untuk 1 000 000 007. Mengembalikan `false` begitu pembagi ditemukan menjaga fungsinya tetap pendek.

    **Praktik.** Tangani 0 dan 1 lebih dulu; `count += prime` menambahkan 1 atau 0 karena `bool` bisa dikonversi menjadi integer.
    ''')),
  T(('Min, max and mean', 'Min, maks, dan rata-rata'),
    ('''
    Write `std::optional<Stats> stats(const std::vector<int>& v)` where `Stats` holds `min`, `max` and `mean`, returning `std::nullopt` for an empty vector. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.
    ''', '''
    Tulis `std::optional<Stats> stats(const std::vector<int>& v)` dengan `Stats` menyimpan `min`, `max`, dan `mean`, yang mengembalikan `std::nullopt` untuk vector kosong. Setiap baris masukan berisi bilangan bulat dipisah spasi (mungkin tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu desimal, atau `empty`.
    '''),
    X(r'''
    #include <format>
    #include <iostream>
    #include <optional>
    #include <sstream>
    #include <string>
    #include <vector>

    struct Stats {
        int min, max;
        double mean;
    };

    std::optional<Stats> stats(const std::vector<int>& v) {
        @TODO@
        return std::nullopt;
    }

    int main() {
        std::string line;
        while (std::getline(std::cin, line)) {
            std::cout << line << '\n';
        }
    }
    '''),
    X(r'''
    #include <algorithm>
    #include <format>
    #include <iostream>
    #include <numeric>
    #include <optional>
    #include <sstream>
    #include <string>
    #include <vector>

    struct Stats {
        int min, max;
        double mean;
    };

    std::optional<Stats> stats(const std::vector<int>& v) {
        if (v.empty()) {
            return std::nullopt;
        }
        auto [lo, hi] = std::ranges::minmax_element(v);
        double mean = std::accumulate(v.begin(), v.end(), 0L) / static_cast<double>(v.size());
        return Stats{*lo, *hi, mean};
    }

    int main() {
        std::string line;
        while (std::getline(std::cin, line)) {
            std::istringstream in(line);
            std::vector<int> values;
            for (int x; in >> x;) {
                values.push_back(x);
            }
            if (auto s = stats(values)) {
                std::cout << std::format("min={} max={} mean={:.1f}\n", s->min, s->max, s->mean);
            } else {
                std::cout << "empty\n";
            }
        }
    }
    '''),
    [('3 9 4\n', 'min=3 max=9 mean=5.3\n'), ('-5 5\n7\n', 'min=-5 max=5 mean=0.0\nmin=7 max=7 mean=7.0\n'), ('1\n\n2 2 3\n', 'min=1 max=1 mean=1.0\nempty\nmin=2 max=3 mean=2.3\n')],
    ('''
    **Theory.** Returning a struct inside `std::optional` gives three results and an explicit "no result" without output parameters. `std::ranges::minmax_element` finds both ends in one pass and returns iterators, unpacked with structured bindings. `std::accumulate` with `0L` sums into a `long`.

    **Practice.** `for (int x; in >> x;)` reads numbers from the line until none are left.
    ''', '''
    **Teori.** Mengembalikan struct di dalam `std::optional` memberi tiga hasil sekaligus "tanpa hasil" yang eksplisit tanpa parameter output. `std::ranges::minmax_element` menemukan kedua ujung dalam satu kali jalan dan mengembalikan iterator, yang dibongkar dengan structured binding. `std::accumulate` dengan `0L` menjumlahkan ke dalam `long`.

    **Praktik.** `for (int x; in >> x;)` membaca angka dari baris itu sampai habis.
    ''')),
])
