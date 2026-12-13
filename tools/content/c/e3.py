import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'c'

exam(L, 'collections', [
  Q(('What does a function receive when you pass it an `int` array?', 'Apa yang diterima fungsi ketika kamu mengirim array `int` kepadanya?'),
    [('A copy of the array', 'Salinan array'), ('A pointer to the first element', 'Pointer ke elemen pertama'), ('The length', 'Panjangnya')], 1,
    ('Pass the length separately.', 'Kirim panjangnya secara terpisah.')),
  Q(('What arguments does `qsort` need?', 'Argumen apa yang dibutuhkan `qsort`?'),
    [('Array, count, element size, comparison function', 'Array, jumlah, ukuran elemen, fungsi pembanding'), ('Only the array', 'Hanya array'), ('Array and count', 'Array dan jumlah')], 0,
    ('It works on any element type.', 'Ia bekerja untuk tipe elemen apa pun.')),
  Q(('What does `realloc` return when it fails?', 'Apa yang dikembalikan `realloc` ketika gagal?'),
    [('The old pointer', 'Pointer lama'), ('`NULL`, leaving the old block untouched', '`NULL`, dengan blok lama tidak tersentuh'), ('It exits', 'Program keluar')], 1,
    ('Keep the old pointer until it succeeds.', 'Simpan pointer lama sampai berhasil.')),
], [
  T(('Leaderboard', 'Papan peringkat'),
    ('''
    Each line is `name score` (name up to 15 letters, at most 100 players). Print the players sorted by score from high to low; equal scores in alphabetical order (`strcmp`). Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4). Use `qsort`.
    ''', '''
    Setiap baris berisi `nama skor` (nama paling banyak 15 huruf, paling banyak 100 pemain). Cetak pemain terurut berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad (`strcmp`). Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat (1, 2, 2, 4). Pakai `qsort`.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        char name[16];
        int score;
    } Player;

    int main(void) {
        Player players[100];
        size_t n = 0;
        while (n < 100 && scanf("%15s %d", players[n].name, &players[n].score) == 2) {
            n++;
        }
        @TODO@
        printf("%zu\n", n);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        char name[16];
        int score;
    } Player;

    int by_rank(const void *a, const void *b) {
        const Player *x = a, *y = b;
        if (x->score != y->score) {
            return (y->score > x->score) - (y->score < x->score);
        }
        return strcmp(x->name, y->name);
    }

    int main(void) {
        Player players[100];
        size_t n = 0;
        while (n < 100 && scanf("%15s %d", players[n].name, &players[n].score) == 2) {
            n++;
        }
        qsort(players, n, sizeof players[0], by_rank);
        size_t rank = 0;
        for (size_t i = 0; i < n; i++) {
            if (i == 0 || players[i].score != players[i - 1].score) {
                rank = i + 1;
            }
            printf("%zu. %s %d\n", rank, players[i].name, players[i].score);
        }
        return 0;
    }
    '''),
    [('ana 80\nbudi 95\ncici 80\ndedi 70\n', '1. budi 95\n2. ana 80\n2. cici 80\n4. dedi 70\n'), ('solo 10\n', '1. solo 10\n'), ('z 5\ny 5\nx 5\n', '1. x 5\n1. y 5\n1. z 5\n')],
    ('''
    **Theory.** The comparison receives `const void *` and converts them to `const Player *`. Comparing `y` with `x` sorts high to low; ties fall through to `strcmp` on the names. `qsort` is not stable, so the tie-breaker must be part of the comparison. Shared ranks change only when the score differs from the previous player, and then jump to position `i + 1`.

    **Practice.** `(y > x) - (y < x)` gives -1, 0 or 1 without the overflow risk of subtracting.
    ''', '''
    **Teori.** Pembanding menerima `const void *` lalu mengubahnya menjadi `const Player *`. Membandingkan `y` dengan `x` mengurutkan dari tinggi ke rendah; nilai seri diteruskan ke `strcmp` pada nama. `qsort` tidak stabil, jadi pemutus seri harus menjadi bagian dari pembanding. Peringkat bersama hanya berubah ketika skornya berbeda dari pemain sebelumnya, lalu melompat ke posisi `i + 1`.

    **Praktik.** `(y > x) - (y < x)` memberi -1, 0, atau 1 tanpa risiko overflow dari pengurangan.
    ''')),
  T(('Growable list of numbers', 'List angka yang bisa bertambah'),
    ('''
    Read integers until the end of input (there may be any number of them). Store them in an array that grows with `realloc`, doubling its capacity starting from 2. Print `count <n> capacity <c>`, then the numbers in reverse order separated by spaces (an empty line if there are none).
    ''', '''
    Baca bilangan bulat sampai input habis (jumlahnya bisa berapa saja). Simpan dalam array yang bertambah dengan `realloc`, menggandakan kapasitasnya mulai dari 2. Cetak `count <n> capacity <c>`, lalu angka-angkanya dalam urutan terbalik dipisah spasi (baris kosong jika tidak ada).
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>

    int main(void) {
        int *items = NULL;
        size_t len = 0, cap = 0;
        int value;
        while (scanf("%d", &value) == 1) {
            @TODO@
        }
        printf("count %zu capacity %zu\n", len, cap);
        free(items);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>

    int main(void) {
        int *items = NULL;
        size_t len = 0, cap = 0;
        int value;
        while (scanf("%d", &value) == 1) {
            if (len == cap) {
                size_t new_cap = cap ? cap * 2 : 2;
                int *bigger = realloc(items, new_cap * sizeof *bigger);
                if (bigger == NULL) {
                    free(items);
                    return 1;
                }
                items = bigger;
                cap = new_cap;
            }
            items[len++] = value;
        }
        printf("count %zu capacity %zu\n", len, cap);
        for (size_t i = len; i > 0; i--) {
            printf("%d%s", items[i - 1], i > 1 ? " " : "");
        }
        printf("\n");
        free(items);
        return 0;
    }
    '''),
    [('1 2 3\n', 'count 3 capacity 4\n3 2 1\n'), ('5\n-1\n7\n8\n9\n', 'count 5 capacity 8\n9 8 7 -1 5\n'), ('', 'count 0 capacity 0\n\n')],
    ('''
    **Theory.** Doubling the capacity means only a few `realloc` calls even for many items, so appending is fast on average. `realloc(NULL, size)` acts like `malloc`, which makes the first allocation the same code path. Assign to a temporary so a failure does not lose the old block.

    **Practice.** Counting down with `size_t` uses `i > 0` and `i - 1`, because an unsigned `i >= 0` is always true.
    ''', '''
    **Teori.** Menggandakan kapasitas berarti hanya sedikit pemanggilan `realloc` bahkan untuk banyak item, sehingga menambahkan item cepat secara rata-rata. `realloc(NULL, size)` berperilaku seperti `malloc`, sehingga alokasi pertama memakai jalur kode yang sama. Simpan ke variabel sementara agar kegagalan tidak menghilangkan blok lama.

    **Praktik.** Menghitung mundur dengan `size_t` memakai `i > 0` dan `i - 1`, karena `i >= 0` untuk unsigned selalu benar.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('What does a hash table use the hash value for?', 'Untuk apa hash table memakai nilai hash?'),
    [('To choose a bucket', 'Untuk memilih bucket'), ('To sort keys', 'Untuk mengurutkan kunci'), ('To encrypt values', 'Untuk mengenkripsi nilai')], 0,
    ('hash % number_of_buckets.', 'hash % jumlah_bucket.')),
  Q(('Why does the example map copy each key with malloc?', 'Mengapa map contoh menyalin setiap kunci dengan malloc?'),
    [('So it does not depend on the caller\'s buffer staying unchanged', 'Agar tidak bergantung pada buffer pemanggil yang tetap tidak berubah'), ('For speed', 'Demi kecepatan'), ('Keys must be on the heap', 'Kunci wajib di heap')], 0,
    ('The map owns its keys and frees them.', 'Map memiliki kuncinya dan membebaskannya.')),
  Q(('Which is a simple set for lowercase letters?', 'Mana set sederhana untuk huruf kecil?'),
    [('`bool seen[26]` indexed by `c - \'a\'`', '`bool seen[26]` yang diindeks dengan `c - \'a\'`'), ('A linked list', 'Linked list'), ('A string', 'Sebuah string')], 0,
    ('The letter is the index.', 'Hurufnya adalah indeks.')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words; words are at most 31 letters; at most 1000 distinct words). Print the 3 most frequent as `<word> <count>`, ties broken alphabetically. Print fewer if there are fewer distinct words.
    ''', '''
    Baca seluruh teks. Hitung kata tanpa membedakan besar kecil huruf, dengan kata berupa deretan huruf ASCII (selain huruf memisahkan kata; panjang kata paling banyak 31 huruf; paling banyak 1000 kata berbeda). Cetak 3 yang paling sering sebagai `<kata> <jumlah>`, seri diputus menurut abjad. Cetak lebih sedikit jika kata berbeda lebih sedikit.
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        char word[32];
        int count;
    } WordCount;

    int main(void) {
        static WordCount words[1000];
        size_t n = 0;
        @TODO@
        printf("%zu\n", n);
        return 0;
    }
    '''),
    CF(r'''
    #include <ctype.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        char word[32];
        int count;
    } WordCount;

    static WordCount words[1000];
    static size_t n = 0;

    void add_word(const char *w) {
        for (size_t i = 0; i < n; i++) {
            if (strcmp(words[i].word, w) == 0) {
                words[i].count++;
                return;
            }
        }
        snprintf(words[n].word, sizeof words[n].word, "%s", w);
        words[n].count = 1;
        n++;
    }

    int by_count(const void *a, const void *b) {
        const WordCount *x = a, *y = b;
        if (x->count != y->count) {
            return y->count - x->count;
        }
        return strcmp(x->word, y->word);
    }

    int main(void) {
        char current[32];
        size_t len = 0;
        int c;
        while ((c = getchar()) != EOF) {
            if (isalpha(c)) {
                if (len < sizeof current - 1) {
                    current[len++] = (char)tolower(c);
                }
            } else if (len > 0) {
                current[len] = '\0';
                add_word(current);
                len = 0;
            }
        }
        if (len > 0) {
            current[len] = '\0';
            add_word(current);
        }
        qsort(words, n, sizeof words[0], by_count);
        for (size_t i = 0; i < n && i < 3; i++) {
            printf("%s %d\n", words[i].word, words[i].count);
        }
        return 0;
    }
    '''),
    [('the cat and the hat. The END\n', 'the 3\nand 1\ncat 1\n'), ('Go go GO!\nrust\n', 'go 3\nrust 1\n'), ("it's a dog-eat-dog world, a dog's world\n", 'dog 3\na 2\ns 2\n')],
    ('''
    **Theory.** Reading one character at a time with `getchar` and collecting letters into `current` splits words on any non-letter. The table here is an array searched linearly, which is fine for a few hundred words; a hash table would make each lookup constant time for large texts. Sorting by count descending, then by word, gives the top three.

    **Practice.** Remember the last word when the input does not end with a separator.
    ''', '''
    **Teori.** Membaca satu karakter sekaligus dengan `getchar` dan mengumpulkan huruf ke `current` memecah kata di setiap karakter yang bukan huruf. Tabel di sini adalah array yang dicari secara linear, cukup untuk beberapa ratus kata; hash table akan membuat setiap pencarian berwaktu konstan untuk teks besar. Mengurutkan berdasarkan jumlah menurun, lalu kata, memberi tiga teratas.

    **Praktik.** Jangan lupa kata terakhir ketika input tidak diakhiri pemisah.
    ''')),
  T(('Class overlap', 'Irisan kelas'),
    ('''
    The first line lists student ids in class A, the second in class B (integers from 0 to 999 separated by spaces; a line may be empty; ids may repeat). Print three lines: `both: …`, `only A: …`, `only B: …`, each with ids ascending separated by spaces, or `-` when empty. Use two `bool` arrays as sets.
    ''', '''
    Baris pertama mendaftar id siswa di kelas A, baris kedua di kelas B (bilangan bulat dari 0 sampai 999 dipisah spasi; sebuah baris boleh kosong; id boleh berulang). Cetak tiga baris: `both: …`, `only A: …`, `only B: …`, masing-masing berisi id menaik dipisah spasi, atau `-` ketika kosong. Pakai dua array `bool` sebagai set.
    '''),
    CF(r'''
    #include <stdbool.h>
    #include <stdio.h>
    #include <stdlib.h>

    static bool in_a[1000], in_b[1000];

    void read_set(bool *set) {
        char line[4096];
        if (fgets(line, sizeof line, stdin) == NULL) {
            return;
        }
        @TODO@
    }

    int main(void) {
        read_set(in_a);
        read_set(in_b);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdbool.h>
    #include <stdio.h>
    #include <stdlib.h>

    static bool in_a[1000], in_b[1000];

    void read_set(bool *set) {
        char line[4096];
        if (fgets(line, sizeof line, stdin) == NULL) {
            return;
        }
        char *p = line, *end;
        for (long id = strtol(p, &end, 10); end != p; id = strtol(p, &end, 10)) {
            set[id] = true;
            p = end;
        }
    }

    void show(const char *label, bool want_a, bool want_b) {
        printf("%s:", label);
        bool any = false;
        for (int id = 0; id < 1000; id++) {
            if (in_a[id] == want_a && in_b[id] == want_b && (want_a || want_b)) {
                printf(" %d", id);
                any = true;
            }
        }
        printf("%s\n", any ? "" : " -");
    }

    int main(void) {
        read_set(in_a);
        read_set(in_b);
        show("both", true, true);
        show("only A", true, false);
        show("only B", false, true);
        return 0;
    }
    '''),
    [('3 1 2\n2 4 3\n', 'both: 2 3\nonly A: 1\nonly B: 4\n'), ('7 7 9\n9\n', 'both: 9\nonly A: 7\nonly B: -\n'), ('\n500 0\n', 'both: -\nonly A: -\nonly B: 0 500\n')],
    ('''
    **Theory.** When values come from a small known range, a `bool` array indexed by the value is the simplest and fastest set: inserting, testing and removing are one array access each, repeats are harmless, and walking the array in order gives sorted output for free. Intersection and differences are just combinations of the two flags.

    **Practice.** Repeated `strtol` calls walk through a line of numbers: each call starts where the previous one ended, and stops when `end` does not move.
    ''', '''
    **Teori.** Ketika nilai berasal dari rentang kecil yang diketahui, array `bool` yang diindeks dengan nilai itu adalah set paling sederhana dan paling cepat: menambah, menguji, dan menghapus masing-masing satu akses array, pengulangan tidak berbahaya, dan menelusuri array secara berurutan memberi output terurut secara gratis. Irisan dan selisih hanyalah kombinasi dari kedua flag.

    **Praktik.** Pemanggilan `strtol` berulang menelusuri satu baris angka: setiap pemanggilan dimulai di tempat pemanggilan sebelumnya berakhir, dan berhenti ketika `end` tidak bergerak.
    ''')),
])

