import sys; sys.path.insert(0, 'tools/content')
from gen import *
from cutil import CF
L = 'c'

exam(L, 'memory', [
  Q(('Where does memory from `malloc` live?', 'Di mana memori dari `malloc` berada?'),
    [('On the stack', 'Di stack'), ('On the heap, until you free it', 'Di heap, sampai kamu membebaskannya'), ('In a register', 'Di register')], 1,
    ('It outlives the function that allocated it.', 'Ia hidup lebih lama dari fungsi yang mengalokasikannya.')),
  Q(('What is a dangling pointer?', 'Apa itu dangling pointer?'),
    [('A pointer to memory that was freed or went out of scope', 'Pointer ke memori yang sudah dibebaskan atau keluar dari cakupan'), ('A NULL pointer', 'Pointer NULL'), ('A pointer to a constant', 'Pointer ke konstanta')], 0,
    ('Using it is undefined behaviour.', 'Memakainya adalah undefined behaviour.')),
  Q(('What does a deep copy of a struct with a `char *name` do?', 'Apa yang dilakukan salinan dalam dari struct dengan `char *name`?'),
    [('Copies the pointer only', 'Hanya menyalin pointer-nya'), ('Allocates a new buffer and copies the text', 'Mengalokasikan buffer baru dan menyalin teksnya'), ('Frees the original', 'Membebaskan yang asli')], 1,
    ('Each copy then owns its own text.', 'Setiap salinan lalu memiliki teksnya sendiri.')),
], [
  T(('Duplicate and join', 'Gandakan dan gabungkan'),
    ('''
    Write `char *join_words(char **words, size_t n, const char *sep)` that returns a new heap string with the words joined by `sep` (an empty string for `n == 0`), and `char *str_dup(const char *s)`. Read words until the end of input, storing a `str_dup` copy of each in a growable array of `char *`. Print the words joined by `, `, then joined by `-`, then `<n> words, <bytes> bytes` where bytes is the length of the first joined string. Free everything.
    ''', '''
    Tulis `char *join_words(char **words, size_t n, const char *sep)` yang mengembalikan string heap baru berisi kata-kata yang digabung dengan `sep` (string kosong untuk `n == 0`), dan `char *str_dup(const char *s)`. Baca kata sampai input habis, simpan salinan `str_dup` dari masing-masing dalam array `char *` yang bisa bertambah. Cetak kata-katanya digabung dengan `, `, lalu digabung dengan `-`, lalu `<n> words, <bytes> bytes` dengan bytes adalah panjang string gabungan pertama. Bebaskan semuanya.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    char *str_dup(const char *s) {
        @TODO@
        return NULL;
    }

    char *join_words(char **words, size_t n, const char *sep) {
        return str_dup("");
    }

    int main(void) {
        char word[64];
        size_t n = 0;
        while (scanf("%63s", word) == 1) {
            n++;
        }
        printf("%zu words\n", n);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    char *str_dup(const char *s) {
        char *copy = malloc(strlen(s) + 1);
        if (copy) {
            strcpy(copy, s);
        }
        return copy;
    }

    char *join_words(char **words, size_t n, const char *sep) {
        size_t total = 1;
        for (size_t i = 0; i < n; i++) {
            total += strlen(words[i]) + (i ? strlen(sep) : 0);
        }
        char *out = malloc(total);
        if (out == NULL) {
            return NULL;
        }
        out[0] = '\0';
        for (size_t i = 0; i < n; i++) {
            if (i) {
                strcat(out, sep);
            }
            strcat(out, words[i]);
        }
        return out;
    }

    int main(void) {
        char word[64];
        char **words = NULL;
        size_t n = 0, cap = 0;
        while (scanf("%63s", word) == 1) {
            if (n == cap) {
                cap = cap ? cap * 2 : 4;
                char **bigger = realloc(words, cap * sizeof *bigger);
                if (bigger == NULL) {
                    return 1;
                }
                words = bigger;
            }
            words[n++] = str_dup(word);
        }
        char *a = join_words(words, n, ", ");
        char *b = join_words(words, n, "-");
        printf("%s\n%s\n%zu words, %zu bytes\n", a, b, n, strlen(a));
        free(a);
        free(b);
        for (size_t i = 0; i < n; i++) {
            free(words[i]);
        }
        free(words);
        return 0;
    }
    '''),
    [('nasi goreng spesial\n', 'nasi, goreng, spesial\nnasi-goreng-spesial\n3 words, 21 bytes\n'), ('solo\n', 'solo\nsolo\n1 words, 4 bytes\n'), ('a b\nc d e\n', 'a, b, c, d, e\na-b-c-d-e\n5 words, 13 bytes\n')],
    ('''
    **Theory.** `word` is reused for every read, so storing `word` itself would leave every element pointing at the same buffer (a shallow copy). `str_dup` gives each word its own heap copy. `join_words` first measures the exact size (plus one for the terminator), then allocates once. Every `malloc` has one matching `free`: the two joined strings, each word, and the array of pointers.

    **Practice.** Free the words before freeing the array that holds their pointers.
    ''', '''
    **Teori.** `word` dipakai ulang untuk setiap pembacaan, jadi menyimpan `word` itu sendiri akan membuat setiap elemen menunjuk ke buffer yang sama (salinan dangkal). `str_dup` memberi setiap kata salinan heap-nya sendiri. `join_words` lebih dulu mengukur ukuran persisnya (ditambah satu untuk penutup), lalu mengalokasikan sekali. Setiap `malloc` punya satu `free` yang cocok: dua string gabungan, setiap kata, dan array berisi pointer.

    **Praktik.** Bebaskan kata-katanya sebelum membebaskan array yang menyimpan pointer-nya.
    ''')),
  T(('Linked stack', 'Stack berantai'),
    ('''
    Implement a stack of ints as a singly linked list: `push` allocates a node, `pop` removes the top node, frees it and returns 1 (or 0 when empty), and `stack_free` releases all nodes. Each input line is `push N`, `pop` or `peek`. Print `popped <n>` / `peeked <n>`, or `empty`. At the end print `left <count>` and free the stack.
    ''', '''
    Implementasikan stack berisi int sebagai singly linked list: `push` mengalokasikan sebuah node, `pop` menghapus node teratas, membebaskannya, dan mengembalikan 1 (atau 0 ketika kosong), dan `stack_free` melepaskan semua node. Setiap baris masukan berupa `push N`, `pop`, atau `peek`. Cetak `popped <n>` / `peeked <n>`, atau `empty`. Di akhir cetak `left <jumlah>` lalu bebaskan stack-nya.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct Node {
        int value;
        struct Node *next;
    } Node;

    @TODO@

    int main(void) {
        char cmd[16];
        while (scanf("%15s", cmd) == 1) {
            printf("%s\n", cmd);
            scanf("%*[^\n]");
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct Node {
        int value;
        struct Node *next;
    } Node;

    int push(Node **top, int value) {
        Node *n = malloc(sizeof *n);
        if (n == NULL) {
            return 0;
        }
        n->value = value;
        n->next = *top;
        *top = n;
        return 1;
    }

    int pop(Node **top, int *out) {
        if (*top == NULL) {
            return 0;
        }
        Node *old = *top;
        *out = old->value;
        *top = old->next;
        free(old);
        return 1;
    }

    void stack_free(Node **top) {
        int ignored;
        while (pop(top, &ignored)) {
        }
    }

    int main(void) {
        Node *top = NULL;
        char cmd[16];
        while (scanf("%15s", cmd) == 1) {
            int v;
            if (strcmp(cmd, "push") == 0) {
                scanf("%d", &v);
                push(&top, v);
            } else if (strcmp(cmd, "pop") == 0) {
                pop(&top, &v) ? printf("popped %d\n", v) : printf("empty\n");
            } else {
                top ? printf("peeked %d\n", top->value) : printf("empty\n");
            }
        }
        int count = 0;
        for (Node *n = top; n; n = n->next) {
            count++;
        }
        printf("left %d\n", count);
        stack_free(&top);
        return 0;
    }
    '''),
    [('push 1\npush 2\npeek\npop\npop\npop\n', 'peeked 2\npopped 2\npopped 1\nempty\nleft 0\n'), ('peek\npush 5\npush 6\npush 7\npop\n', 'empty\npopped 7\nleft 2\n'), ('push -3\n', 'left 1\n')],
    ('''
    **Theory.** Each node lives on the heap and points to the one below it. `push` and `pop` take `Node **top` (a pointer to the caller's pointer) because they must change which node is on top. `pop` saves the value and the next pointer **before** freeing the node: reading `old->next` after `free(old)` would be a use-after-free.

    **Practice.** `stack_free` reuses `pop`, so there is only one place that frees nodes.
    ''', '''
    **Teori.** Setiap node tinggal di heap dan menunjuk ke node di bawahnya. `push` dan `pop` menerima `Node **top` (pointer ke pointer milik pemanggil) karena keduanya harus mengubah node mana yang berada di atas. `pop` menyimpan nilai dan pointer next **sebelum** membebaskan node: membaca `old->next` setelah `free(old)` adalah use-after-free.

    **Praktik.** `stack_free` memakai ulang `pop`, jadi hanya ada satu tempat yang membebaskan node.
    ''')),
])

