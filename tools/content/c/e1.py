import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'c'

exam(L, 'intro', [
  Q(('What must `main` return when a C program succeeds?', 'Apa yang harus dikembalikan `main` ketika program C berhasil?'),
    [('`0`', '`0`'), ('`1`', '`1`'), ('Nothing', 'Tidak ada')], 0,
    ('Non-zero signals failure to the operating system.', 'Bukan nol menandakan kegagalan bagi sistem operasi.')),
  Q(('What does `printf("%d\\n", 5)` print?', 'Apa yang dicetak `printf("%d\\n", 5)`?'),
    [('`%d`', '`%d`'), ('`5` and a newline', '`5` dan baris baru'), ('`5\\n` literally', '`5\\n` apa adanya')], 1,
    ('%d is replaced by the int argument.', '%d diganti dengan argumen int.')),
  Q(('Is reading past the end of an array caught by C?', 'Apakah membaca melewati akhir array ditangkap oleh C?'),
    [('Yes, always', 'Ya, selalu'), ('No, it is undefined behaviour', 'Tidak, itu undefined behaviour'), ('Only at compile time', 'Hanya saat kompilasi')], 1,
    ('Use assert and careful bounds.', 'Pakai assert dan batas yang cermat.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line (letters and spaces only, at most 50 characters) and print exactly three lines: `Hello, <name>!`, `Welcome to C.` and `<name> has <n> characters.` where `n` is the length of the name.
    ''', '''
    Baca nama dari baris pertama (hanya huruf dan spasi, paling banyak 50 karakter) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to C.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <string.h>

    int main(void) {
        char name[64];
        if (fgets(name, sizeof name, stdin) == NULL) {
            return 1;
        }
        name[strcspn(name, "\n")] = '\0';
        @TODO@
        printf("%s\n", name);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <string.h>

    int main(void) {
        char name[64];
        if (fgets(name, sizeof name, stdin) == NULL) {
            return 1;
        }
        name[strcspn(name, "\n")] = '\0';
        printf("Hello, %s!\n", name);
        printf("Welcome to C.\n");
        printf("%s has %zu characters.\n", name, strlen(name));
        return 0;
    }
    '''),
    [('Sari\n', 'Hello, Sari!\nWelcome to C.\nSari has 4 characters.\n'), ('Budi Santoso\n', 'Hello, Budi Santoso!\nWelcome to C.\nBudi Santoso has 12 characters.\n'), ('Al\n', 'Hello, Al!\nWelcome to C.\nAl has 2 characters.\n')],
    ('''
    **Theory.** `fgets` reads one line including its newline; `strcspn(name, "\\n")` finds the position of the newline (or the end) and writing `'\\0'` there cuts it off. `strlen` counts bytes up to the terminator and returns a `size_t`, printed with `%zu`.

    **Practice.** Without removing the newline, `Hello, Sari` would be followed by a line break before the `!`.
    ''', '''
    **Teori.** `fgets` membaca satu baris beserta karakter baris barunya; `strcspn(name, "\\n")` menemukan posisi baris baru itu (atau akhir string) dan menulis `'\\0'` di sana memotongnya. `strlen` menghitung byte sampai penutup dan mengembalikan `size_t`, yang dicetak dengan `%zu`.

    **Praktik.** Tanpa membuang baris barunya, `Hello, Sari` akan diikuti pindah baris sebelum `!`.
    ''')),
  T(('Name in a box', 'Nama dalam kotak'),
    ('''
    Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.
    ''', '''
    Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <string.h>

    int main(void) {
        char name[64];
        if (fgets(name, sizeof name, stdin) == NULL) {
            return 1;
        }
        name[strcspn(name, "\n")] = '\0';
        @TODO@
        printf("| %s |\n", name);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <string.h>

    void edge(size_t width) {
        putchar('+');
        for (size_t i = 0; i < width; i++) {
            putchar('-');
        }
        printf("+\n");
    }

    int main(void) {
        char name[64];
        if (fgets(name, sizeof name, stdin) == NULL) {
            return 1;
        }
        name[strcspn(name, "\n")] = '\0';
        size_t width = strlen(name) + 2;
        edge(width);
        printf("| %s |\n", name);
        edge(width);
        return 0;
    }
    '''),
    [('Ana\n', '+-----+\n| Ana |\n+-----+\n'), ('C\n', '+---+\n| C |\n+---+\n'), ('Dwi Lestari\n', '+-------------+\n| Dwi Lestari |\n+-------------+\n')],
    ('''
    **Theory.** C has no string repeat function, so a loop with `putchar` prints the dashes. The width is the name's length plus the two spaces around it.

    **Practice.** Putting the edge in a function means the top and bottom lines cannot get out of step.
    ''', '''
    **Teori.** C tidak punya fungsi pengulang string, jadi loop dengan `putchar` mencetak tanda strip. Lebarnya adalah panjang nama ditambah dua spasi di sekelilingnya.

    **Praktik.** Menaruh garis tepi di sebuah fungsi membuat garis atas dan bawah tidak mungkin berbeda.
    ''')),
])

exam(L, 'variables', [
  Q(('What is `1 / 3` in C?', 'Berapa `1 / 3` di C?'),
    [('0.333…', '0.333…'), ('0', '0'), ('1', '1')], 1,
    ('Both operands are ints.', 'Kedua operan int.')),
  Q(('Which type should hold 8 billion?', 'Tipe mana yang sebaiknya menampung 8 miliar?'),
    [('`int`', '`int`'), ('`int64_t` or `long long`', '`int64_t` atau `long long`'), ('`char`', '`char`')], 1,
    ('int stops at about 2.1 billion.', 'int berhenti di sekitar 2,1 miliar.')),
  Q(('What does `(int)9.99` give?', 'Apa hasil `(int)9.99`?'),
    [('10', '10'), ('9', '9'), ('A compile error', 'Error kompilasi')], 1,
    ('Casting to int drops the fraction.', 'Cast ke int membuang pecahan.')),
], [
  T(('Shopping total', 'Total belanja'),
    ('''
    The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion.
    ''', '''
    Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah) dan `total <s + t>`. Subtotal bisa melebihi 4 miliar.
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        long long price, qty;
        if (scanf("%lld %lld", &price, &qty) != 2) {
            return 1;
        }
        @TODO@
        printf("%lld %lld\n", price, qty);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        long long price, qty;
        if (scanf("%lld %lld", &price, &qty) != 2) {
            return 1;
        }
        long long subtotal = price * qty;
        long long tax = subtotal * 11 / 100;
        printf("subtotal %lld\n", subtotal);
        printf("tax %lld\n", tax);
        printf("total %lld\n", subtotal + tax);
        return 0;
    }
    '''),
    [('12500\n3\n', 'subtotal 37500\ntax 4125\ntotal 41625\n'), ('999\n1\n', 'subtotal 999\ntax 109\ntotal 1108\n'), ('3000000000\n4\n', 'subtotal 12000000000\ntax 1320000000\ntotal 13320000000\n')],
    ('''
    **Theory.** Here `int` and `long` are 32 bits (at most 2 147 483 647), so 12 billion needs `long long`, read with `%lld`. Integer division truncates, so multiplying by 11 before dividing by 100 rounds the tax down without losing precision.

    **Practice.** `scanf` skips the newline between the two numbers, and checking that it returned 2 guards against bad input.
    ''', '''
    **Teori.** Di sini `int` dan `long` berukuran 32 bit (paling besar 2 147 483 647), jadi 12 miliar butuh `long long`, dibaca dengan `%lld`. Pembagian bilangan bulat memotong, jadi mengalikan dengan 11 sebelum membagi 100 membulatkan pajak ke bawah tanpa kehilangan ketelitian.

    **Praktik.** `scanf` melewati baris baru di antara kedua angka, dan memeriksa bahwa hasilnya 2 menjaga dari input yang salah.
    ''')),
  T(('Swap and describe', 'Tukar dan jelaskan'),
    ('''
    Read two integers `a` and `b` (may be negative). Swap them using a temporary variable and print `a=<a> b=<b>`, then on a second line print `sum=<a+b> average=<avg>` with the average to one decimal place.
    ''', '''
    Baca dua bilangan bulat `a` dan `b` (bisa negatif). Tukar keduanya memakai variabel sementara lalu cetak `a=<a> b=<b>`, kemudian di baris kedua cetak `sum=<a+b> average=<rata-rata>` dengan rata-rata satu angka desimal.
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        int a, b;
        if (scanf("%d %d", &a, &b) != 2) {
            return 1;
        }
        @TODO@
        printf("a=%d b=%d\n", a, b);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        int a, b;
        if (scanf("%d %d", &a, &b) != 2) {
            return 1;
        }
        int tmp = a;
        a = b;
        b = tmp;
        printf("a=%d b=%d\n", a, b);
        printf("sum=%d average=%.1f\n", a + b, (a + b) / 2.0);
        return 0;
    }
    '''),
    [('3\n8\n', 'a=8 b=3\nsum=11 average=5.5\n'), ('-4\n10\n', 'a=10 b=-4\nsum=6 average=3.0\n'), ('7\n-7\n', 'a=-7 b=7\nsum=0 average=0.0\n')],
    ('''
    **Theory.** Assigning `a = b` first would lose the old `a`, so a temporary keeps it. Dividing by `2.0` (a double) makes the whole division a double; `(a + b) / 2` would truncate 5.5 to 5.

    **Practice.** `%.1f` prints exactly one decimal place.
    ''', '''
    **Teori.** Memberikan `a = b` lebih dulu akan menghilangkan nilai `a` yang lama, jadi variabel sementara menyimpannya. Membagi dengan `2.0` (double) membuat seluruh pembagian menjadi double; `(a + b) / 2` akan memotong 5,5 menjadi 5.

    **Praktik.** `%.1f` mencetak tepat satu angka desimal.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `17 % 5`?', 'Berapa `17 % 5`?'),
    [('3', '3'), ('2', '2'), ('3.4', '3.4')], 1,
    ('% gives the remainder.', '% memberi sisa bagi.')),
  Q(('Which expression tests whether bit 2 is set in `flags`?', 'Ekspresi mana yang menguji apakah bit 2 menyala di `flags`?'),
    [('`flags & (1 << 2)`', '`flags & (1 << 2)`'), ('`flags | 2`', '`flags | 2`'), ('`flags == 2`', '`flags == 2`')], 0,
    ('& keeps only the bits set in both.', '& hanya mempertahankan bit yang menyala di keduanya.')),
  Q(('Is signed integer overflow defined in C?', 'Apakah overflow integer bertanda terdefinisi di C?'),
    [('Yes, it wraps', 'Ya, berputar'), ('No, it is undefined behaviour', 'Tidak, itu undefined behaviour'), ('It saturates', 'Ia jenuh di batas')], 1,
    ('Unsigned arithmetic wraps; signed does not.', 'Aritmetika unsigned berputar; yang bertanda tidak.')),
], [
  T(('Time split', 'Pecah waktu'),
    ('''
    Read a number of seconds (0 or more, fits in an int). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.
    ''', '''
    Baca jumlah detik (0 atau lebih, muat di int). Cetak sebagai `H:MM:SS`, jam tanpa nol di depan, sedangkan menit dan detik dua digit.
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        int total;
        if (scanf("%d", &total) != 1) {
            return 1;
        }
        @TODO@
        printf("%d\n", total);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        int total;
        if (scanf("%d", &total) != 1) {
            return 1;
        }
        int h = total / 3600;
        int m = total % 3600 / 60;
        int s = total % 60;
        printf("%d:%02d:%02d\n", h, m, s);
        return 0;
    }
    '''),
    [('3725\n', '1:02:05\n'), ('59\n', '0:00:59\n'), ('90000\n', '25:00:00\n')],
    ('''
    **Theory.** Integer `/` gives the whole quotient and `%` the remainder. `total % 3600 / 60` takes the seconds left after full hours and turns them into minutes; the two operators have the same precedence and run left to right.

    **Practice.** `%02d` pads with zeros to width 2.
    ''', '''
    **Teori.** `/` pada integer memberi hasil bagi bulat dan `%` sisanya. `total % 3600 / 60` mengambil detik yang tersisa setelah jam penuh lalu mengubahnya menjadi menit; kedua operator punya prioritas sama dan dijalankan dari kiri ke kanan.

    **Praktik.** `%02d` mengisi nol sampai lebar 2.
    ''')),
  T(('Safe add', 'Penjumlahan aman'),
    ('''
    Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in an `unsigned char` (0 to 255), otherwise `a+b=overflow`.
    ''', '''
    Setiap baris berisi dua angka `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` ketika jumlahnya muat di `unsigned char` (0 sampai 255), selain itu `a+b=overflow`.
    '''),
    CF(r'''
    #include <stdio.h>

    int main(void) {
        unsigned a, b;
        while (scanf("%u %u", &a, &b) == 2) {
            @TODO@
            printf("%u %u\n", a, b);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <limits.h>
    #include <stdio.h>

    int main(void) {
        unsigned a, b;
        while (scanf("%u %u", &a, &b) == 2) {
            if (a > UCHAR_MAX - b) {
                printf("%u+%u=overflow\n", a, b);
            } else {
                unsigned char sum = (unsigned char)(a + b);
                printf("%u+%u=%u %s\n", a, b, sum, sum % 2 == 0 ? "even" : "odd");
            }
        }
        return 0;
    }
    '''),
    [('1 2\n200 55\n', '1+2=3 odd\n200+55=255 odd\n'), ('250 10\n', '250+10=overflow\n'), ('0 0\n128 128\n100 28\n', '0+0=0 even\n128+128=overflow\n100+28=128 even\n')],
    ('''
    **Theory.** Storing 260 in an `unsigned char` would silently wrap to 4. Checking `a > UCHAR_MAX - b` rearranges `a + b > 255` so the check itself cannot overflow, which matters with larger types. The ternary picks the word.

    **Practice.** `while (scanf(...) == 2)` reads pairs until the input ends.
    ''', '''
    **Teori.** Menyimpan 260 di `unsigned char` akan diam-diam berputar menjadi 4. Memeriksa `a > UCHAR_MAX - b` menyusun ulang `a + b > 255` sehingga pemeriksaannya sendiri tidak bisa overflow, hal yang penting untuk tipe yang lebih besar. Ternary memilih katanya.

    **Praktik.** `while (scanf(...) == 2)` membaca pasangan sampai input habis.
    ''')),
])