exam(L, 'oop', [
  Q(('How does C imitate a method?', 'Bagaimana C meniru method?'),
    [('A function whose first parameter is a pointer to the struct', 'Fungsi yang parameter pertamanya pointer ke struct'), ('With the class keyword', 'Dengan kata kunci class'), ('It cannot', 'Tidak bisa')], 0,
    ('C++ passes `this` the same way.', 'C++ mengirim `this` dengan cara yang sama.')),
  Q(('What do designated initialisers like `{.qty = 2}` do with other fields?', 'Apa yang dilakukan designated initializer seperti `{.qty = 2}` pada field lain?'),
    [('Leave garbage', 'Membiarkan sampah'), ('Set them to zero', 'Mengaturnya menjadi nol'), ('Copy qty', 'Menyalin qty')], 1,
    ('Partial initialisation zeroes the rest.', 'Inisialisasi sebagian membuat sisanya nol.')),
  Q(('What is an enum in C?', 'Apa itu enum di C?'),
    [('Named integer constants', 'Konstanta integer bernama'), ('A string list', 'Daftar string'), ('A class', 'Sebuah class')], 0,
    ('Each name is an int value.', 'Setiap nama adalah nilai int.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Define `typedef struct { char owner[32]; long balance; } Account;` with `void deposit(Account *a, long n)` and `int withdraw(Account *a, long n)` (returns 0 and changes nothing when funds are short). The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.
    ''', '''
    Definisikan `typedef struct { char owner[32]; long balance; } Account;` dengan `void deposit(Account *a, long n)` dan `int withdraw(Account *a, long n)` (mengembalikan 0 dan tidak mengubah apa pun ketika dana kurang). Baris pertama masukan adalah pemiliknya; setiap baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <string.h>

    typedef struct {
        char owner[32];
        long balance;
    } Account;

    @TODO@

    int main(void) {
        Account acc = {0};
        if (scanf("%31s", acc.owner) != 1) {
            return 1;
        }
        printf("%s: %ld\n", acc.owner, acc.balance);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <string.h>

    typedef struct {
        char owner[32];
        long balance;
    } Account;

    void deposit(Account *a, long n) {
        a->balance += n;
    }

    int withdraw(Account *a, long n) {
        if (n > a->balance) {
            return 0;
        }
        a->balance -= n;
        return 1;
    }

    int main(void) {
        Account acc = {0};
        if (scanf("%31s", acc.owner) != 1) {
            return 1;
        }
        char cmd[16];
        long n;
        while (scanf("%15s %ld", cmd, &n) == 2) {
            int ok = 1;
            if (strcmp(cmd, "deposit") == 0) {
                deposit(&acc, n);
            } else {
                ok = withdraw(&acc, n);
            }
            if (ok) {
                printf("ok %ld\n", acc.balance);
            } else {
                printf("error: insufficient funds (%ld)\n", acc.balance);
            }
        }
        printf("%s: %ld\n", acc.owner, acc.balance);
        return 0;
    }
    '''),
    [('Nina\ndeposit 100\nwithdraw 30\nwithdraw 100\n', 'ok 100\nok 70\nerror: insufficient funds (70)\nNina: 70\n'), ('Budi\n', 'Budi: 0\n'), ('Sari\nwithdraw 1\ndeposit 5\nwithdraw 5\n', 'error: insufficient funds (0)\nok 5\nok 0\nSari: 0\n')],
    ('''
    **Theory.** Functions that change the account take `Account *` and use `->` to reach the fields; passing the struct by value would change a copy. `withdraw` reports failure through its return value and leaves the balance untouched, so the account can never go negative.

    **Practice.** `Account acc = {0};` starts with an empty owner and a zero balance.
    ''', '''
    **Teori.** Fungsi yang mengubah rekening menerima `Account *` dan memakai `->` untuk menjangkau field-nya; mengirim struct sebagai nilai hanya akan mengubah salinannya. `withdraw` melaporkan kegagalan lewat nilai kembaliannya dan tidak menyentuh saldo, sehingga rekening tidak pernah bisa negatif.

    **Praktik.** `Account acc = {0};` dimulai dengan pemilik kosong dan saldo nol.
    ''')),
  T(('Shapes with a tagged union', 'Bangun datar dengan tagged union'),
    ('''
    Define `typedef enum { CIRCLE, RECT, TRIANGLE } Kind;` and a struct holding the kind and its numbers, with functions `area` and `perimeter` that `switch` on the kind. Each line is `circle r`, `rect w h` or `triangle a b c`; print `<kind> area=<a> perimeter=<p>` with two decimals. Use 3.14159265358979 for pi and Heron's formula for the triangle.
    ''', '''
    Definisikan `typedef enum { CIRCLE, RECT, TRIANGLE } Kind;` dan struct yang menyimpan jenis serta angka-angkanya, dengan fungsi `area` dan `perimeter` yang melakukan `switch` pada jenisnya. Setiap baris berisi `circle r`, `rect w h`, atau `triangle a b c`; cetak `<jenis> area=<a> perimeter=<p>` dengan dua desimal. Pakai 3.14159265358979 untuk pi dan rumus Heron untuk segitiga.
    '''),
    CF(r'''
    #include <math.h>
    #include <stdio.h>
    #include <string.h>

    typedef enum { CIRCLE, RECT, TRIANGLE } Kind;

    @TODO@

    int main(void) {
        char kind[16];
        while (scanf("%15s", kind) == 1) {
            printf("%s\n", kind);
            scanf("%*[^\n]");
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <math.h>
    #include <stdio.h>
    #include <string.h>

    typedef enum { CIRCLE, RECT, TRIANGLE } Kind;

    typedef struct {
        Kind kind;
        double a, b, c;
    } Shape;

    static const double PI = 3.14159265358979;

    double area(const Shape *s) {
        switch (s->kind) {
            case CIRCLE: return PI * s->a * s->a;
            case RECT: return s->a * s->b;
            case TRIANGLE: {
                double p = (s->a + s->b + s->c) / 2;
                return sqrt(p * (p - s->a) * (p - s->b) * (p - s->c));
            }
        }
        return 0;
    }

    double perimeter(const Shape *s) {
        switch (s->kind) {
            case CIRCLE: return 2 * PI * s->a;
            case RECT: return 2 * (s->a + s->b);
            case TRIANGLE: return s->a + s->b + s->c;
        }
        return 0;
    }

    int main(void) {
        char kind[16];
        while (scanf("%15s", kind) == 1) {
            Shape s = {0};
            if (strcmp(kind, "circle") == 0) {
                s.kind = CIRCLE;
                scanf("%lf", &s.a);
            } else if (strcmp(kind, "rect") == 0) {
                s.kind = RECT;
                scanf("%lf %lf", &s.a, &s.b);
            } else {
                s.kind = TRIANGLE;
                scanf("%lf %lf %lf", &s.a, &s.b, &s.c);
            }
            printf("%s area=%.2f perimeter=%.2f\n", kind, area(&s), perimeter(&s));
        }
        return 0;
    }
    '''),
    [('circle 1\n', 'circle area=3.14 perimeter=6.28\n'), ('rect 2 3.5\ntriangle 3 4 5\n', 'rect area=7.00 perimeter=11.00\ntriangle area=6.00 perimeter=12.00\n'), ('circle 2.5\ntriangle 2 2 2\n', 'circle area=19.63 perimeter=15.71\ntriangle area=1.73 perimeter=6.00\n')],
    ('''
    **Theory.** A struct with a `kind` field and a `switch` on it is a **tagged union**, C's version of a class hierarchy with a fixed set of variants. With all enum values handled and no `default`, the compiler (with `-Wswitch`) warns when a new kind is added but not handled. Heron's formula: with `p` the half perimeter, area = √(p(p−a)(p−b)(p−c)).

    **Practice.** A block `{ … }` after `case TRIANGLE:` allows declaring a local variable there.
    ''', '''
    **Teori.** Struct dengan field `kind` dan `switch` padanya adalah **tagged union**, versi C dari hierarki class dengan kumpulan varian yang tetap. Dengan semua nilai enum tertangani dan tanpa `default`, compiler (dengan `-Wswitch`) memperingatkan ketika jenis baru ditambahkan tetapi belum ditangani. Rumus Heron: dengan `p` setengah keliling, luas = √(p(p−a)(p−b)(p−c)).

    **Praktik.** Blok `{ … }` setelah `case TRIANGLE:` memungkinkan deklarasi variabel lokal di sana.
    ''')),
])

exam(L, 'interfaces', [
  Q(('How do you call the function stored in `BinaryOp op`?', 'Bagaimana memanggil fungsi yang disimpan di `BinaryOp op`?'),
    [('`op(2, 3)`', '`op(2, 3)`'), ('`*op[2, 3]`', '`*op[2, 3]`'), ('`call op`', '`call op`')], 0,
    ('`(*op)(2, 3)` also works.', '`(*op)(2, 3)` juga bisa.')),
  Q(('Why is `base` the first field of `Circle` in the vtable example?', 'Mengapa `base` menjadi field pertama `Circle` di contoh vtable?'),
    [('So a Circle pointer and its base pointer have the same address', 'Agar pointer Circle dan pointer base-nya punya alamat yang sama'), ('Alphabetical order', 'Urutan abjad'), ('No reason', 'Tidak ada alasan')], 0,
    ('That makes the casts valid.', 'Itu membuat cast-nya sah.')),
  Q(('What does a generic C function need besides a `void *`?', 'Apa yang dibutuhkan fungsi generik C selain `void *`?'),
    [('The element size and functions that understand the real type', 'Ukuran elemen dan fungsi yang memahami tipe sebenarnya'), ('Nothing', 'Tidak ada'), ('A template', 'Sebuah template')], 0,
    ('Like qsort.', 'Seperti qsort.')),
], [
  T(('Priced items', 'Barang berharga'),
    ('''
    Build an interface: `typedef struct { long (*price)(const void *); void (*label)(const void *, char *, size_t); } PricedVT;` and an item struct holding a `const PricedVT *` plus its data. Implement it for food (`food NAME PRICE`, label is the name) and tickets (`ticket EVENT SEATS EACH`, label `<event> x<seats>`, price seats × each). For each input line print `<label>: <price>`, then `total <sum>`.
    ''', '''
    Bangun sebuah interface: `typedef struct { long (*price)(const void *); void (*label)(const void *, char *, size_t); } PricedVT;` dan struct item yang menyimpan `const PricedVT *` beserta datanya. Implementasikan untuk makanan (`food NAMA HARGA`, label adalah namanya) dan tiket (`ticket ACARA KURSI EACH`, label `<acara> x<kursi>`, harga kursi × each). Untuk setiap baris masukan cetak `<label>: <harga>`, lalu `total <jumlah>`.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <string.h>

    typedef struct {
        long (*price)(const void *);
        void (*label)(const void *, char *, size_t);
    } PricedVT;

    @TODO@

    int main(void) {
        char kind[16];
        while (scanf("%15s", kind) == 1) {
            scanf("%*[^\n]");
            printf("%s\n", kind);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <string.h>

    typedef struct {
        long (*price)(const void *);
        void (*label)(const void *, char *, size_t);
    } PricedVT;

    typedef struct {
        const PricedVT *vt;
        char name[32];
        long a, b; // food: price in a; ticket: seats in a, each in b
    } Item;

    static long food_price(const void *self) {
        return ((const Item *)self)->a;
    }
    static void food_label(const void *self, char *out, size_t size) {
        snprintf(out, size, "%s", ((const Item *)self)->name);
    }
    static long ticket_price(const void *self) {
        const Item *t = self;
        return t->a * t->b;
    }
    static void ticket_label(const void *self, char *out, size_t size) {
        const Item *t = self;
        snprintf(out, size, "%s x%ld", t->name, t->a);
    }

    static const PricedVT FOOD = {food_price, food_label};
    static const PricedVT TICKET = {ticket_price, ticket_label};

    int main(void) {
        char kind[16];
        long total = 0;
        while (scanf("%15s", kind) == 1) {
            Item it = {0};
            if (strcmp(kind, "food") == 0) {
                it.vt = &FOOD;
                scanf("%31s %ld", it.name, &it.a);
            } else {
                it.vt = &TICKET;
                scanf("%31s %ld %ld", it.name, &it.a, &it.b);
            }
            char label[64];
            it.vt->label(&it, label, sizeof label);
            long p = it.vt->price(&it);
            printf("%s: %ld\n", label, p);
            total += p;
        }
        printf("total %ld\n", total);
        return 0;
    }
    '''),
    [('food nasi 15000\nticket concert 2 250000\n', 'nasi: 15000\nconcert x2: 500000\ntotal 515000\n'), ('ticket film 3 40000\n', 'film x3: 120000\ntotal 120000\n'), ('food teh 5000\nfood kopi 12000\n', 'teh: 5000\nkopi: 12000\ntotal 17000\n')],
    ('''
    **Theory.** The vtable holds one function pointer per operation, and each kind of item points at its own table. The printing loop only calls `it.vt->label` and `it.vt->price`, so it never checks which kind it has; adding a new kind means writing two functions and one table. Methods take `const void *self` and cast it back, the same pattern `qsort` uses.

    **Practice.** Writing the label into a caller-provided buffer with `snprintf` avoids returning a pointer to a local array.
    ''', '''
    **Teori.** Vtable menyimpan satu pointer fungsi per operasi, dan setiap jenis item menunjuk ke tabelnya sendiri. Loop pencetak hanya memanggil `it.vt->label` dan `it.vt->price`, jadi tidak pernah memeriksa jenis yang dimilikinya; menambah jenis baru berarti menulis dua fungsi dan satu tabel. Method menerima `const void *self` lalu meng-cast-nya kembali, pola yang sama dengan yang dipakai `qsort`.

    **Praktik.** Menulis label ke buffer yang disediakan pemanggil dengan `snprintf` menghindari pengembalian pointer ke array lokal.
    ''')),
  T(('Generic largest', 'Terbesar generik'),
    ('''
    Write `const void *largest(const void *base, size_t n, size_t size, int (*cmp)(const void *, const void *))` returning a pointer to the largest element (the first one on ties) or `NULL` when `n` is 0. The input has three lines: integers, then decimals, then words (any may be empty; at most 50 items each, words up to 31 letters). Print `largest: <value>` or `largest: none` for each line; print decimals with `%g`.
    ''', '''
    Tulis `const void *largest(const void *base, size_t n, size_t size, int (*cmp)(const void *, const void *))` yang mengembalikan pointer ke elemen terbesar (yang pertama bila seri) atau `NULL` ketika `n` bernilai 0. Masukan terdiri dari tiga baris: bilangan bulat, lalu desimal, lalu kata (masing-masing boleh kosong; paling banyak 50 item per baris, kata paling banyak 31 huruf). Cetak `largest: <nilai>` atau `largest: none` untuk setiap baris; cetak desimal dengan `%g`.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    const void *largest(const void *base, size_t n, size_t size, int (*cmp)(const void *, const void *)) {
        @TODO@
        return NULL;
    }

    int main(void) {
        char line[2048];
        while (fgets(line, sizeof line, stdin)) {
            printf("largest: none\n");
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    const void *largest(const void *base, size_t n, size_t size, int (*cmp)(const void *, const void *)) {
        if (n == 0) {
            return NULL;
        }
        const char *best = base;
        for (size_t i = 1; i < n; i++) {
            const char *item = (const char *)base + i * size;
            if (cmp(item, best) > 0) {
                best = item;
            }
        }
        return best;
    }

    int cmp_long(const void *a, const void *b) {
        long x = *(const long *)a, y = *(const long *)b;
        return (x > y) - (x < y);
    }
    int cmp_double(const void *a, const void *b) {
        double x = *(const double *)a, y = *(const double *)b;
        return (x > y) - (x < y);
    }
    int cmp_word(const void *a, const void *b) {
        return strcmp(a, b);
    }

    int main(void) {
        char line[2048];
        long ints[50];
        double reals[50];
        char words[50][32];
        size_t ni = 0, nr = 0, nw = 0;
        int offset;

        if (fgets(line, sizeof line, stdin)) {
            for (char *p = line; ni < 50 && sscanf(p, "%ld%n", &ints[ni], &offset) == 1; p += offset) {
                ni++;
            }
        }
        if (fgets(line, sizeof line, stdin)) {
            for (char *p = line; nr < 50 && sscanf(p, "%lf%n", &reals[nr], &offset) == 1; p += offset) {
                nr++;
            }
        }
        if (fgets(line, sizeof line, stdin)) {
            for (char *p = line; nw < 50 && sscanf(p, "%31s%n", words[nw], &offset) == 1; p += offset) {
                nw++;
            }
        }

        const long *li = largest(ints, ni, sizeof ints[0], cmp_long);
        const double *lr = largest(reals, nr, sizeof reals[0], cmp_double);
        const char *lw = largest(words, nw, sizeof words[0], cmp_word);
        li ? printf("largest: %ld\n", *li) : printf("largest: none\n");
        lr ? printf("largest: %g\n", *lr) : printf("largest: none\n");
        lw ? printf("largest: %s\n", lw) : printf("largest: none\n");
        return 0;
    }
    '''),
    [('3 9 -2\n1.5 0.25\npear apple zebra\n', 'largest: 9\nlargest: 1.5\nlargest: zebra\n'), ('-5\n\nbanana\n', 'largest: -5\nlargest: none\nlargest: banana\n'), ('\n2.75 2.5\nAda ada\n', 'largest: none\nlargest: 2.75\nlargest: ada\n')],
    ('''
    **Theory.** `largest` never looks at the values itself: it steps through memory `size` bytes at a time (as `const char *`, so arithmetic counts bytes) and asks `cmp` which is bigger. Each comparison function converts the `void *` back to the real element type; for the `char[32]` words, the element pointer is already the string. Using `>` keeps the first element on ties.

    **Practice.** `%n` in `sscanf` stores how many characters were consumed, which lets the loop walk through a line of values.
    ''', '''
    **Teori.** `largest` tidak pernah melihat nilainya sendiri: ia melangkah di memori `size` byte sekaligus (sebagai `const char *`, sehingga aritmetikanya menghitung byte) dan bertanya kepada `cmp` mana yang lebih besar. Setiap fungsi pembanding mengubah `void *` kembali ke tipe elemen sebenarnya; untuk kata `char[32]`, pointer elemennya sudah berupa string. Memakai `>` mempertahankan elemen pertama bila seri.

    **Praktik.** `%n` di `sscanf` menyimpan berapa karakter yang sudah dipakai, sehingga loop bisa menelusuri satu baris nilai.
    ''')),
])
