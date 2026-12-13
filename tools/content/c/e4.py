import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'c'

exam(L, 'errors', [
  Q(('What does `malloc` return when it fails?', 'Apa yang dikembalikan `malloc` ketika gagal?'),
    [('`NULL`', '`NULL`'), ('-1', '-1'), ('It throws', 'Melempar exception')], 0,
    ('Always check before using the pointer.', 'Selalu periksa sebelum memakai pointer-nya.')),
  Q(('What does `free(NULL)` do?', 'Apa yang dilakukan `free(NULL)`?'),
    [('Crashes', 'Crash'), ('Nothing, it is allowed', 'Tidak ada, itu diizinkan'), ('Frees everything', 'Membebaskan semuanya')], 1,
    ('That keeps cleanup code simple.', 'Itu menjaga kode pembersihan tetap sederhana.')),
  Q(('Why return an error code and pass the result through a pointer?', 'Mengapa mengembalikan kode error dan mengirim hasil lewat pointer?'),
    [('Every possible result value stays usable, and the error is separate', 'Semua kemungkinan nilai hasil tetap bisa dipakai, dan error-nya terpisah'), ('It is faster', 'Lebih cepat'), ('C requires it', 'C mewajibkannya')], 0,
    ('A sentinel like -1 might be a valid result.', 'Penanda seperti -1 bisa jadi hasil yang sah.')),
], [
  T(('Config validator', 'Validator konfigurasi'),
    ('''
    Each line is `key=value`. Write `int parse_line(const char *line, char *key, size_t key_size, long *value)` returning `0` on success or an error code: `1` missing `=`, `2` empty key, `3` bad number (the value must be a whole number from 0 to 65535). An `error_text` function turns codes into `missing '='`, `empty key` and `bad number`. Print `<key> = <value>` or `line <n>: <error>`, numbering lines from 1. Keys are at most 31 characters; trim spaces around key and value.
    ''', '''
    Setiap baris berisi `kunci=nilai`. Tulis `int parse_line(const char *line, char *key, size_t key_size, long *value)` yang mengembalikan `0` jika berhasil atau kode error: `1` tidak ada `=`, `2` kunci kosong, `3` angka salah (nilainya harus bilangan bulat dari 0 sampai 65535). Fungsi `error_text` mengubah kode menjadi `missing '='`, `empty key`, dan `bad number`. Cetak `<kunci> = <nilai>` atau `line <n>: <error>`, dengan nomor baris mulai dari 1. Kunci paling banyak 31 karakter; buang spasi di sekitar kunci dan nilai.
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    int parse_line(const char *line, char *key, size_t key_size, long *value) {
        @TODO@
        return 1;
    }

    int main(void) {
        char line[256], key[32];
        long value;
        int n = 0;
        while (fgets(line, sizeof line, stdin) != NULL) {
            line[strcspn(line, "\n")] = '\0';
            n++;
            printf("line %d: code %d\n", n, parse_line(line, key, sizeof key, &value));
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    const char *error_text(int code) {
        switch (code) {
            case 1: return "missing '='";
            case 2: return "empty key";
            case 3: return "bad number";
        }
        return "unknown error";
    }

    int parse_line(const char *line, char *key, size_t key_size, long *value) {
        const char *eq = strchr(line, '=');
        if (eq == NULL) {
            return 1;
        }
        const char *start = line, *stop = eq;
        while (start < stop && isspace((unsigned char)*start)) {
            start++;
        }
        while (stop > start && isspace((unsigned char)stop[-1])) {
            stop--;
        }
        if (start == stop) {
            return 2;
        }
        snprintf(key, key_size, "%.*s", (int)(stop - start), start);

        const char *text = eq + 1;
        char *end;
        long n = strtol(text, &end, 10);
        while (isspace((unsigned char)*end)) {
            end++;
        }
        if (end == text || *end != '\0' || n < 0 || n > 65535) {
            return 3;
        }
        *value = n;
        return 0;
    }

    int main(void) {
        char line[256], key[32];
        long value;
        int n = 0;
        while (fgets(line, sizeof line, stdin) != NULL) {
            line[strcspn(line, "\n")] = '\0';
            n++;
            int code = parse_line(line, key, sizeof key, &value);
            if (code == 0) {
                printf("%s = %ld\n", key, value);
            } else {
                printf("line %d: %s\n", n, error_text(code));
            }
        }
        return 0;
    }
    '''),
    [('port=8080\nretries = 3\n', 'port = 8080\nretries = 3\n'), ('timeout\n=5\nport=70000\n', "line 1: missing '='\nline 2: empty key\nline 3: bad number\n"), ('a=1\nb=x\nc=-1\n', "a = 1\nline 2: bad number\nline 3: bad number\n")],
    ('''
    **Theory.** C has no exceptions, so `parse_line` returns a code (0 for success) and sends the real results out through `key` and `value`. A separate function maps codes to messages, keeping wording out of the parser. `strtol` skips leading spaces; trailing spaces are skipped by hand before checking that nothing else follows.

    **Practice.** `%.*s` copies exactly the trimmed part of the key without changing the input line.
    ''', '''
    **Teori.** C tidak punya exception, jadi `parse_line` mengembalikan kode (0 untuk berhasil) dan mengirim hasil sebenarnya keluar lewat `key` dan `value`. Fungsi terpisah memetakan kode ke pesan, menjauhkan kata-kata dari parser. `strtol` melewati spasi di awal; spasi di belakang dilewati secara manual sebelum memeriksa bahwa tidak ada hal lain yang menyusul.

    **Praktik.** `%.*s` menyalin tepat bagian kunci yang sudah dipangkas tanpa mengubah baris inputnya.
    ''')),
  T(('Safe division chain', 'Rantai pembagian aman'),
    ('''
    Each line is a start number followed by divisors (integers, at most 20 per line). Divide the start by each divisor in turn with integer division. Write `int chain(const long *nums, size_t n, long *out)` returning 0 on success or -1 if any divisor is zero. Print the result, `undefined` for a zero divisor, or `invalid` when a word on the line is not a number.
    ''', '''
    Setiap baris berisi angka awal diikuti pembagi (bilangan bulat, paling banyak 20 per baris). Bagi angka awal dengan setiap pembagi secara bergiliran memakai pembagian bilangan bulat. Tulis `int chain(const long *nums, size_t n, long *out)` yang mengembalikan 0 jika berhasil atau -1 jika ada pembagi nol. Cetak hasilnya, `undefined` untuk pembagi nol, atau `invalid` ketika ada kata di baris itu yang bukan angka.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    int chain(const long *nums, size_t n, long *out) {
        @TODO@
        return -1;
    }

    int main(void) {
        char line[512];
        while (fgets(line, sizeof line, stdin) != NULL) {
            printf("%s", line);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    int chain(const long *nums, size_t n, long *out) {
        if (n == 0) {
            return -1;
        }
        long acc = nums[0];
        for (size_t i = 1; i < n; i++) {
            if (nums[i] == 0) {
                return -1;
            }
            acc /= nums[i];
        }
        *out = acc;
        return 0;
    }

    int main(void) {
        char line[512];
        while (fgets(line, sizeof line, stdin) != NULL) {
            long nums[20];
            size_t n = 0;
            int valid = 1;
            for (char *word = strtok(line, " \t\n"); word && n < 20; word = strtok(NULL, " \t\n")) {
                char *end;
                nums[n] = strtol(word, &end, 10);
                if (*end != '\0') {
                    valid = 0;
                    break;
                }
                n++;
            }
            long result;
            if (!valid) {
                printf("invalid\n");
            } else if (chain(nums, n, &result) == 0) {
                printf("%ld\n", result);
            } else {
                printf("undefined\n");
            }
        }
        return 0;
    }
    '''),
    [('100 2 5\n', '10\n'), ('7 0 3\n-9 2\n', 'undefined\n-4\n'), ('8 two\n42\n', 'invalid\n42\n')],
    ('''
    **Theory.** Dividing by zero in C is undefined behaviour (it can crash or silently stop the program), so the function checks every divisor **before** dividing and reports the problem through its return value. Integer division truncates toward zero, so -9 / 2 is -4.

    **Practice.** `strtok` splits the line into words; `*end != '\\0'` after `strtol` catches words like `two`.
    ''', '''
    **Teori.** Membagi dengan nol di C adalah undefined behaviour (bisa crash atau menghentikan program diam-diam), jadi fungsinya memeriksa setiap pembagi **sebelum** membagi dan melaporkan masalahnya lewat nilai kembalian. Pembagian bilangan bulat memotong ke arah nol, jadi -9 / 2 adalah -4.

    **Praktik.** `strtok` memecah baris menjadi kata; `*end != '\\0'` setelah `strtol` menangkap kata seperti `two`.
    ''')),
])

