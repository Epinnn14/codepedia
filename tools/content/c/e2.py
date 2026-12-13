import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'c'

exam(L, 'input-output', [
  Q(('Which conversion prints a `size_t`?', 'Konversi mana yang mencetak `size_t`?'),
    [('`%d`', '`%d`'), ('`%zu`', '`%zu`'), ('`%s`', '`%s`')], 1,
    ('A wrong conversion is undefined behaviour.', 'Konversi yang salah adalah undefined behaviour.')),
  Q(('What does `strtol(s, &end, 10)` tell you through `end`?', 'Apa yang diberitahukan `strtol(s, &end, 10)` lewat `end`?'),
    [('Where parsing stopped', 'Di mana parsing berhenti'), ('The error message', 'Pesan error'), ('The length of s', 'Panjang s')], 0,
    ('If *end is not the terminator, there was extra text.', 'Jika *end bukan penutup, ada teks tambahan.')),
  Q(('Why give `%s` in scanf a width like `%19s`?', 'Mengapa `%s` di scanf diberi lebar seperti `%19s`?'),
    [('So it cannot write past a 20-byte array', 'Agar tidak menulis melewati array 20 byte'), ('To read 19 words', 'Untuk membaca 19 kata'), ('It is required', 'Diwajibkan')], 0,
    ('One byte stays for the terminator.', 'Satu byte disisakan untuk penutup.')),
], [
  T(('Receipt table', 'Tabel struk'),
    ('''
    Each input line is `name qty price` (name up to 7 letters). Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.
    ''', '''
    Setiap baris masukan berisi `nama jumlah harga` (nama paling banyak 7 huruf). Cetak satu baris per item: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 diikuti total keseluruhan rata kanan dalam 8.
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        char name[16];
        long qty, price, grand = 0;
        while (scanf("%15s %ld %ld", name, &qty, &price) == 3) {
            grand += qty * price;
            @TODO@
        }
        printf("%ld\n", grand);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        char name[16];
        long qty, price, grand = 0;
        while (scanf("%15s %ld %ld", name, &qty, &price) == 3) {
            grand += qty * price;
            printf("%-8s%3ld %8ld\n", name, qty, qty * price);
        }
        printf("--------------------\n");
        printf("%-12s%8ld\n", "TOTAL", grand);
        return 0;
    }
    '''),
    [('tea 2 5000\ncake 1 18000\n', 'tea       2    10000\ncake      1    18000\n--------------------\nTOTAL          28000\n'),
     ('rice 10 12500\n', 'rice     10   125000\n--------------------\nTOTAL         125000\n'),
     ('a 1 1\nb 2 2\nc 3 3\n', 'a         1        1\nb         2        4\nc         3        9\n--------------------\nTOTAL             14\n')],
    ('''
    **Theory.** In a conversion, `-` left-aligns and the number is the minimum width; longer values are never cut. The columns add up: 8 + 3 + 1 + 8 = 20, matching the separator and `12 + 8` in the total line.

    **Practice.** `scanf` returns 3 for each complete line and something else at the end of input, which ends the loop.
    ''', '''
    **Teori.** Dalam sebuah konversi, `-` meratakan kiri dan angkanya adalah lebar minimum; nilai yang lebih panjang tidak pernah dipotong. Kolom-kolomnya berjumlah: 8 + 3 + 1 + 8 = 20, sama dengan garis pemisah dan `12 + 8` di baris total.

    **Praktik.** `scanf` mengembalikan 3 untuk setiap baris yang lengkap dan nilai lain di akhir input, yang mengakhiri loop.
    ''')),
  T(('Line checker', 'Pemeriksa baris'),
    ('''
    Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (surrounding spaces are not allowed). Then print `sum <s>` of the valid numbers.
    ''', '''
    Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` ketika bukan bilangan bulat yang bersih (spasi di sekelilingnya tidak diizinkan). Lalu cetak `sum <s>` dari angka-angka yang sah.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    int main(void) {
        char line[128];
        int n = 0;
        while (fgets(line, sizeof line, stdin) != NULL) {
            line[strcspn(line, "\n")] = '\0';
            n++;
            @TODO@
            printf("%d: %s\n", n, line);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    int main(void) {
        char line[128];
        int n = 0;
        long sum = 0;
        while (fgets(line, sizeof line, stdin) != NULL) {
            line[strcspn(line, "\n")] = '\0';
            n++;
            if (line[0] == '\0') {
                printf("%d: empty\n", n);
                continue;
            }
            char *end;
            long value = strtol(line, &end, 10);
            if (isspace((unsigned char)line[0]) || *end != '\0' || end == line) {
                printf("%d: bad \"%s\"\n", n, line);
            } else {
                printf("%d: ok %ld\n", n, value);
                sum += value;
            }
        }
        printf("sum %ld\n", sum);
        return 0;
    }
    '''),
    [('21\n12abc\n\n-4\n', '1: ok 21\n2: bad "12abc"\n3: empty\n4: ok -4\nsum 17\n'), ('x\n', '1: bad "x"\nsum 0\n'), (' 5\n5 \n+7\n', '1: bad " 5"\n2: bad "5 "\n3: ok 7\nsum 7\n')],
    ('''
    **Theory.** `strtol` skips leading spaces on its own, so a leading space must be rejected explicitly with `isspace`. After the call, `*end != '\\0'` means trailing text (including a trailing space) and `end == line` means no digits at all. Reading a whole line first keeps one bad line from derailing the rest.

    **Practice.** `+7` is a valid integer for `strtol`.
    ''', '''
    **Teori.** `strtol` melewati spasi di awal dengan sendirinya, jadi spasi di awal harus ditolak secara eksplisit dengan `isspace`. Setelah pemanggilan, `*end != '\\0'` berarti ada teks di belakang (termasuk spasi di belakang) dan `end == line` berarti tidak ada digit sama sekali. Membaca seluruh baris lebih dulu mencegah satu baris buruk merusak sisanya.

    **Praktik.** `+7` adalah bilangan bulat yang sah bagi `strtol`.
    ''')),
])