exam(L, 'strings', [
  Q(('How many bytes does `char s[] = "abc";` use?', 'Berapa byte yang dipakai `char s[] = "abc";`?'),
    [('3', '3'), ('4', '4'), ('8', '8')], 1,
    ('Three letters plus the terminating zero.', 'Tiga huruf ditambah nol penutup.')),
  Q(('What does `strcmp(a, b)` return when the strings are equal?', 'Apa yang dikembalikan `strcmp(a, b)` ketika string-nya sama?'),
    [('1', '1'), ('0', '0'), ('true', 'true')], 1,
    ('Test with `strcmp(a, b) == 0`.', 'Uji dengan `strcmp(a, b) == 0`.')),
  Q(('Why cast to `unsigned char` before calling `toupper`?', 'Mengapa cast ke `unsigned char` sebelum memanggil `toupper`?'),
    [('Negative char values are undefined behaviour for ctype functions', 'Nilai char negatif adalah undefined behaviour untuk fungsi ctype'), ('To make it uppercase', 'Agar menjadi kapital'), ('No reason', 'Tidak ada alasan')], 0,
    ('Bytes above 127 can be negative chars.', 'Byte di atas 127 bisa menjadi char negatif.')),
], [
  T(('Initials and title case', 'Inisial dan huruf kapital'),
    ('''
    Read a full name (ASCII letters, words separated by one or more spaces, at most 100 characters). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.
    ''', '''
    Baca nama lengkap (huruf ASCII, kata dipisahkan satu spasi atau lebih, paling banyak 100 karakter). Cetak nama dalam title case (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <string.h>

    int main(void) {
        char line[128];
        if (fgets(line, sizeof line, stdin) == NULL) {
            return 1;
        }
        @TODO@
        printf("%s", line);
        return 0;
    }
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <string.h>

    int main(void) {
        char line[128], titled[128] = "", initials[64] = "";
        if (fgets(line, sizeof line, stdin) == NULL) {
            return 1;
        }
        size_t t = 0, k = 0;
        int in_word = 0;
        for (size_t i = 0; line[i] != '\0'; i++) {
            unsigned char c = (unsigned char)line[i];
            if (isspace(c)) {
                in_word = 0;
                continue;
            }
            if (!in_word) {
                if (t > 0) {
                    titled[t++] = ' ';
                }
                titled[t++] = (char)toupper(c);
                initials[k++] = (char)toupper(c);
                initials[k++] = '.';
                in_word = 1;
            } else {
                titled[t++] = (char)tolower(c);
            }
        }
        titled[t] = '\0';
        initials[k] = '\0';
        printf("%s\n%s\n", titled, initials);
        return 0;
    }
    '''),
    [('budi santoso\n', 'Budi Santoso\nB.S.\n'), ('  siti   NURHALIZA  binti  ahmad\n', 'Siti Nurhaliza Binti Ahmad\nS.N.B.A.\n'), ('x\n', 'X\nX.\n')],
    ('''
    **Theory.** A flag `in_word` tracks whether the previous character was part of a word, so the first letter after any run of spaces is detected. Building the result in a separate buffer with an index `t` lets you collapse repeated spaces. `isspace` also treats the newline as a separator.

    **Practice.** Always write the `'\\0'` terminator at the end of a string you build by hand.
    ''', '''
    **Teori.** Flag `in_word` mencatat apakah karakter sebelumnya bagian dari kata, sehingga huruf pertama setelah deretan spasi apa pun terdeteksi. Membangun hasil di buffer terpisah dengan indeks `t` memungkinkan spasi berulang diringkas. `isspace` juga memperlakukan baris baru sebagai pemisah.

    **Praktik.** Selalu tulis penutup `'\\0'` di akhir string yang kamu bangun secara manual.
    ''')),
  T(('Palindrome check', 'Cek palindrom'),
    ('''
    Each line is a phrase (ASCII, at most 200 characters). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.
    ''', '''
    Setiap baris adalah sebuah frasa (ASCII, paling banyak 200 karakter). Abaikan semua kecuali huruf dan angka, dan abaikan besar kecil huruf. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>

    int main(void) {
        char line[256];
        while (fgets(line, sizeof line, stdin) != NULL) {
            @TODO@
            printf("%s", line);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdbool.h>
    #include <stdio.h>

    int main(void) {
        char line[256];
        while (fgets(line, sizeof line, stdin) != NULL) {
            char clean[256];
            size_t n = 0;
            for (size_t i = 0; line[i] != '\0'; i++) {
                unsigned char c = (unsigned char)line[i];
                if (isalnum(c)) {
                    clean[n++] = (char)tolower(c);
                }
            }
            bool same = true;
            for (size_t i = 0; i < n / 2; i++) {
                if (clean[i] != clean[n - 1 - i]) {
                    same = false;
                    break;
                }
            }
            printf("%s\n", same ? "yes" : "no");
        }
        return 0;
    }
    '''),
    [('Kasur ini rusak\nhello\n', 'yes\nno\n'), ('A man, a plan, a canal: Panama!\n', 'yes\n'), ('12321\n123\nNo lemon, no melon\n', 'yes\nno\nyes\n')],
    ('''
    **Theory.** First copy only the letters and digits, lower-cased, into `clean`; then compare from both ends toward the middle, which needs only `n / 2` comparisons and no reversed copy. `isalnum` and `tolower` take the character as `unsigned char`.

    **Practice.** `break` stops at the first mismatch.
    ''', '''
    **Teori.** Pertama salin hanya huruf dan angka, dalam huruf kecil, ke `clean`; lalu bandingkan dari kedua ujung menuju tengah, yang hanya butuh `n / 2` perbandingan tanpa salinan terbalik. `isalnum` dan `tolower` menerima karakter sebagai `unsigned char`.

    **Praktik.** `break` berhenti pada ketidakcocokan pertama.
    ''')),
])