exam(L, 'modules', [
  Q(('What does a `static` function at file level mean?', 'Apa arti fungsi `static` di tingkat file?'),
    [('Visible only inside its .c file', 'Hanya terlihat di dalam file .c-nya'), ('Runs once', 'Berjalan sekali'), ('Has no parameters', 'Tidak punya parameter')], 0,
    ('C\'s way of making something private.', 'Cara C membuat sesuatu menjadi privat.')),
  Q(('Which file normally contains `#ifndef MONEY_H`?', 'File mana yang biasanya berisi `#ifndef MONEY_H`?'),
    [('money.h', 'money.h'), ('money.c', 'money.c'), ('main.c', 'main.c')], 0,
    ('It is the include guard.', 'Itu include guard-nya.')),
  Q(('Why wrap macro parameters in parentheses?', 'Mengapa parameter macro dibungkus kurung?'),
    [('Macros paste text, so operators could bind wrongly', 'Macro menempelkan teks, jadi operator bisa terikat dengan salah'), ('Style', 'Gaya'), ('Required by the compiler', 'Diwajibkan compiler')], 0,
    ('SQUARE(2 + 3) shows why.', 'SQUARE(2 + 3) menunjukkan alasannya.')),
], [
  T(('Temperature module', 'Modul suhu'),
    ('''
    Write a "module" with public functions `temp_c_to_f`, `temp_f_to_c` and `temp_c_to_k` (all `double -> double`) and a `static` helper `round1` used by all three to round to one decimal. Each input line is a number and a conversion written as `20 C>F`, `68 F>C` or `0 C>K`; print the converted value with one decimal, or `unsupported`.
    ''', '''
    Tulis sebuah "modul" dengan fungsi publik `temp_c_to_f`, `temp_f_to_c`, dan `temp_c_to_k` (semuanya `double -> double`) serta fungsi bantu `static` `round1` yang dipakai ketiganya untuk membulatkan ke satu desimal. Setiap baris masukan berisi angka dan konversi yang ditulis seperti `20 C>F`, `68 F>C`, atau `0 C>K`; cetak nilai hasil konversi dengan satu desimal, atau `unsupported`.
    '''),
    CF(r'''
    #include <math.h>
    #include <stdio.h>
    #include <string.h>

    /* ---- temp module ---- */
    @TODO@

    /* ---- main ---- */
    int main(void) {
        double value;
        char conv[8];
        while (scanf("%lf %7s", &value, conv) == 2) {
            printf("%.1f %s\n", value, conv);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <math.h>
    #include <stdio.h>
    #include <string.h>

    /* ---- temp module ---- */
    static double round1(double x) {
        return round(x * 10.0) / 10.0;
    }

    double temp_c_to_f(double c) {
        return round1(c * 9.0 / 5.0 + 32.0);
    }

    double temp_f_to_c(double f) {
        return round1((f - 32.0) * 5.0 / 9.0);
    }

    double temp_c_to_k(double c) {
        return round1(c + 273.15);
    }

    /* ---- main ---- */
    int main(void) {
        double value;
        char conv[8];
        while (scanf("%lf %7s", &value, conv) == 2) {
            if (strcmp(conv, "C>F") == 0) {
                printf("%.1f\n", temp_c_to_f(value));
            } else if (strcmp(conv, "F>C") == 0) {
                printf("%.1f\n", temp_f_to_c(value));
            } else if (strcmp(conv, "C>K") == 0) {
                printf("%.1f\n", temp_c_to_k(value));
            } else {
                printf("unsupported\n");
            }
        }
        return 0;
    }
    '''),
    [('20 C>F\n68 F>C\n', '68.0\n20.0\n'), ('0 C>K\n-40 C>F\n', '273.2\n-40.0\n'), ('100 K>C\n98.6 F>C\n', 'unsupported\n37.0\n')],
    ('''
    **Theory.** In a real project the three public functions would be declared in `temp.h` and defined in `temp.c`, while `round1` stays `static` inside `temp.c`: other files cannot call it or clash with another `round1`. The `temp_` prefix keeps public names from colliding, since C has no namespaces.

    **Practice.** `round` comes from `<math.h>`; multiplying by 10 before rounding keeps one decimal.
    ''', '''
    **Teori.** Di proyek sungguhan, tiga fungsi publik itu akan dideklarasikan di `temp.h` dan didefinisikan di `temp.c`, sementara `round1` tetap `static` di dalam `temp.c`: file lain tidak bisa memanggilnya atau bentrok dengan `round1` lain. Awalan `temp_` mencegah nama publik saling bertabrakan, karena C tidak punya namespace.

    **Praktik.** `round` berasal dari `<math.h>`; mengalikan dengan 10 sebelum membulatkan mempertahankan satu desimal.
    ''')),
  T(('Safe macros', 'Macro yang aman'),
    ('''
    Define macros `SQUARE(x)`, `MAX(a, b)` and `CLAMP(x, lo, hi)` that work correctly with expressions as arguments, plus `ARRAY_LEN(a)` for the element count of an array. Each input line has three integers `a b c`. Print `SQUARE(a+b)=<v> MAX(a,b)*2=<v> CLAMP(c,a,b)=<v>` (assume a ≤ b). Finally print `lines <n>` where `n` is the number of lines, collected into an array of up to 10 lines whose length comes from `ARRAY_LEN`.
    ''', '''
    Definisikan macro `SQUARE(x)`, `MAX(a, b)`, dan `CLAMP(x, lo, hi)` yang bekerja dengan benar ketika argumennya berupa ekspresi, ditambah `ARRAY_LEN(a)` untuk jumlah elemen array. Setiap baris masukan berisi tiga bilangan bulat `a b c`. Cetak `SQUARE(a+b)=<v> MAX(a,b)*2=<v> CLAMP(c,a,b)=<v>` (anggap a ≤ b). Terakhir cetak `lines <n>` dengan `n` jumlah baris, yang dikumpulkan ke array berisi paling banyak 10 baris dengan panjang dari `ARRAY_LEN`.
    '''),
    CF(r'''
    #include <stdio.h>

    @TODO@

    int main(void) {
        int a, b, c;
        while (scanf("%d %d %d", &a, &b, &c) == 3) {
            printf("%d %d %d\n", a, b, c);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    #define SQUARE(x) ((x) * (x))
    #define MAX(a, b) ((a) > (b) ? (a) : (b))
    #define CLAMP(x, lo, hi) ((x) < (lo) ? (lo) : (x) > (hi) ? (hi) : (x))
    #define ARRAY_LEN(a) (sizeof(a) / sizeof((a)[0]))

    int main(void) {
        int rows[10][3];
        size_t n = 0;
        int a, b, c;
        while (n < ARRAY_LEN(rows) && scanf("%d %d %d", &a, &b, &c) == 3) {
            rows[n][0] = a;
            rows[n][1] = b;
            rows[n][2] = c;
            n++;
            printf("SQUARE(a+b)=%d MAX(a,b)*2=%d CLAMP(c,a,b)=%d\n", SQUARE(a + b), MAX(a, b) * 2, CLAMP(c, a, b));
        }
        printf("lines %zu\n", n);
        return 0;
    }
    '''),
    [('2 3 10\n', 'SQUARE(a+b)=25 MAX(a,b)*2=6 CLAMP(c,a,b)=3\nlines 1\n'), ('1 5 3\n0 0 -1\n', 'SQUARE(a+b)=36 MAX(a,b)*2=10 CLAMP(c,a,b)=3\nSQUARE(a+b)=0 MAX(a,b)*2=0 CLAMP(c,a,b)=0\nlines 2\n'), ('-4 4 -9\n', 'SQUARE(a+b)=0 MAX(a,b)*2=8 CLAMP(c,a,b)=-4\nlines 1\n')],
    ('''
    **Theory.** A macro pastes text, so without parentheses `SQUARE(a + b)` becomes `a + b * a + b` and `MAX(a, b) * 2` multiplies only the last branch of the ternary. Wrapping every parameter and the whole body in parentheses fixes both. `ARRAY_LEN` works only on a real array in scope, not on a pointer.

    **Practice.** Macros evaluate arguments more than once, so never pass something like `i++` to them; a `static inline` function avoids that.
    ''', '''
    **Teori.** Macro menempelkan teks, jadi tanpa kurung `SQUARE(a + b)` menjadi `a + b * a + b` dan `MAX(a, b) * 2` hanya mengalikan cabang terakhir dari ternary. Membungkus setiap parameter dan seluruh badan dengan kurung memperbaiki keduanya. `ARRAY_LEN` hanya bekerja pada array sungguhan dalam cakupan, bukan pada pointer.

    **Praktik.** Macro mengevaluasi argumennya lebih dari sekali, jadi jangan pernah mengirim sesuatu seperti `i++` kepadanya; fungsi `static inline` menghindari hal itu.
    ''')),
])