exam(L, 'conditionals', [
  Q(('Which condition is true in C?', 'Kondisi mana yang benar di C?'),
    [('`if (0)`', '`if (0)`'), ('`if (-1)`', '`if (-1)`'), ('`if (NULL)`', '`if (NULL)`')], 1,
    ('Any non-zero value is true.', 'Nilai bukan nol apa pun dianggap benar.')),
  Q(('What does a missing `break` cause in a switch?', 'Apa akibat `break` yang hilang di switch?'),
    [('Fall-through into the next case', 'Fall-through ke case berikutnya'), ('A compile error', 'Error kompilasi'), ('Nothing', 'Tidak ada')], 0,
    ('Comment intentional fall-through.', 'Beri komentar pada fall-through yang disengaja.')),
  Q(('How do you compare two strings in an if?', 'Bagaimana membandingkan dua string di dalam if?'),
    [('`a == b`', '`a == b`'), ('`strcmp(a, b) == 0`', '`strcmp(a, b) == 0`'), ('`switch`', '`switch`')], 1,
    ('== compares addresses.', '== membandingkan alamat.')),
], [
  T(('Grade letters', 'Nilai huruf'),
    ('''
    Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`.
    ''', '''
    Setiap baris berisi sebuah skor. Cetak `<baris> <huruf>` dengan 85 sampai 100 `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Skor di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    int main(void) {
        char line[64];
        while (fgets(line, sizeof line, stdin) != NULL) {
            line[strcspn(line, "\n")] = '\0';
            @TODO@
            printf("%s\n", line);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    const char *letter(const char *text) {
        char *end;
        long score = strtol(text, &end, 10);
        if (end == text || *end != '\0' || score < 0 || score > 100) {
            return "invalid";
        }
        if (score >= 85) {
            return "A";
        } else if (score >= 70) {
            return "B";
        } else if (score >= 55) {
            return "C";
        }
        return "D";
    }

    int main(void) {
        char line[64];
        while (fgets(line, sizeof line, stdin) != NULL) {
            line[strcspn(line, "\n")] = '\0';
            printf("%s %s\n", line, letter(line));
        }
        return 0;
    }
    '''),
    [('90\n70\n69\n0\n', '90 A\n70 B\n69 C\n0 D\n'), ('101\n-5\nabc\n', '101 invalid\n-5 invalid\nabc invalid\n'), ('85\n84\n55\n54\n100\n', '85 A\n84 B\n55 C\n54 D\n100 A\n')],
    ('''
    **Theory.** Validate first and return early; then an `else if` chain from the highest grade down only needs a lower bound in each test, because higher scores were already taken by earlier branches.

    **Practice.** Test both sides of every boundary (84 and 85, 54 and 55): off-by-one mistakes live there.
    ''', '''
    **Teori.** Validasi dulu lalu kembali lebih awal; setelah itu rantai `else if` dari nilai tertinggi ke bawah hanya butuh batas bawah di setiap pengujian, karena skor yang lebih tinggi sudah diambil cabang sebelumnya.

    **Praktik.** Uji kedua sisi setiap batas (84 dan 85, 54 dan 55): kesalahan selisih satu bersembunyi di sana.
    ''')),
  T(('Calculator commands', 'Perintah kalkulator'),
    ('''
    Each line is `a op b` with integers and an operator character `+ - * / %`. Use a `switch` on the operator to print the result. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.
    ''', '''
    Setiap baris berisi `a op b` dengan bilangan bulat dan karakter operator `+ - * / %`. Pakai `switch` pada operatornya untuk mencetak hasil. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        long a, b;
        char op;
        while (scanf("%ld %c %ld", &a, &op, &b) == 3) {
            @TODO@
            printf("%ld %c %ld\n", a, op, b);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        long a, b;
        char op;
        while (scanf("%ld %c %ld", &a, &op, &b) == 3) {
            switch (op) {
                case '+': printf("%ld\n", a + b); break;
                case '-': printf("%ld\n", a - b); break;
                case '*': printf("%ld\n", a * b); break;
                case '/':
                case '%':
                    if (b == 0) {
                        printf("error: division by zero\n");
                    } else {
                        printf("%ld\n", op == '/' ? a / b : a % b);
                    }
                    break;
                default: printf("error: unknown operator %c\n", op);
            }
        }
        return 0;
    }
    '''),
    [('3 + 4\n10 / 3\n', '7\n3\n'), ('7 % 0\n2 ^ 3\n', 'error: division by zero\nerror: unknown operator ^\n'), ('-9 / 2\n-9 % 2\n6 * 7\n', '-4\n-1\n42\n')],
    ('''
    **Theory.** `switch` on a `char` jumps straight to the matching case. Grouping `'/'` and `'%'` lets both share the zero check, a deliberate use of fall-through. Division truncates toward zero, so -9 / 2 is -4 and -9 % 2 is -1.

    **Practice.** `%c` in scanf with a space before it (`" %c"`, here provided by the space after `%ld`) skips spaces before reading the operator.
    ''', '''
    **Teori.** `switch` pada `char` langsung melompat ke case yang cocok. Mengelompokkan `'/'` dan `'%'` membuat keduanya berbagi pemeriksaan nol, pemakaian fall-through yang disengaja. Pembagian memotong ke arah nol, jadi -9 / 2 adalah -4 dan -9 % 2 adalah -1.

    **Praktik.** `%c` di scanf dengan spasi di depannya (`" %c"`, di sini disediakan oleh spasi setelah `%ld`) melewati spasi sebelum membaca operatornya.
    ''')),
])

