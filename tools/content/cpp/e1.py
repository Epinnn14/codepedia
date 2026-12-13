import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

exam(L, 'intro', [
  Q(('Which header provides `std::cout`?', 'Header mana yang menyediakan `std::cout`?'),
    [('`<iostream>`', '`<iostream>`'), ('`<stdio.h>`', '`<stdio.h>`'), ('`<string>`', '`<string>`')], 0,
    ('<format> provides std::format.', '<format> menyediakan std::format.')),
  Q(('What does `std::format("{} + {}", 2, 3)` return?', 'Apa yang dikembalikan `std::format("{} + {}", 2, 3)`?'),
    [('The string "2 + 3"', 'String "2 + 3"'), ('5', '5'), ('It prints directly', 'Langsung mencetak')], 0,
    ('Send it to std::cout to print.', 'Kirim ke std::cout untuk mencetak.')),
  Q(('What happens with `v.at(5)` on a 2-element vector on this page?', 'Apa yang terjadi pada `v.at(5)` untuk vector berisi 2 elemen di halaman ini?'),
    [('The program stops with an out_of_range message', 'Program berhenti dengan pesan out_of_range'), ('It returns 0', 'Mengembalikan 0'), ('It reads garbage', 'Membaca sampah')], 0,
    ('With exceptions on, it would throw.', 'Dengan exception menyala, ia akan melempar.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to C++.` and `<name> has <n> characters.` where `n` is the name's length.
    ''', '''
    Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to C++.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.
    '''),
    X(r'''
    #include <iostream>
    #include <string>

    int main() {
        std::string name;
        std::getline(std::cin, name);
        @TODO@
        std::cout << name << '\n';
    }
    '''),
    X(r'''
    #include <iostream>
    #include <string>

    int main() {
        std::string name;
        std::getline(std::cin, name);
        std::cout << "Hello, " << name << "!\n";
        std::cout << "Welcome to C++.\n";
        std::cout << name << " has " << name.size() << " characters.\n";
    }
    '''),
    [('Sari\n', 'Hello, Sari!\nWelcome to C++.\nSari has 4 characters.\n'), ('Budi Santoso\n', 'Hello, Budi Santoso!\nWelcome to C++.\nBudi Santoso has 12 characters.\n'), ('Al\n', 'Hello, Al!\nWelcome to C++.\nAl has 2 characters.\n')],
    ('''
    **Theory.** `std::getline` reads the whole line without its newline, so names with spaces stay intact; `std::cin >> name` would stop at the first space. `name.size()` counts bytes, which equals characters for ASCII names.

    **Practice.** `<<` chains several values in one statement.
    ''', '''
    **Teori.** `std::getline` membaca seluruh baris tanpa karakter baris barunya, jadi nama berspasi tetap utuh; `std::cin >> name` akan berhenti di spasi pertama. `name.size()` menghitung byte, yang sama dengan jumlah karakter untuk nama ASCII.

    **Praktik.** `<<` merangkai beberapa nilai dalam satu pernyataan.
    ''')),
  T(('Name in a box', 'Nama dalam kotak'),
    ('''
    Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.
    ''', '''
    Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.
    '''),
    X(r'''
    #include <iostream>
    #include <string>

    int main() {
        std::string name;
        std::getline(std::cin, name);
        @TODO@
        std::cout << "| " << name << " |\n";
    }
    '''),
    X(r'''
    #include <iostream>
    #include <string>

    int main() {
        std::string name;
        std::getline(std::cin, name);
        const std::string edge = "+" + std::string(name.size() + 2, '-') + "+";
        std::cout << edge << '\n' << "| " << name << " |\n" << edge << '\n';
    }
    '''),
    [('Ana\n', '+-----+\n| Ana |\n+-----+\n'), ('C\n', '+---+\n| C |\n+---+\n'), ('Dwi Lestari\n', '+-------------+\n| Dwi Lestari |\n+-------------+\n')],
    ('''
    **Theory.** `std::string(count, ch)` builds a string of one repeated character, and `+` joins strings. Building the edge once and printing it twice keeps the top and bottom identical.

    **Practice.** `const` documents that the edge does not change after it is built.
    ''', '''
    **Teori.** `std::string(jumlah, ch)` membangun string berisi satu karakter yang diulang, dan `+` menggabungkan string. Membangun garis tepi sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

    **Praktik.** `const` mendokumentasikan bahwa garis tepinya tidak berubah setelah dibangun.
    ''')),
])

exam(L, 'variables', [
  Q(('What does `int n{3.9};` do?', 'Apa yang dilakukan `int n{3.9};`?'),
    [('Stores 3', 'Menyimpan 3'), ('Fails to compile: narrowing', 'Gagal dikompilasi: narrowing'), ('Stores 4', 'Menyimpan 4')], 1,
    ('`int n = 3.9;` would silently store 3.', '`int n = 3.9;` akan diam-diam menyimpan 3.')),
  Q(('What is `auto x = 2.5;`?', 'Apa tipe `auto x = 2.5;`?'),
    [('float', 'float'), ('double', 'double'), ('int', 'int')], 1,
    ('Decimal literals are double.', 'Literal desimal bertipe double.')),
  Q(('Which value must be known at compile time?', 'Nilai mana yang harus diketahui saat kompilasi?'),
    [('`constexpr int N = 10;`', '`constexpr int N = 10;`'), ('`const int n = read();`', '`const int n = read();`'), ('`int n = 10;`', '`int n = 10;`')], 0,
    ('const only forbids changes.', 'const hanya melarang perubahan.')),
], [
  T(('Shopping total', 'Total belanja'),
    ('''
    The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion.
    ''', '''
    Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah) dan `total <s + t>`. Subtotal bisa melebihi 4 miliar.
    '''),
    X(r'''
    #include <cstdint>
    #include <iostream>

    int main() {
        std::int64_t price, qty;
        std::cin >> price >> qty;
        @TODO@
        std::cout << price << ' ' << qty << '\n';
    }
    '''),
    X(r'''
    #include <cstdint>
    #include <iostream>

    int main() {
        std::int64_t price, qty;
        std::cin >> price >> qty;
        const std::int64_t subtotal = price * qty;
        const std::int64_t tax = subtotal * 11 / 100;
        std::cout << "subtotal " << subtotal << '\n' << "tax " << tax << '\n' << "total " << subtotal + tax << '\n';
    }
    '''),
    [('12500\n3\n', 'subtotal 37500\ntax 4125\ntotal 41625\n'), ('999\n1\n', 'subtotal 999\ntax 109\ntotal 1108\n'), ('3000000000\n4\n', 'subtotal 12000000000\ntax 1320000000\ntotal 13320000000\n')],
    ('''
    **Theory.** `int` is 32 bits (up to about 2.1 billion), so 12 billion needs `std::int64_t` from `<cstdint>`, which has the same size on every platform. Integer division truncates, so `* 11 / 100` rounds down; multiplying first keeps precision.

    **Practice.** `const` on the computed values says they are not changed later.
    ''', '''
    **Teori.** `int` berukuran 32 bit (sampai sekitar 2,1 miliar), jadi 12 miliar butuh `std::int64_t` dari `<cstdint>`, yang ukurannya sama di setiap platform. Pembagian bilangan bulat memotong, jadi `* 11 / 100` membulatkan ke bawah; mengalikan dulu menjaga ketelitian.

    **Praktik.** `const` pada nilai yang dihitung menyatakan nilai itu tidak diubah kemudian.
    ''')),
  T(('Swap and describe', 'Tukar dan jelaskan'),
    ('''
    Read two integers `a` and `b` (may be negative). Swap them with `std::swap` and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.
    ''', '''
    Baca dua bilangan bulat `a` dan `b` (bisa negatif). Tukar keduanya dengan `std::swap` lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata-rata>` dengan rata-rata satu angka desimal.
    '''),
    X(r'''
    #include <format>
    #include <iostream>
    #include <utility>

    int main() {
        int a, b;
        std::cin >> a >> b;
        @TODO@
        std::cout << a << ' ' << b << '\n';
    }
    '''),
    X(r'''
    #include <format>
    #include <iostream>
    #include <utility>

    int main() {
        int a, b;
        std::cin >> a >> b;
        std::swap(a, b);
        std::cout << std::format("a={} b={}\n", a, b);
        std::cout << std::format("sum={} average={:.1f}\n", a + b, (a + b) / 2.0);
    }
    '''),
    [('3\n8\n', 'a=8 b=3\nsum=11 average=5.5\n'), ('-4\n10\n', 'a=10 b=-4\nsum=6 average=3.0\n'), ('7\n-7\n', 'a=-7 b=7\nsum=0 average=0.0\n')],
    ('''
    **Theory.** `std::swap` from `<utility>` exchanges two variables (it takes them by reference). Dividing by `2.0` makes the division happen in `double`; `(a + b) / 2` would truncate 5.5 to 5.

    **Practice.** `{:.1f}` in `std::format` prints exactly one decimal.
    ''', '''
    **Teori.** `std::swap` dari `<utility>` menukar dua variabel (menerima keduanya by reference). Membagi dengan `2.0` membuat pembagian terjadi dalam `double`; `(a + b) / 2` akan memotong 5,5 menjadi 5.

    **Praktik.** `{:.1f}` di `std::format` mencetak tepat satu desimal.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `-7 % 2` in C++?', 'Berapa `-7 % 2` di C++?'),
    [('1', '1'), ('-1', '-1'), ('0', '0')], 1,
    ('The remainder takes the sign of the left operand.', 'Sisa bagi mengikuti tanda operan kiri.')),
  Q(('How does `std::string` compare with `<`?', 'Bagaimana `std::string` dibandingkan dengan `<`?'),
    [('Alphabetically by bytes', 'Menurut abjad berdasarkan byte'), ('By length', 'Berdasarkan panjang'), ('By address', 'Berdasarkan alamat')], 0,
    ('Upper case sorts before lower case.', 'Huruf kapital terurut sebelum huruf kecil.')),
  Q(('What does `std::round(2.5)` return?', 'Apa yang dikembalikan `std::round(2.5)`?'),
    [('2', '2'), ('3', '3'), ('2.5', '2.5')], 1,
    ('Halves round away from zero.', 'Setengah dibulatkan menjauhi nol.')),
], [
  T(('Time split', 'Pecah waktu'),
    ('''
    Read a number of seconds (0 or more, fits in an int). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.
    ''', '''
    Baca jumlah detik (0 atau lebih, muat di int). Cetak sebagai `H:MM:SS`, jam tanpa nol di depan, sedangkan menit dan detik dua digit.
    '''),
    X(r'''
    #include <format>
    #include <iostream>

    int main() {
        int total;
        std::cin >> total;
        @TODO@
        std::cout << total << '\n';
    }
    '''),
    X(r'''
    #include <format>
    #include <iostream>

    int main() {
        int total;
        std::cin >> total;
        std::cout << std::format("{}:{:02}:{:02}\n", total / 3600, total % 3600 / 60, total % 60);
    }
    '''),
    [('3725\n', '1:02:05\n'), ('59\n', '0:00:59\n'), ('90000\n', '25:00:00\n')],
    ('''
    **Theory.** Integer `/` gives the whole quotient and `%` the remainder. `total % 3600 / 60` takes what is left after full hours and turns it into minutes; `%` and `/` share a precedence level and run left to right.

    **Practice.** `{:02}` pads with zeros to two digits.
    ''', '''
    **Teori.** `/` pada integer memberi hasil bagi bulat dan `%` sisanya. `total % 3600 / 60` mengambil sisa setelah jam penuh lalu mengubahnya menjadi menit; `%` dan `/` punya tingkat prioritas yang sama dan dijalankan dari kiri ke kanan.

    **Praktik.** `{:02}` mengisi nol sampai dua digit.
    ''')),
  T(('Safe add', 'Penjumlahan aman'),
    ('''
    Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in a `std::uint8_t`, otherwise `a+b=overflow`.
    ''', '''
    Setiap baris berisi dua angka `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` ketika jumlahnya muat di `std::uint8_t`, selain itu `a+b=overflow`.
    '''),
    X(r'''
    #include <cstdint>
    #include <iostream>
    #include <limits>

    int main() {
        int a, b;
        while (std::cin >> a >> b) {
            @TODO@
            std::cout << a << ' ' << b << '\n';
        }
    }
    '''),
    X(r'''
    #include <cstdint>
    #include <iostream>
    #include <limits>

    int main() {
        int a, b;
        while (std::cin >> a >> b) {
            constexpr int limit = std::numeric_limits<std::uint8_t>::max();
            std::cout << a << '+' << b << '=';
            if (a > limit - b) {
                std::cout << "overflow\n";
            } else {
                int sum = a + b;
                std::cout << sum << (sum % 2 == 0 ? " even" : " odd") << '\n';
            }
        }
    }
    '''),
    [('1 2\n200 55\n', '1+2=3 odd\n200+55=255 odd\n'), ('250 10\n', '250+10=overflow\n'), ('0 0\n128 128\n100 28\n', '0+0=0 even\n128+128=overflow\n100+28=128 even\n')],
    ('''
    **Theory.** `std::numeric_limits<std::uint8_t>::max()` is 255. Testing `a > limit - b` rearranges `a + b > limit` so the test itself cannot overflow. Reading into `int` rather than `std::uint8_t` matters: `>>` into a `uint8_t` reads a single **character**, not a number.

    **Practice.** `while (std::cin >> a >> b)` stops at the end of input.
    ''', '''
    **Teori.** `std::numeric_limits<std::uint8_t>::max()` bernilai 255. Menguji `a > limit - b` menyusun ulang `a + b > limit` sehingga pengujiannya sendiri tidak bisa overflow. Membaca ke `int` alih-alih `std::uint8_t` itu penting: `>>` ke `uint8_t` membaca satu **karakter**, bukan angka.

    **Praktik.** `while (std::cin >> a >> b)` berhenti di akhir input.
    ''')),
])

exam(L, 'strings', [
  Q(('What does `s.substr(2, 3)` return for s = "abcdefg"?', 'Apa yang dikembalikan `s.substr(2, 3)` untuk s = "abcdefg"?'),
    [('"cde"', '"cde"'), ('"bcd"', '"bcd"'), ('"cd"', '"cd"')], 0,
    ('Start at index 2, take 3 characters.', 'Mulai di indeks 2, ambil 3 karakter.')),
  Q(('What does `std::string_view` own?', 'Apa yang dimiliki `std::string_view`?'),
    [('Nothing, it views characters owned elsewhere', 'Tidak ada, ia melihat karakter yang dimiliki pihak lain'), ('A copy of the text', 'Salinan teks'), ('A file', 'Sebuah file')], 0,
    ('It must not outlive the text.', 'Ia tidak boleh hidup lebih lama dari teksnya.')),
  Q(('How do you test whether `s` contains "abc"?', 'Bagaimana menguji apakah `s` berisi "abc"?'),
    [('`s.find("abc") != std::string::npos`', '`s.find("abc") != std::string::npos`'), ('`s == "abc"`', '`s == "abc"`'), ('`s.size() > 3`', '`s.size() > 3`')], 0,
    ('C++23 adds contains().', 'C++23 menambahkan contains().')),
], [
  T(('Initials and title case', 'Inisial dan huruf kapital'),
    ('''
    Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.
    ''', '''
    Baca nama lengkap (huruf ASCII, kata dipisahkan satu spasi atau lebih). Cetak nama dalam title case (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.
    '''),
    X(r'''
    #include <cctype>
    #include <iostream>
    #include <sstream>
    #include <string>

    int main() {
        std::string line;
        std::getline(std::cin, line);
        @TODO@
        std::cout << line << '\n';
    }
    '''),
    X(r'''
    #include <cctype>
    #include <iostream>
    #include <sstream>
    #include <string>

    int main() {
        std::string line;
        std::getline(std::cin, line);
        std::istringstream words(line);
        std::string word, titled, initials;
        while (words >> word) {
            for (std::size_t i = 0; i < word.size(); ++i) {
                auto c = static_cast<unsigned char>(word[i]);
                word[i] = static_cast<char>(i == 0 ? std::toupper(c) : std::tolower(c));
            }
            titled += (titled.empty() ? "" : " ") + word;
            initials += word[0];
            initials += '.';
        }
        std::cout << titled << '\n' << initials << '\n';
    }
    '''),
    [('budi santoso\n', 'Budi Santoso\nB.S.\n'), ('  siti   NURHALIZA  binti  ahmad\n', 'Siti Nurhaliza Binti Ahmad\nS.N.B.A.\n'), ('x\n', 'X\nX.\n')],
    ('''
    **Theory.** `>>` from an `std::istringstream` skips any amount of whitespace, so it splits words and collapses extra spaces for free. Each character is cast to `unsigned char` before `std::toupper`/`std::tolower`, which avoids undefined behaviour for bytes above 127.

    **Practice.** Adding a separator only when `titled` is not empty avoids a leading space.
    ''', '''
    **Teori.** `>>` dari `std::istringstream` melewati whitespace sebanyak apa pun, jadi ia memecah kata dan meringkas spasi berlebih dengan sendirinya. Setiap karakter di-cast ke `unsigned char` sebelum `std::toupper`/`std::tolower`, yang menghindari undefined behaviour untuk byte di atas 127.

    **Praktik.** Menambahkan pemisah hanya ketika `titled` tidak kosong menghindari spasi di awal.
    ''')),
  T(('Palindrome check', 'Cek palindrom'),
    ('''
    Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.
    ''', '''
    Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan besar kecil huruf. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.
    '''),
    X(r'''
    #include <algorithm>
    #include <cctype>
    #include <iostream>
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
    #include <algorithm>
    #include <cctype>
    #include <iostream>
    #include <string>

    int main() {
        std::string line;
        while (std::getline(std::cin, line)) {
            std::string clean;
            for (unsigned char c : line) {
                if (std::isalnum(c)) {
                    clean += static_cast<char>(std::tolower(c));
                }
            }
            bool same = std::equal(clean.begin(), clean.begin() + clean.size() / 2, clean.rbegin());
            std::cout << (same ? "yes" : "no") << '\n';
        }
    }
    '''),
    [('Kasur ini rusak\nhello\n', 'yes\nno\n'), ('A man, a plan, a canal: Panama!\n', 'yes\n'), ('12321\n123\nNo lemon, no melon\n', 'yes\nno\nyes\n')],
    ('''
    **Theory.** First build a cleaned, lower-case copy; then `std::equal` compares the first half with the string read backwards through reverse iterators (`rbegin`), with no reversed copy needed.

    **Practice.** Looping with `unsigned char c` gives the ctype functions a safe value directly.
    ''', '''
    **Teori.** Pertama bangun salinan yang bersih dan berhuruf kecil; lalu `std::equal` membandingkan separuh pertama dengan string yang dibaca terbalik lewat iterator terbalik (`rbegin`), tanpa perlu salinan terbalik.

    **Praktik.** Loop dengan `unsigned char c` langsung memberi fungsi ctype nilai yang aman.
    ''')),
])