exam(L, 'files', [
  Q(('Which mode adds to the end of a file without erasing it?', 'Mode mana yang menambahkan ke akhir file tanpa menghapusnya?'),
    [('`"w"`', '`"w"`'), ('`"a"`', '`"a"`'), ('`"r"`', '`"r"`')], 1,
    ('"w" empties the file first.', '"w" mengosongkan file lebih dulu.')),
  Q(('Why call `fclose`?', 'Mengapa memanggil `fclose`?'),
    [('It flushes buffered data and releases the file', 'Ia mengirim data yang tertahan di buffer dan melepas file'), ('To delete the file', 'Untuk menghapus file'), ('It is optional', 'Itu opsional')], 0,
    ('Unflushed writes can be lost.', 'Tulisan yang belum terkirim bisa hilang.')),
  Q(('What do `fseek(f, 0, SEEK_END)` and `ftell(f)` give together?', 'Apa yang diberikan `fseek(f, 0, SEEK_END)` dan `ftell(f)` bersama-sama?'),
    [('The file size in bytes', 'Ukuran file dalam byte'), ('The number of lines', 'Jumlah baris'), ('The file name', 'Nama file')], 0,
    ('ftell reports the current position.', 'ftell melaporkan posisi saat ini.')),
], [
  T(('Save and reload notes', 'Simpan dan muat ulang catatan'),
    ('''
    Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` as `<n>. <text>`, one per line. Then open the file again in append mode and add `(<count> notes)`. Finally read the file back and print it exactly. Lines are at most 200 characters.
    ''', '''
    Tulis setiap baris masukan yang tidak kosong (setelah membuang spasi di kedua ujung) ke `notes.txt` sebagai `<n>. <teks>`, satu per baris. Lalu buka file itu lagi dalam mode append dan tambahkan `(<jumlah> notes)`. Terakhir baca file itu kembali lalu cetak apa adanya. Panjang baris paling banyak 200 karakter.
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <string.h>

    int main(void) {
        FILE *f = fopen("notes.txt", "w");
        if (f == NULL) {
            return 1;
        }
        @TODO@
        fclose(f);
        return 0;
    }
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <string.h>

    char *trim(char *s) {
        while (isspace((unsigned char)*s)) {
            s++;
        }
        size_t n = strlen(s);
        while (n > 0 && isspace((unsigned char)s[n - 1])) {
            s[--n] = '\0';
        }
        return s;
    }

    int main(void) {
        FILE *f = fopen("notes.txt", "w");
        if (f == NULL) {
            return 1;
        }
        char line[256];
        int count = 0;
        while (fgets(line, sizeof line, stdin) != NULL) {
            char *text = trim(line);
            if (*text != '\0') {
                fprintf(f, "%d. %s\n", ++count, text);
            }
        }
        fclose(f);

        f = fopen("notes.txt", "a");
        fprintf(f, "(%d notes)\n", count);
        fclose(f);

        f = fopen("notes.txt", "r");
        while (fgets(line, sizeof line, f) != NULL) {
            fputs(line, stdout);
        }
        fclose(f);
        return 0;
    }
    '''),
    [('buy rice\n\n  call Budi  \n', '1. buy rice\n2. call Budi\n(2 notes)\n'), ('one\n', '1. one\n(1 notes)\n'), ('\n\nx\ny\nz\n', '1. x\n2. y\n3. z\n(3 notes)\n')],
    ('''
    **Theory.** Mode `"w"` creates or empties the file, so running the program twice gives the same result; `"a"` opens it for adding at the end. `fclose` flushes the buffer, which is why the file is closed before it is reopened for reading. `fputs` copies each line, newline included, to standard output.

    **Practice.** `trim` returns a pointer into the same buffer: it moves the start forward and writes `'\\0'` over trailing spaces.
    ''', '''
    **Teori.** Mode `"w"` membuat atau mengosongkan file, jadi menjalankan program dua kali memberi hasil yang sama; `"a"` membukanya untuk menambahkan di akhir. `fclose` mengirim isi buffer, itulah sebabnya file ditutup sebelum dibuka lagi untuk dibaca. `fputs` menyalin setiap baris, beserta baris barunya, ke standard output.

    **Praktik.** `trim` mengembalikan pointer ke dalam buffer yang sama: memajukan awalnya dan menulis `'\\0'` di atas spasi di belakang.
    ''')),
  T(('CSV summary', 'Ringkasan CSV'),
    ('''
    The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back with `fgets`, skipping the header. Lines that do not parse as `city,number` (city up to 31 characters, no extra fields) count as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`. There are at most 50 cities.
    ''', '''
    Masukannya adalah teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali dengan `fgets`, lewati header-nya. Baris yang tidak bisa di-parse sebagai `kota,angka` (kota paling banyak 31 karakter, tanpa field tambahan) dihitung sebagai buruk. Cetak `<kota> avg <a>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`. Paling banyak ada 50 kota.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    int main(void) {
        FILE *out = fopen("temps.csv", "w");
        char line[256];
        while (fgets(line, sizeof line, stdin) != NULL) {
            fputs(line, out);
        }
        fclose(out);
        @TODO@
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        char city[32];
        double sum;
        int count;
    } CityTemp;

    int by_city(const void *a, const void *b) {
        return strcmp(((const CityTemp *)a)->city, ((const CityTemp *)b)->city);
    }

    int main(void) {
        FILE *out = fopen("temps.csv", "w");
        char line[256];
        while (fgets(line, sizeof line, stdin) != NULL) {
            fputs(line, out);
        }
        fclose(out);

        CityTemp cities[50];
        size_t n = 0;
        int bad = 0, first = 1;
        FILE *in = fopen("temps.csv", "r");
        while (fgets(line, sizeof line, in) != NULL) {
            if (first) {
                first = 0;
                continue;
            }
            char city[32], rest[8];
            double t;
            if (sscanf(line, "%31[^,],%lf %7s", city, &t, rest) != 2) {
                bad++;
                continue;
            }
            size_t i = 0;
            while (i < n && strcmp(cities[i].city, city) != 0) {
                i++;
            }
            if (i == n) {
                snprintf(cities[n].city, sizeof cities[n].city, "%s", city);
                cities[n].sum = 0;
                cities[n].count = 0;
                n++;
            }
            cities[i].sum += t;
            cities[i].count++;
        }
        fclose(in);
        qsort(cities, n, sizeof cities[0], by_city);
        for (size_t i = 0; i < n; i++) {
            printf("%s avg %.1f\n", cities[i].city, cities[i].sum / cities[i].count);
        }
        printf("bad lines: %d\n", bad);
        return 0;
    }
    '''),
    [('city,temp\nJakarta,31\nBandung,24\nJakarta,33.6\n', 'Bandung avg 24.0\nJakarta avg 32.3\nbad lines: 0\n'), ('city,temp\nMedan,x\nSurabaya,32,1\nMedan,30\n', 'Medan avg 30.0\nbad lines: 2\n'), ('city,temp\n', 'bad lines: 0\n')],
    ('''
    **Theory.** `%31[^,]` reads the city up to the comma, `%lf` the temperature, and a third `%7s` that must **fail** catches extra fields: `sscanf` returns 2 only for a clean line (the trailing newline is whitespace and does not count). A small array of (sum, count) records gives the averages, and `qsort` with `strcmp` sorts the cities.

    **Practice.** Skipping the header with a `first` flag keeps the loop simple.
    ''', '''
    **Teori.** `%31[^,]` membaca kota sampai koma, `%lf` suhunya, dan `%7s` ketiga yang harus **gagal** menangkap field tambahan: `sscanf` mengembalikan 2 hanya untuk baris yang bersih (baris baru di akhir adalah whitespace dan tidak dihitung). Array kecil berisi catatan (jumlah, banyaknya) memberi rata-rata, dan `qsort` dengan `strcmp` mengurutkan kota.

    **Praktik.** Melewati header dengan flag `first` menjaga loop tetap sederhana.
    ''')),
])