exam(L, 'loops', [
  Q(('What does `continue` do in a for loop?', 'Apa yang dilakukan `continue` di loop for?'),
    [('Leaves the loop', 'Keluar dari loop'), ('Skips to the step and the next check', 'Melompat ke langkah dan pemeriksaan berikutnya'), ('Restarts from i = 0', 'Mulai lagi dari i = 0')], 1,
    ('The i++ still runs.', 'i++ tetap berjalan.')),
  Q(('Which loop always runs its body at least once?', 'Loop mana yang selalu menjalankan badannya setidaknya sekali?'),
    [('for', 'for'), ('while', 'while'), ('do-while', 'do-while')], 2,
    ('It checks at the end.', 'Ia memeriksa di akhir.')),
  Q(('What is wrong with `for (int i = 0; i <= n; i++) a[i] = 0;` for an array of n ints?', 'Apa yang salah dengan `for (int i = 0; i <= n; i++) a[i] = 0;` untuk array berisi n int?'),
    [('Nothing', 'Tidak ada'), ('It writes a[n], one past the end', 'Ia menulis a[n], satu melewati akhir'), ('It skips a[0]', 'Ia melewati a[0]')], 1,
    ('Use i < n.', 'Pakai i < n.')),
], [
  T(('Multiplication table', 'Tabel perkalian'),
    ('''
    Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.
    ''', '''
    Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap angka rata kanan dalam 4 kolom.
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        int n;
        if (scanf("%d", &n) != 1) {
            return 1;
        }
        @TODO@
        printf("%d\n", n);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        int n;
        if (scanf("%d", &n) != 1) {
            return 1;
        }
        for (int row = 1; row <= n; row++) {
            for (int col = 1; col <= n; col++) {
                printf("%4d", row * col);
            }
            printf("\n");
        }
        return 0;
    }
    '''),
    [('3\n', '   1   2   3\n   2   4   6\n   3   6   9\n'), ('1\n', '   1\n'), ('4\n', '   1   2   3   4\n   2   4   6   8\n   3   6   9  12\n   4   8  12  16\n')],
    ('''
    **Theory.** The inner loop runs completely for each turn of the outer loop, so the body runs n × n times. Counting from 1 with `<=` matches the table's numbers directly.

    **Practice.** `%4d` keeps the columns straight; the newline goes after the inner loop, not inside it.
    ''', '''
    **Teori.** Loop dalam berjalan sampai habis untuk setiap putaran loop luar, jadi badannya berjalan n × n kali. Menghitung dari 1 dengan `<=` langsung cocok dengan angka di tabel.

    **Praktik.** `%4d` menjaga kolom tetap lurus; baris baru ditaruh setelah loop dalam, bukan di dalamnya.
    ''')),
  T(('Collatz steps', 'Langkah Collatz'),
    ('''
    Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`. Values can grow beyond 2 billion.
    ''', '''
    Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`. Nilainya bisa melebihi 2 miliar.
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        long long start;
        while (scanf("%lld", &start) == 1) {
            @TODO@
            printf("%lld\n", start);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        long long start;
        while (scanf("%lld", &start) == 1) {
            long long n = start, peak = start;
            int steps = 0;
            while (n != 1) {
                n = n % 2 == 0 ? n / 2 : 3 * n + 1;
                steps++;
                if (n > peak) {
                    peak = n;
                }
            }
            printf("%lld: %d steps, peak %lld\n", start, steps, peak);
        }
        return 0;
    }
    '''),
    [('6\n', '6: 8 steps, peak 16\n'), ('1\n7\n', '1: 0 steps, peak 1\n7: 16 steps, peak 52\n'), ('27\n', '27: 111 steps, peak 9232\n')],
    ('''
    **Theory.** `while` fits when the number of turns is unknown; its condition is checked before each turn, so `1` takes zero steps. A running maximum starts at the first value and is updated after each step.

    **Practice.** `long long` gives room for large peaks; `int` could overflow for some starts.
    ''', '''
    **Teori.** `while` cocok ketika jumlah putarannya tidak diketahui; kondisinya diperiksa sebelum setiap putaran, jadi `1` butuh nol langkah. Maksimum berjalan dimulai dari nilai pertama dan diperbarui setelah setiap langkah.

    **Praktik.** `long long` memberi ruang untuk puncak yang besar; `int` bisa overflow untuk sebagian nilai awal.
    ''')),
])