exam(L, 'concurrency', [
  Q(('What protects shared data between pthreads?', 'Apa yang melindungi data bersama antar pthread?'),
    [('A mutex (pthread_mutex_lock / unlock)', 'Mutex (pthread_mutex_lock / unlock)'), ('A comment', 'Komentar'), ('const', 'const')], 0,
    ('Or atomic operations for simple values.', 'Atau operasi atomik untuk nilai sederhana.')),
  Q(('What does `atomic_fetch_add(&n, 1)` return?', 'Apa yang dikembalikan `atomic_fetch_add(&n, 1)`?'),
    [('The new value', 'Nilai baru'), ('The old value', 'Nilai lama'), ('Nothing', 'Tidak ada')], 1,
    ('Add 1 to get the new value.', 'Tambahkan 1 untuk mendapat nilai baru.')),
  Q(('In a cooperative event loop, what happens if one task computes for a long time?', 'Dalam event loop kooperatif, apa yang terjadi jika satu task menghitung sangat lama?'),
    [('Other tasks are blocked until it returns', 'Task lain terhalang sampai ia kembali'), ('It is moved to another core', 'Ia dipindah ke core lain'), ('Nothing', 'Tidak ada')], 0,
    ('Tasks must yield often.', 'Task harus sering menyerahkan giliran.')),
], [
  T(('Round-robin scheduler', 'Penjadwal round-robin'),
    ('''
    Simulate cooperative tasks. Each input line is `name work` (name up to 15 letters, work 1 to 1000, at most 20 tasks). The scheduler gives each unfinished task, in input order, a slice of at most 3 units per round. Print `<name> ran <units>, <left> left` for every slice, and `<name> finished at round <r>` when a task's work reaches 0. Finish with `rounds <r>`.
    ''', '''
    Simulasikan task kooperatif. Setiap baris masukan berisi `nama kerja` (nama paling banyak 15 huruf, kerja 1 sampai 1000, paling banyak 20 task). Penjadwal memberi setiap task yang belum selesai, sesuai urutan masukan, jatah paling banyak 3 unit per putaran. Cetak `<nama> ran <unit>, <sisa> left` untuk setiap jatah, dan `<nama> finished at round <r>` ketika kerja sebuah task mencapai 0. Akhiri dengan `rounds <r>`.
    '''),
    CF(r'''
    #include <stdio.h>

    typedef struct {
        char name[16];
        int left;
    } Task;

    int main(void) {
        Task tasks[20];
        int n = 0;
        while (n < 20 && scanf("%15s %d", tasks[n].name, &tasks[n].left) == 2) {
            n++;
        }
        @TODO@
        printf("rounds 0\n");
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    typedef struct {
        char name[16];
        int left;
    } Task;

    int main(void) {
        Task tasks[20];
        int n = 0;
        while (n < 20 && scanf("%15s %d", tasks[n].name, &tasks[n].left) == 2) {
            n++;
        }
        int remaining = n, round = 0;
        while (remaining > 0) {
            round++;
            for (int i = 0; i < n; i++) {
                Task *t = &tasks[i];
                if (t->left == 0) {
                    continue;
                }
                int slice = t->left < 3 ? t->left : 3;
                t->left -= slice;
                printf("%s ran %d, %d left\n", t->name, slice, t->left);
                if (t->left == 0) {
                    printf("%s finished at round %d\n", t->name, round);
                    remaining--;
                }
            }
        }
        printf("rounds %d\n", round);
        return 0;
    }
    '''),
    [('a 4\nb 2\n', 'a ran 3, 1 left\nb ran 2, 0 left\nb finished at round 1\na ran 1, 0 left\na finished at round 2\nrounds 2\n'),
     ('solo 7\n', 'solo ran 3, 4 left\nsolo ran 3, 1 left\nsolo ran 1, 0 left\nsolo finished at round 3\nrounds 3\n'),
     ('x 3\ny 3\nz 1\n', 'x ran 3, 0 left\nx finished at round 1\ny ran 3, 0 left\ny finished at round 1\nz ran 1, 0 left\nz finished at round 1\nrounds 1\n')],
    ('''
    **Theory.** Cooperative multitasking gives each task a turn and trusts it to stop after a small slice; the scheduler keeps each task's progress in its struct, so a task resumes exactly where it left off. Because only one task runs at a time, no locks are needed. Operating-system schedulers do the same with time slices, but can also interrupt a task (preemption).

    **Practice.** A `remaining` counter ends the loop without rescanning all tasks.
    ''', '''
    **Teori.** Multitasking kooperatif memberi setiap task giliran dan memercayainya berhenti setelah jatah kecil; penjadwal menyimpan kemajuan setiap task di struct-nya, sehingga task melanjutkan tepat dari tempat ia berhenti. Karena hanya satu task yang berjalan pada satu waktu, tidak butuh lock. Penjadwal sistem operasi melakukan hal yang sama dengan jatah waktu, tetapi juga bisa menyela task (preemption).

    **Praktik.** Penghitung `remaining` mengakhiri loop tanpa memindai ulang semua task.
    ''')),
  T(('Atomic counters', 'Penghitung atomik'),
    ('''
    A server records visits with `atomic_int` counters, one per page in a fixed list: `/home`, `/shop`, `/cart`, `/help`. Each input line is a path; increment its counter with `atomic_fetch_add` and print `<path> #<n>` with the page's new count, or `<path> 404` for unknown paths. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.
    ''', '''
    Sebuah server mencatat kunjungan dengan penghitung `atomic_int`, satu per halaman dalam daftar tetap: `/home`, `/shop`, `/cart`, `/help`. Setiap baris masukan adalah sebuah path; tambah penghitungnya dengan `atomic_fetch_add` lalu cetak `<path> #<n>` dengan jumlah baru halaman itu, atau `<path> 404` untuk path yang tidak dikenal. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah>`.
    '''),
    CF(r'''
    #include <stdatomic.h>
    #include <stdio.h>
    #include <string.h>

    static const char *PAGES[] = {"/home", "/shop", "/cart", "/help"};
    static atomic_int counts[4];

    int main(void) {
        char path[64];
        while (scanf("%63s", path) == 1) {
            @TODO@
            printf("%s\n", path);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdatomic.h>
    #include <stdio.h>
    #include <string.h>

    static const char *PAGES[] = {"/home", "/shop", "/cart", "/help"};
    static atomic_int counts[4];

    int find_page(const char *path) {
        for (int i = 0; i < 4; i++) {
            if (strcmp(PAGES[i], path) == 0) {
                return i;
            }
        }
        return -1;
    }

    int main(void) {
        char path[64];
        while (scanf("%63s", path) == 1) {
            int i = find_page(path);
            if (i < 0) {
                printf("%s 404\n", path);
                continue;
            }
            int now = atomic_fetch_add(&counts[i], 1) + 1;
            printf("%s #%d\n", path, now);
        }
        int total = 0;
        for (int i = 0; i < 4; i++) {
            int c = atomic_load(&counts[i]);
            if (c > 0) {
                printf("%s %d\n", PAGES[i], c);
            }
            total += c;
        }
        printf("total %d\n", total);
        return 0;
    }
    '''),
    [('/home\n/shop\n/home\n', '/home #1\n/shop #1\n/home #2\n/home 2\n/shop 1\ntotal 3\n'), ('/admin\n', '/admin 404\ntotal 0\n'), ('/help\n/cart\n/x\n/help\n', '/help #1\n/cart #1\n/x 404\n/help #2\n/cart 1\n/help 2\ntotal 3\n')],
    ('''
    **Theory.** `atomic_fetch_add` performs read, add and write as one indivisible step and returns the **old** value, so adding 1 gives this visit's number. With several threads handling requests, plain `counts[i]++` could lose updates; the atomic version cannot. Static atomics start at zero like other static variables.

    **Practice.** `atomic_load` reads a consistent value for the summary.
    ''', '''
    **Teori.** `atomic_fetch_add` melakukan baca, tambah, dan tulis sebagai satu langkah yang tidak terbagi dan mengembalikan nilai **lama**, jadi menambahkan 1 memberi nomor kunjungan ini. Dengan beberapa thread yang menangani permintaan, `counts[i]++` biasa bisa kehilangan pembaruan; versi atomik tidak. Atomik static dimulai dari nol seperti variabel static lainnya.

    **Praktik.** `atomic_load` membaca nilai yang konsisten untuk ringkasannya.
    ''')),
])