exam(L, 'functional', [
  Q(('What does `filter(in, out, n, is_even)` need `is_even` to be?', 'Harus berupa apa `is_even` untuk `filter(in, out, n, is_even)`?'),
    [('A function pointer to a predicate', 'Pointer fungsi ke sebuah predikat'), ('A macro', 'Macro'), ('A bool', 'Sebuah bool')], 0,
    ('A function name decays to its address.', 'Nama fungsi berubah menjadi alamatnya.')),
  Q(('How does a C callback get extra data like a threshold?', 'Bagaimana callback C mendapat data tambahan seperti ambang?'),
    [('Through a `void *` context argument', 'Lewat argumen konteks `void *`'), ('From a closure', 'Dari closure'), ('It cannot', 'Tidak bisa')], 0,
    ('C has no closures.', 'C tidak punya closure.')),
  Q(('What is `reduce` with `sum` and start 0 over {1, 2, 3}?', 'Berapa `reduce` dengan `sum` dan awal 0 atas {1, 2, 3}?'),
    [('3', '3'), ('6', '6'), ('0', '0')], 1,
    ('0 + 1 + 2 + 3.', '0 + 1 + 2 + 3.')),
], [
  T(('Order pipeline', 'Pipeline pesanan'),
    ('''
    Each line is `customer amount status` (customer up to 15 letters, at most 100 orders). Write `size_t filter_orders(const Order *in, size_t n, Order *out, int (*keep)(const Order *, const void *), const void *ctx)` and use it with one predicate `has_status` and a context string to select `paid` and `cancelled` orders. Print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (first on ties) or `largest none`, and `customers <names>` with the paid customers, unique, sorted, comma-separated, or `none`.
    ''', '''
    Setiap baris berisi `pelanggan jumlah status` (pelanggan paling banyak 15 huruf, paling banyak 100 pesanan). Tulis `size_t filter_orders(const Order *in, size_t n, Order *out, int (*keep)(const Order *, const void *), const void *ctx)` dan pakai dengan satu predikat `has_status` serta string konteks untuk memilih pesanan `paid` dan `cancelled`. Cetak `paid total <jumlah>`, `cancelled <banyaknya>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama bila seri) atau `largest none`, dan `customers <nama>` dengan pelanggan yang lunas, unik, terurut, dipisah koma, atau `none`.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        char customer[16];
        long amount;
        char status[16];
    } Order;

    @TODO@

    int main(void) {
        static Order orders[100];
        size_t n = 0;
        while (n < 100 && scanf("%15s %ld %15s", orders[n].customer, &orders[n].amount, orders[n].status) == 3) {
            n++;
        }
        printf("%zu\n", n);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        char customer[16];
        long amount;
        char status[16];
    } Order;

    size_t filter_orders(const Order *in, size_t n, Order *out, int (*keep)(const Order *, const void *), const void *ctx) {
        size_t k = 0;
        for (size_t i = 0; i < n; i++) {
            if (keep(&in[i], ctx)) {
                out[k++] = in[i];
            }
        }
        return k;
    }

    int has_status(const Order *o, const void *ctx) {
        return strcmp(o->status, ctx) == 0;
    }

    int cmp_name(const void *a, const void *b) {
        return strcmp(*(const char *const *)a, *(const char *const *)b);
    }

    int main(void) {
        static Order orders[100], paid[100], cancelled[100];
        size_t n = 0;
        while (n < 100 && scanf("%15s %ld %15s", orders[n].customer, &orders[n].amount, orders[n].status) == 3) {
            n++;
        }
        size_t np = filter_orders(orders, n, paid, has_status, "paid");
        size_t nc = filter_orders(orders, n, cancelled, has_status, "cancelled");

        long total = 0;
        const Order *best = NULL;
        for (size_t i = 0; i < np; i++) {
            total += paid[i].amount;
            if (best == NULL || paid[i].amount > best->amount) {
                best = &paid[i];
            }
        }
        printf("paid total %ld\n", total);
        printf("cancelled %zu\n", nc);
        if (best) {
            printf("largest %s %ld\n", best->customer, best->amount);
        } else {
            printf("largest none\n");
        }

        const char *names[100];
        for (size_t i = 0; i < np; i++) {
            names[i] = paid[i].customer;
        }
        qsort(names, np, sizeof names[0], cmp_name);
        printf("customers ");
        if (np == 0) {
            printf("none");
        }
        for (size_t i = 0; i < np; i++) {
            if (i == 0 || strcmp(names[i], names[i - 1]) != 0) {
                printf("%s%s", i ? "," : "", names[i]);
            }
        }
        printf("\n");
        return 0;
    }
    '''),
    [('ana 50000 paid\nbudi 20000 cancelled\nana 75000 paid\ncici 75000 paid\n', 'paid total 200000\ncancelled 1\nlargest ana 75000\ncustomers ana,cici\n'),
     ('dedi 10 pending\n', 'paid total 0\ncancelled 0\nlargest none\ncustomers none\n'),
     ('zed 5 paid\namy 9 paid\namy 1 cancelled\n', 'paid total 14\ncancelled 1\nlargest amy 9\ncustomers amy,zed\n')],
    ('''
    **Theory.** One generic `filter_orders` plus one predicate covers both selections: the status to match travels in the `const void *ctx`, the C replacement for a closure that captures a variable. Each later answer is a small reduction over the filtered array. Sorting the names and skipping repeats of the previous name gives a unique, sorted list.

    **Practice.** Using `>` when tracking the largest order keeps the first one on ties.
    ''', '''
    **Teori.** Satu `filter_orders` yang generik ditambah satu predikat mencakup kedua pemilihan: status yang dicocokkan dibawa dalam `const void *ctx`, pengganti closure yang menangkap variabel di C. Setiap jawaban berikutnya adalah reduksi kecil atas array yang sudah disaring. Mengurutkan nama lalu melewati nama yang sama dengan sebelumnya memberi list yang unik dan terurut.

    **Praktik.** Memakai `>` saat melacak pesanan terbesar mempertahankan yang pertama bila seri.
    ''')),
  T(('Function composer', 'Penyusun fungsi'),
    ('''
    The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Store the valid steps as an array of `struct { const char *text; long (*fn)(long, long); long arg; }` (at most 20), then apply them in order to `x`, printing `<step> -> <value>` after each, and finally `result <value>`. Unknown or malformed steps print `skip <step>` and are left out.
    ''', '''
    Baris pertama berisi angka `x`; baris kedua mendaftar langkah yang dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Simpan langkah-langkah yang sah sebagai array `struct { const char *text; long (*fn)(long, long); long arg; }` (paling banyak 20), lalu terapkan berurutan pada `x`, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`. Langkah yang tidak dikenal atau rusak mencetak `skip <langkah>` dan tidak disertakan.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        const char *text;
        long (*fn)(long, long);
        long arg;
    } Step;

    @TODO@

    int main(void) {
        long x;
        char line[512] = "";
        if (scanf("%ld ", &x) != 1) {
            return 1;
        }
        fgets(line, sizeof line, stdin);
        printf("result %ld\n", x);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        const char *text;
        long (*fn)(long, long);
        long arg;
    } Step;

    long op_add(long v, long n) {
        return v + n;
    }
    long op_mul(long v, long n) {
        return v * n;
    }
    long op_neg(long v, long n) {
        (void)n;
        return -v;
    }
    long op_sq(long v, long n) {
        (void)n;
        return v * v;
    }

    int make_step(const char *word, Step *s) {
        s->text = word;
        s->arg = 0;
        if (strcmp(word, "neg") == 0) {
            s->fn = op_neg;
            return 1;
        }
        if (strcmp(word, "sq") == 0) {
            s->fn = op_sq;
            return 1;
        }
        const char *colon = strchr(word, ':');
        if (colon == NULL || colon[1] == '\0') {
            return 0;
        }
        char *end;
        s->arg = strtol(colon + 1, &end, 10);
        if (*end != '\0') {
            return 0;
        }
        size_t len = (size_t)(colon - word);
        if (len == 3 && strncmp(word, "add", 3) == 0) {
            s->fn = op_add;
        } else if (len == 3 && strncmp(word, "mul", 3) == 0) {
            s->fn = op_mul;
        } else {
            return 0;
        }
        return 1;
    }

    int main(void) {
        long x;
        char line[512] = "";
        if (scanf("%ld ", &x) != 1) {
            return 1;
        }
        if (fgets(line, sizeof line, stdin) == NULL) {
            line[0] = '\0';
        }
        Step steps[20];
        size_t n = 0;
        for (char *w = strtok(line, " \n"); w && n < 20; w = strtok(NULL, " \n")) {
            if (make_step(w, &steps[n])) {
                n++;
            } else {
                printf("skip %s\n", w);
            }
        }
        for (size_t i = 0; i < n; i++) {
            x = steps[i].fn(x, steps[i].arg);
            printf("%s -> %ld\n", steps[i].text, x);
        }
        printf("result %ld\n", x);
        return 0;
    }
    '''),
    [('3\nadd:2 mul:4 neg\n', 'add:2 -> 5\nmul:4 -> 20\nneg -> -20\nresult -20\n'), ('5\nsq pow:2 add:x add:-1\n', 'skip pow:2\nskip add:x\nsq -> 25\nadd:-1 -> 24\nresult 24\n'), ('7\n', 'result 7\n')],
    ('''
    **Theory.** Every step is data: a function pointer plus the argument it needs. Giving all operations the same signature `long (*)(long, long)` lets one loop run any of them; operations that ignore the argument cast it to `(void)` to silence the warning. Building the list first and running it afterwards is a simple pipeline.

    **Practice.** `strtok` modifies `line`, and each `text` points into it, so `line` must stay alive while the steps are printed.
    ''', '''
    **Teori.** Setiap langkah adalah data: pointer fungsi ditambah argumen yang dibutuhkannya. Memberi semua operasi signature yang sama `long (*)(long, long)` membuat satu loop bisa menjalankan yang mana pun; operasi yang mengabaikan argumennya meng-cast-nya ke `(void)` untuk membungkam warning. Membangun daftarnya lebih dulu lalu menjalankannya sesudahnya adalah pipeline yang sederhana.

    **Praktik.** `strtok` mengubah `line`, dan setiap `text` menunjuk ke dalamnya, jadi `line` harus tetap hidup selama langkah-langkahnya dicetak.
    ''')),
])