exam(L, 'functions', [
  Q(('Why write a prototype above main?', 'Mengapa menulis prototipe di atas main?'),
    [('So main can call a function defined below it', 'Agar main bisa memanggil fungsi yang didefinisikan di bawahnya'), ('For speed', 'Demi kecepatan'), ('It is required for every function', 'Wajib untuk setiap fungsi')], 0,
    ('A function must be declared before use.', 'Fungsi harus dideklarasikan sebelum dipakai.')),
  Q(('How does a C function return two results?', 'Bagaimana fungsi C mengembalikan dua hasil?'),
    [('Through pointer parameters, or by returning a struct', 'Lewat parameter pointer, atau mengembalikan struct'), ('return a, b;', 'return a, b;'), ('It cannot', 'Tidak bisa')], 0,
    ('The caller passes &x for each output.', 'Pemanggil mengirim &x untuk setiap output.')),
  Q(('What does `const int *values` promise?', 'Apa yang dijanjikan `const int *values`?'),
    [('The function will not change the ints through this pointer', 'Fungsi tidak akan mengubah int lewat pointer ini'), ('The pointer never moves', 'Pointer tidak pernah berpindah'), ('Nothing', 'Tidak ada')], 0,
    ('The compiler rejects writes through it.', 'Compiler menolak penulisan lewat pointer itu.')),
], [
  T(('Prime checker', 'Pengecek bilangan prima'),
    ('''
    Write `bool is_prime(long long n)` and use it: for each input line `n` print `<n> prime` or `<n> not prime`. After all lines, print `primes: <count>`.
    ''', '''
    Tulis `bool is_prime(long long n)` lalu pakai: untuk setiap baris masukan `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua baris, cetak `primes: <jumlah>`.
    '''),
    CF(r'''
    #include <stdbool.h>
    #include <stdio.h>

    bool is_prime(long long n) {
        @TODO@
        return n == 2;
    }

    int main(void) {
        long long n;
        while (scanf("%lld", &n) == 1) {
            printf("%lld %d\n", n, is_prime(n));
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdbool.h>
    #include <stdio.h>

    bool is_prime(long long n) {
        if (n < 2) {
            return false;
        }
        for (long long d = 2; d * d <= n; d++) {
            if (n % d == 0) {
                return false;
            }
        }
        return true;
    }

    int main(void) {
        long long n;
        int count = 0;
        while (scanf("%lld", &n) == 1) {
            if (is_prime(n)) {
                count++;
                printf("%lld prime\n", n);
            } else {
                printf("%lld not prime\n", n);
            }
        }
        printf("primes: %d\n", count);
        return 0;
    }
    '''),
    [('2\n9\n13\n', '2 prime\n9 not prime\n13 prime\nprimes: 2\n'), ('0\n1\n', '0 not prime\n1 not prime\nprimes: 0\n'), ('97\n1000000007\n1000000008\n', '97 prime\n1000000007 prime\n1000000008 not prime\nprimes: 2\n')],
    ('''
    **Theory.** Any divisor above √n pairs with one below √n, so testing while `d * d <= n` is enough: about 31 623 tries for 1 000 000 007. Returning early as soon as a divisor is found keeps the function short.

    **Practice.** Handle 0 and 1 first, and use `long long` for `d * d` so it cannot overflow near the top of the range.
    ''', '''
    **Teori.** Setiap pembagi di atas √n berpasangan dengan pembagi di bawah √n, jadi menguji selama `d * d <= n` sudah cukup: sekitar 31 623 percobaan untuk 1 000 000 007. Kembali lebih awal begitu pembagi ditemukan menjaga fungsinya tetap pendek.

    **Praktik.** Tangani 0 dan 1 lebih dulu, dan pakai `long long` untuk `d * d` agar tidak overflow di dekat batas atas.
    ''')),
  T(('Min, max and mean', 'Min, maks, dan rata-rata'),
    ('''
    Write `int stats(const int *values, size_t n, int *min, int *max, double *mean)` that fills the three outputs and returns 1, or returns 0 for an empty array. The first input line is a count `n`, the second has `n` integers (n may be 0, at most 100). Print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.
    ''', '''
    Tulis `int stats(const int *values, size_t n, int *min, int *max, double *mean)` yang mengisi ketiga output dan mengembalikan 1, atau mengembalikan 0 untuk array kosong. Baris pertama masukan adalah jumlah `n`, baris kedua berisi `n` bilangan bulat (n boleh 0, paling banyak 100). Cetak `min=<a> max=<b> mean=<m>` dengan satu desimal, atau `empty`.
    '''),
    CF(r'''
    #include <stdio.h>

    int stats(const int *values, size_t n, int *min, int *max, double *mean) {
        @TODO@
        return 0;
    }

    int main(void) {
        size_t n;
        int values[100];
        if (scanf("%zu", &n) != 1 || n > 100) {
            return 1;
        }
        for (size_t i = 0; i < n; i++) {
            scanf("%d", &values[i]);
        }
        int lo, hi;
        double mean;
        printf("%d\n", stats(values, n, &lo, &hi, &mean));
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    int stats(const int *values, size_t n, int *min, int *max, double *mean) {
        if (n == 0) {
            return 0;
        }
        long sum = 0;
        *min = *max = values[0];
        for (size_t i = 0; i < n; i++) {
            if (values[i] < *min) {
                *min = values[i];
            }
            if (values[i] > *max) {
                *max = values[i];
            }
            sum += values[i];
        }
        *mean = (double)sum / n;
        return 1;
    }

    int main(void) {
        size_t n;
        int values[100];
        if (scanf("%zu", &n) != 1 || n > 100) {
            return 1;
        }
        for (size_t i = 0; i < n; i++) {
            scanf("%d", &values[i]);
        }
        int lo, hi;
        double mean;
        if (stats(values, n, &lo, &hi, &mean)) {
            printf("min=%d max=%d mean=%.1f\n", lo, hi, mean);
        } else {
            printf("empty\n");
        }
        return 0;
    }
    '''),
    [('3\n3 9 4\n', 'min=3 max=9 mean=5.3\n'), ('2\n-5 5\n', 'min=-5 max=5 mean=0.0\n'), ('0\n', 'empty\n')],
    ('''
    **Theory.** C returns one value, so the three results go out through pointers the caller provides, and the return value says whether they are valid. `const int *` lets the function read the array without being able to change it. Casting `sum` to `double` before dividing keeps the fraction.

    **Practice.** Starting `min` and `max` at the first element avoids magic starting values like `INT_MAX`.
    ''', '''
    **Teori.** C mengembalikan satu nilai, jadi ketiga hasil keluar lewat pointer yang disediakan pemanggil, dan nilai kembaliannya menyatakan apakah hasil itu sah. `const int *` membuat fungsi bisa membaca array tanpa bisa mengubahnya. Meng-cast `sum` ke `double` sebelum membagi mempertahankan pecahannya.

    **Praktik.** Memulai `min` dan `max` dari elemen pertama menghindari nilai awal ajaib seperti `INT_MAX`.
    ''')),
])