exam(L, 'testing', [
  Q(('Why does a test macro print `__LINE__`?', 'Mengapa macro tes mencetak `__LINE__`?'),
    [('To show exactly which check failed', 'Untuk menunjukkan pemeriksaan mana yang gagal'), ('For speed', 'Demi kecepatan'), ('It is required', 'Diwajibkan')], 0,
    ('Along with the expression and both values.', 'Bersama ekspresi dan kedua nilainya.')),
  Q(('What does `do { … } while (0)` in a macro achieve?', 'Apa yang dicapai `do { … } while (0)` di dalam macro?'),
    [('The macro behaves like a single statement, safe inside if/else', 'Macro berperilaku seperti satu pernyataan, aman di dalam if/else'), ('It loops forever', 'Mengulang selamanya'), ('Nothing', 'Tidak ada')], 0,
    ('A classic macro idiom.', 'Idiom macro yang klasik.')),
  Q(('Which flags make the compiler report likely bugs?', 'Flag mana yang membuat compiler melaporkan kemungkinan bug?'),
    [('`-Wall -Wextra`', '`-Wall -Wextra`'), ('`-O3`', '`-O3`'), ('`-c`', '`-c`')], 0,
    ('Add -Werror to make them fatal.', 'Tambahkan -Werror agar menjadi fatal.')),
], [
  T(('Fix the bill splitter', 'Perbaiki pembagi tagihan'),
    ('''
    `split_bill(total, people, shares)` should fill `shares` with each person's share, where the first `total % people` people pay one more, so the shares add up to the total; it returns -1 for 0 people and 0 otherwise. The starter has a buggy version and a test runner that prints `tests <passed>/<run>`. Fix the function so all tests pass. Then, for each input line `total people` (people at most 20), print the shares separated by spaces or `error: no people`. The runner's line must stay first.
    ''', '''
    `split_bill(total, people, shares)` seharusnya mengisi `shares` dengan bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak, sehingga jumlah bagian sama dengan total; fungsi mengembalikan -1 untuk 0 orang dan 0 jika tidak. Starter berisi versi bermasalah dan runner tes yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki fungsinya agar semua tes lulus. Lalu, untuk setiap baris masukan `total orang` (orang paling banyak 20), cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris runner harus tetap pertama.
    '''),
    CF(r'''
    #include <stdio.h>

    int split_bill(long total, int people, long *shares) {
        @TODO@
        for (int i = 0; i < people; i++) {
            shares[i] = total / people;
        }
        return 0;
    }

    static int run = 0, passed = 0;

    void check_split(long total, int people, const long *want, int want_status) {
        long got[20] = {0};
        int status = split_bill(total, people, got);
        int ok = status == want_status;
        for (int i = 0; ok && status == 0 && i < people; i++) {
            ok = got[i] == want[i];
        }
        run++;
        passed += ok;
    }

    int main(void) {
        check_split(100, 4, (long[]){25, 25, 25, 25}, 0);
        check_split(10, 3, (long[]){4, 3, 3}, 0);
        check_split(5, 0, NULL, -1);
        printf("tests %d/%d\n", passed, run);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    int split_bill(long total, int people, long *shares) {
        if (people <= 0) {
            return -1;
        }
        long base = total / people, extra = total % people;
        for (int i = 0; i < people; i++) {
            shares[i] = base + (i < extra ? 1 : 0);
        }
        return 0;
    }

    static int run = 0, passed = 0;

    void check_split(long total, int people, const long *want, int want_status) {
        long got[20] = {0};
        int status = split_bill(total, people, got);
        int ok = status == want_status;
        for (int i = 0; ok && status == 0 && i < people; i++) {
            ok = got[i] == want[i];
        }
        run++;
        passed += ok;
    }

    int main(void) {
        check_split(100, 4, (long[]){25, 25, 25, 25}, 0);
        check_split(10, 3, (long[]){4, 3, 3}, 0);
        check_split(5, 0, NULL, -1);
        printf("tests %d/%d\n", passed, run);

        long total;
        int people;
        while (scanf("%ld %d", &total, &people) == 2) {
            long shares[20];
            if (split_bill(total, people, shares) != 0) {
                printf("error: no people\n");
                continue;
            }
            for (int i = 0; i < people; i++) {
                printf("%ld%s", shares[i], i + 1 < people ? " " : "\n");
            }
        }
        return 0;
    }
    '''),
    [('100 3\n', 'tests 3/3\n34 33 33\n'), ('7 0\n9 9\n', 'tests 3/3\nerror: no people\n1 1 1 1 1 1 1 1 1\n'), ('2 5\n', 'tests 3/3\n1 1 0 0 0\n')],
    ('''
    **Theory.** The buggy version only divides, so 10 / 3 gives three shares of 3 and one rupiah disappears; with 0 people it divides by zero, which is undefined behaviour. The tests encode both rules: the shares add up to the total, and zero people is an error reported through the return value. Distributing the remainder to the first `total % people` people fixes the sum.

    **Practice.** Write the edge cases as tests before fixing; when the runner prints `tests 3/3`, the function matches the specification.
    ''', '''
    **Teori.** Versi yang bermasalah hanya membagi, sehingga 10 / 3 memberi tiga bagian bernilai 3 dan satu rupiah hilang; dengan 0 orang ia membagi dengan nol, yang merupakan undefined behaviour. Tes-tesnya mengodekan kedua aturan: jumlah bagian sama dengan total, dan nol orang adalah error yang dilaporkan lewat nilai kembalian. Membagikan sisa kepada `total % people` orang pertama memperbaiki jumlahnya.

    **Praktik.** Tulis kasus tepi sebagai tes sebelum memperbaiki; ketika runner mencetak `tests 3/3`, fungsinya sesuai spesifikasi.
    ''')),
  T(('Check macro', 'Macro pemeriksa'),
    ('''
    Write a macro `CHECK(name, got, want)` that prints `ok <name>` when the two `long long` values are equal, or `FAIL <name>: got <got>, want <want>`, and updates passed and failed counters. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it, use `CHECK`, and finish with `<passed> passed, <failed> failed`.
    ''', '''
    Tulis macro `CHECK(name, got, want)` yang mencetak `ok <nama>` ketika kedua nilai `long long` sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan memperbarui penghitung lulus dan gagal. Setiap baris masukan berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` dengan bilangan bulat (yang pertama boleh negatif). Evaluasi ekspresinya, pakai `CHECK`, dan akhiri dengan `<lulus> passed, <gagal> failed`.
    '''),
    CF(r'''
    #include <stdio.h>

    static int passed = 0, failed = 0;

    @TODO@

    int main(void) {
        char name[32];
        long long a, b, want;
        char op;
        while (scanf("%31s %lld%c%lld %lld", name, &a, &op, &b, &want) == 5) {
            printf("%s\n", name);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdio.h>

    static int passed = 0, failed = 0;

    #define CHECK(name, got, want)                                                                 \
        do {                                                                                       \
            long long g_ = (got), w_ = (want);                                                     \
            if (g_ == w_) {                                                                        \
                passed++;                                                                          \
                printf("ok %s\n", (name));                                                         \
            } else {                                                                               \
                failed++;                                                                          \
                printf("FAIL %s: got %lld, want %lld\n", (name), g_, w_);                          \
            }                                                                                      \
        } while (0)

    long long eval(long long a, char op, long long b) {
        switch (op) {
            case '+': return a + b;
            case '-': return a - b;
            default: return a * b;
        }
    }

    int main(void) {
        char name[32];
        long long a, b, want;
        char op;
        while (scanf("%31s %lld%c%lld %lld", name, &a, &op, &b, &want) == 5) {
            CHECK(name, eval(a, op, b), want);
        }
        printf("%d passed, %d failed\n", passed, failed);
        return 0;
    }
    '''),
    [('add 2+3 5\nmul 4*5 21\n', 'ok add\nFAIL mul: got 20, want 21\n1 passed, 1 failed\n'), ('neg -3+1 -2\nsub 10-15 -5\n', 'ok neg\nok sub\n2 passed, 0 failed\n'), ('big 100000*100000 10000000000\n', 'ok big\n1 passed, 0 failed\n')],
    ('''
    **Theory.** A test check compares, reports both values on failure and counts the result, which is what `assert_eq` in other languages does without stopping the program. Storing `got` and `want` in local variables evaluates each argument exactly once; `do { … } while (0)` makes the macro a single statement.

    **Practice.** `%lld%c%lld` reads `10-15` as 10, `-`, 15, and `-3+1` as -3, `+`, 1. `long long` holds 10¹⁰.
    ''', '''
    **Teori.** Pemeriksaan tes membandingkan, melaporkan kedua nilai saat gagal, dan menghitung hasilnya, persis seperti yang dilakukan `assert_eq` di bahasa lain tanpa menghentikan program. Menyimpan `got` dan `want` di variabel lokal mengevaluasi setiap argumen tepat sekali; `do { … } while (0)` menjadikan macro satu pernyataan.

    **Praktik.** `%lld%c%lld` membaca `10-15` sebagai 10, `-`, 15, dan `-3+1` sebagai -3, `+`, 1. `long long` menampung 10¹⁰.
    ''')),
])

exam(L, 'idioms', [
  Q(('Which is safer for building a string in a fixed buffer?', 'Mana yang lebih aman untuk menyusun string di buffer tetap?'),
    [('`sprintf(buf, …)`', '`sprintf(buf, …)`'), ('`snprintf(buf, sizeof buf, …)`', '`snprintf(buf, sizeof buf, …)`'), ('`strcpy`', '`strcpy`')], 1,
    ('It never writes past the buffer.', 'Ia tidak pernah menulis melewati buffer.')),
  Q(('What does `{[SIZE_LARGE] = 26000}` in an array initialiser do?', 'Apa yang dilakukan `{[SIZE_LARGE] = 26000}` di penginisialisasi array?'),
    [('Sets the element at index SIZE_LARGE', 'Mengatur elemen di indeks SIZE_LARGE'), ('Creates a map', 'Membuat map'), ('Nothing', 'Tidak ada')], 0,
    ('Designated array initialisers keep tables in step with enums.', 'Penginisialisasi array bertanda menjaga tabel tetap selaras dengan enum.')),
  Q(('Why use `const` on pointer parameters that are only read?', 'Mengapa memakai `const` pada parameter pointer yang hanya dibaca?'),
    [('It documents and enforces that the function will not modify the data', 'Mendokumentasikan dan menegakkan bahwa fungsi tidak akan mengubah datanya'), ('It is faster', 'Lebih cepat'), ('Required', 'Diwajibkan')], 0,
    ('Callers can pass read-only data safely.', 'Pemanggil bisa mengirim data hanya-baca dengan aman.')),
], [
  T(('Refactor to idioms', 'Refaktor ke idiom'),
    ('''
    The starter works but uses `int` for sizes, magic numbers and an unchecked `sprintf`. Rewrite `void summary(const long *nums, size_t n, char *out, size_t out_size)` idiomatically (`size_t` indexes, `const` input, `snprintf` with the buffer size). It writes `count=<n> sum=<s> max=<m> evens=<e>` where `max` is `-` when there are no numbers. Read lines until the end of input, keeping only lines that are clean integers (at most 100), and print the summary.
    ''', '''
    Starter-nya berjalan tetapi memakai `int` untuk ukuran, angka ajaib, dan `sprintf` tanpa pemeriksaan. Tulis ulang `void summary(const long *nums, size_t n, char *out, size_t out_size)` secara idiomatis (indeks `size_t`, input `const`, `snprintf` dengan ukuran buffer). Fungsi itu menulis `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berupa `-` ketika tidak ada angka. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat bersih (paling banyak 100), lalu cetak ringkasannya.
    '''),
    CF(r'''
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    void summary(long *nums, int n, char *out) {
        long sum = 0, max = -999999999;
        int evens = 0;
        for (int i = 0; i < n; i++) {
            sum = sum + nums[i];
            if (nums[i] > max) max = nums[i];
            if (nums[i] % 2 == 0) evens = evens + 1;
        }
        @TODO@
        if (n == 0) sprintf(out, "count=%d sum=%ld max=- evens=%d", n, sum, evens);
        else sprintf(out, "count=%d sum=%ld max=%ld evens=%d", n, sum, max, evens);
    }

    int main(void) {
        long nums[100];
        int n = 0;
        char line[64], out[128];
        while (fgets(line, 64, stdin) && n < 100) {
            char *end;
            long v = strtol(line, &end, 10);
            if (end != line && (*end == '\n' || *end == '\0')) nums[n++] = v;
        }
        summary(nums, n, out);
        printf("%s\n", out);
        return 0;
    }
    '''),
    CF(r'''
    #include <stdbool.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    enum { MAX_NUMS = 100 };

    void summary(const long *nums, size_t n, char *out, size_t out_size) {
        long sum = 0;
        size_t evens = 0;
        for (size_t i = 0; i < n; i++) {
            sum += nums[i];
            evens += nums[i] % 2 == 0;
        }
        char max_text[24] = "-";
        if (n > 0) {
            long max = nums[0];
            for (size_t i = 1; i < n; i++) {
                if (nums[i] > max) {
                    max = nums[i];
                }
            }
            snprintf(max_text, sizeof max_text, "%ld", max);
        }
        snprintf(out, out_size, "count=%zu sum=%ld max=%s evens=%zu", n, sum, max_text, evens);
    }

    static bool parse_long(const char *text, long *value) {
        char *end;
        *value = strtol(text, &end, 10);
        return end != text && (*end == '\n' || *end == '\0');
    }

    int main(void) {
        long nums[MAX_NUMS];
        size_t n = 0;
        char line[64], out[128];
        while (n < MAX_NUMS && fgets(line, sizeof line, stdin)) {
            long v;
            if (parse_long(line, &v)) {
                nums[n++] = v;
            }
        }
        summary(nums, n, out, sizeof out);
        printf("%s\n", out);
        return 0;
    }
    '''),
    [('4\nx\n-7\n10\n', 'count=3 sum=7 max=10 evens=2\n'), ('a\nb\n', 'count=0 sum=0 max=- evens=0\n'), ('-2000000000\n-4\n3.5\n', 'count=2 sum=-2000000004 max=-4 evens=2\n')],
    ('''
    **Theory.** The starter's `-999999999` sentinel is a magic number that breaks for smaller inputs such as -2 000 000 000; starting `max` from the first element has no such edge. `const long *` says the summary only reads, `size_t` matches array sizes, and `snprintf(out, out_size, …)` cannot overflow `out`. An `enum` names the array limit, and a small `parse_long` helper gives the validation a name.

    **Practice.** `evens += condition` adds 1 or 0; `-4 % 2` is 0 in C, so negative even numbers count.
    ''', '''
    **Teori.** Nilai penanda `-999999999` di starter adalah angka ajaib yang rusak untuk input yang lebih kecil seperti -2 000 000 000; memulai `max` dari elemen pertama tidak punya kasus tepi seperti itu. `const long *` menyatakan ringkasan hanya membaca, `size_t` cocok dengan ukuran array, dan `snprintf(out, out_size, …)` tidak bisa melewati batas `out`. `enum` menamai batas array, dan fungsi bantu kecil `parse_long` memberi nama pada validasinya.

    **Praktik.** `evens += kondisi` menambahkan 1 atau 0; `-4 % 2` bernilai 0 di C, jadi bilangan genap negatif ikut terhitung.
    ''')),
  T(('Orders with designated initialisers', 'Pesanan dengan designated initializer'),
    ('''
    Define `typedef struct { char item[32]; int qty; bool express; char note[64]; } Order;` and a function returning a default order (item `unknown`, qty 1). Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`; values have no spaces); missing keys keep the default, unknown keys and bad numbers are ignored. Print `<qty>x <item>`, followed by ` (express)` when express is `true`, then ` - <note>` when a note is present.
    ''', '''
    Definisikan `typedef struct { char item[32]; int qty; bool express; char note[64]; } Order;` dan fungsi yang mengembalikan pesanan bawaan (item `unknown`, qty 1). Setiap baris masukan berisi pasangan `kunci=nilai` yang dipisah spasi (`item`, `qty`, `express`, `note`; nilainya tanpa spasi); kunci yang tidak ada mempertahankan nilai bawaan, kunci yang tidak dikenal dan angka yang salah diabaikan. Cetak `<qty>x <item>`, diikuti ` (express)` ketika express bernilai `true`, lalu ` - <note>` ketika ada note.
    '''),
    CF(r'''
    #include <stdbool.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        char item[32];
        int qty;
        bool express;
        char note[64];
    } Order;

    @TODO@

    int main(void) {
        char line[256];
        while (fgets(line, sizeof line, stdin)) {
            printf("%s", line);
        }
        return 0;
    }
    '''),
    CF(r'''
    #include <stdbool.h>
    #include <stdio.h>
    #include <stdlib.h>
    #include <string.h>

    typedef struct {
        char item[32];
        int qty;
        bool express;
        char note[64];
    } Order;

    Order order_default(void) {
        return (Order){.item = "unknown", .qty = 1};
    }

    void apply(Order *o, const char *key, const char *value) {
        if (strcmp(key, "item") == 0) {
            snprintf(o->item, sizeof o->item, "%s", value);
        } else if (strcmp(key, "qty") == 0) {
            char *end;
            long q = strtol(value, &end, 10);
            if (end != value && *end == '\0') {
                o->qty = (int)q;
            }
        } else if (strcmp(key, "express") == 0) {
            o->express = strcmp(value, "true") == 0;
        } else if (strcmp(key, "note") == 0) {
            snprintf(o->note, sizeof o->note, "%s", value);
        }
    }

    int main(void) {
        char line[256];
        while (fgets(line, sizeof line, stdin)) {
            Order o = order_default();
            for (char *pair = strtok(line, " \n"); pair; pair = strtok(NULL, " \n")) {
                char *eq = strchr(pair, '=');
                if (eq == NULL) {
                    continue;
                }
                *eq = '\0';
                apply(&o, pair, eq + 1);
            }
            printf("%dx %s%s", o.qty, o.item, o.express ? " (express)" : "");
            if (o.note[0] != '\0') {
                printf(" - %s", o.note);
            }
            printf("\n");
        }
        return 0;
    }
    '''),
    [('item=tea qty=2\n', '2x tea\n'), ('item=cake express=true note=birthday\nqty=3\n', '1x cake (express) - birthday\n3x unknown\n'), ('color=red qty=x item=rice\nexpress=false\n', '1x rice\n1x unknown\n')],
    ('''
    **Theory.** A compound literal with designated initialisers, `(Order){.item = "unknown", .qty = 1}`, builds the default in one expression and zeroes every other field, so `express` is false and `note` is empty. Each line starts from a fresh default, and `apply` changes only what the line mentions. Writing into fixed arrays always goes through `snprintf` with the field's size.

    **Practice.** Splitting each pair by overwriting `=` with `'\\0'` turns one token into a key string and a value string without copying.
    ''', '''
    **Teori.** Compound literal dengan designated initializer, `(Order){.item = "unknown", .qty = 1}`, membangun nilai bawaan dalam satu ekspresi dan membuat field lainnya nol, sehingga `express` bernilai false dan `note` kosong. Setiap baris dimulai dari nilai bawaan yang baru, dan `apply` hanya mengubah yang disebut barisnya. Menulis ke array berukuran tetap selalu lewat `snprintf` dengan ukuran field-nya.

    **Praktik.** Memecah setiap pasangan dengan menimpa `=` dengan `'\\0'` mengubah satu token menjadi string kunci dan string nilai tanpa menyalin.
    ''')),
])
