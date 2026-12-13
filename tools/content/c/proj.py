import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('c', 'C', 'c',
  [('**`Task`** is a plain struct: fixed-size arrays for the title and tags, an index into `PRIORITIES`, and a `done` flag. `print_line` and `print_json` show it.',
    '**`Task`** adalah struct biasa: array berukuran tetap untuk judul dan tag, indeks ke `PRIORITIES`, dan flag `done`. `print_line` dan `print_json` menampilkannya.'),
   ('**`TaskList`** holds up to 100 tasks in an array, with `list_add`, `list_index` and `list_sorted`. These never print: they return an error message (or `NULL`) and send results out through pointers.',
    '**`TaskList`** menyimpan sampai 100 tugas dalam array, dengan `list_add`, `list_index`, dan `list_sorted`. Fungsi-fungsi ini tidak pernah mencetak: mengembalikan pesan error (atau `NULL`) dan mengirim hasil keluar lewat pointer.'),
   ('**`run()`** turns one command into output with an `if`/`else if` chain on `strcmp`. It is the only place that knows the command names.',
    '**`run()`** mengubah satu perintah menjadi output dengan rantai `if`/`else if` berdasarkan `strcmp`. Hanya di sinilah nama-nama perintah dikenal.'),
   ('**`main()`** reads lines with `fgets`, trims them, splits them into words with `strtok`, prints each command after `>` and turns a returned message into an `error:` line.',
    '**`main()`** membaca baris dengan `fgets`, memangkasnya, memecahnya menjadi kata dengan `strtok`, mencetak setiap perintah setelah `>`, dan mengubah pesan yang dikembalikan menjadi baris `error:`.')],
  [('`printf`, the block comment at the top', '`printf`, komentar blok di bagian atas'),
   ('the `enum` of limits and the `PRIORITIES`, `MARKS` and `HELP` tables', '`enum` berisi batas dan tabel `PRIORITIES`, `MARKS`, serta `HELP`'),
   ('the rounded percentage `(100 * done + total / 2) / total`, `\\|\\|` in `find`', 'persentase yang dibulatkan `(100 * done + total / 2) / total`, `\\|\\|` di `find`'),
   ('`snprintf` for building titles and messages, `strcmp`, `strstr`, `tolower`', '`snprintf` untuk menyusun judul dan pesan, `strcmp`, `strstr`, `tolower`'),
   ('`fgets` until `NULL` in `main()`', '`fgets` sampai `NULL` di `main()`'),
   ('the `else if` chain in `run()`, the ternaries in `print_line`', 'rantai `else if` di `run()`, ternary di `print_line`'),
   ('`for` loops over words, tags and tasks', 'loop `for` atas kata, tag, dan tugas'),
   ('small `static` helper functions such as `lower` and `has_tag`', 'fungsi bantu `static` kecil seperti `lower` dan `has_tag`'),
   ('the fixed array of tasks, `memmove` to remove one', 'array tugas berukuran tetap, `memmove` untuk menghapus satu'),
   ('`TagCount` records counted with a linear search', 'catatan `TagCount` yang dihitung dengan pencarian linear'),
   ('the `Task` and `TaskList` structs and designated initialisers', 'struct `Task` dan `TaskList` serta designated initializer'),
   ('`qsort` with the comparison functions `by_display_order` and `by_count_then_name`', '`qsort` dengan fungsi pembanding `by_display_order` dan `by_count_then_name`'),
   ('functions that return an error message or `NULL`, out-parameters like `Task **added`', 'fungsi yang mengembalikan pesan error atau `NULL`, out-parameter seperti `Task **added`'),
   ('`#include` of `<stdio.h>`, `<string.h>`, `<ctype.h>` and friends; `static` keeps helpers private', '`#include` untuk `<stdio.h>`, `<string.h>`, `<ctype.h>`, dan kawan-kawan; `static` menjaga fungsi bantu tetap privat'),
   ('hand-written JSON with escaping in `print_quoted`', 'JSON yang ditulis tangan dengan escaping di `print_quoted`'),
   ('`list_sorted` fills an array of pointers that `list`, `find` and `export` then filter', '`list_sorted` mengisi array pointer yang lalu disaring oleh `list`, `find`, dan `export`'),
   ('arrays of `Task *` point into the list without copying tasks', 'array `Task *` menunjuk ke dalam list tanpa menyalin tugas'),
   ('one thread: each command finishes before the next', 'satu thread: setiap perintah selesai sebelum berikutnya'),
   ('`TaskList` functions never print, so they are easy to test', 'fungsi `TaskList` tidak pernah mencetak, sehingga mudah diuji'),
   ('`const` tables, `size_t`, `snprintf` with the buffer size everywhere', 'tabel `const`, `size_t`, `snprintf` dengan ukuran buffer di mana-mana')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. Each word is checked in turn: a `#` followed by something is a tag, a `!` followed by a known priority sets it, and anything else is appended to the title with `snprintf`, which never overflows the fixed-size title.',
               '`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti sesuatu adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu ditambahkan ke judul dengan `snprintf`, yang tidak pernah melewati batas judul yang berukuran tetap.'),
        code=('''
        #include <stdio.h>
        #include <string.h>

        static const char *const PRIORITIES[] = {"high", "normal", "low"};

        void split_add(char **words, int n) {
            char title[128] = "";
            const char *priority = "normal";
            printf("tags:");
            for (int i = 0; i < n; i++) {
                const char *w = words[i];
                int known = 0;
                for (int p = 0; p < 3; p++) {
                    known |= w[0] == '!' && strcmp(w + 1, PRIORITIES[p]) == 0;
                }
                if (w[0] == '#' && w[1] != '\\0') {
                    printf(" %s", w + 1);
                } else if (known) {
                    priority = w + 1;
                } else {
                    size_t used = strlen(title);
                    snprintf(title + used, sizeof title - used, "%s%s", used ? " " : "", w);
                }
            }
            printf(" | title: \\"%s\\" | priority: %s\\n", title, priority);
        }

        int main(void) {
            char *a[] = {"Buy", "rice", "#home", "!high"};
            char *b[] = {"Pay", "100!", "bill", "#"};
            split_add(a, 4);
            split_add(b, 4);
            return 0;
        }
        ''', '''
        #include <stdio.h>
        #include <string.h>

        static const char *const PRIORITAS[] = {"high", "normal", "low"};

        void pisah_add(char **kata, int n) {
            char judul[128] = "";
            const char *prioritas = "normal";
            printf("tag:");
            for (int i = 0; i < n; i++) {
                const char *k = kata[i];
                int dikenal = 0;
                for (int p = 0; p < 3; p++) {
                    dikenal |= k[0] == '!' && strcmp(k + 1, PRIORITAS[p]) == 0;
                }
                if (k[0] == '#' && k[1] != '\\0') {
                    printf(" %s", k + 1);
                } else if (dikenal) {
                    prioritas = k + 1;
                } else {
                    size_t terpakai = strlen(judul);
                    snprintf(judul + terpakai, sizeof judul - terpakai, "%s%s", terpakai ? " " : "", k);
                }
            }
            printf(" | judul: \\"%s\\" | prioritas: %s\\n", judul, prioritas);
        }

        int main(void) {
            char *a[] = {"Beli", "beras", "#rumah", "!high"};
            char *b[] = {"Bayar", "100!", "tagihan", "#"};
            pisah_add(a, 4);
            pisah_add(b, 4);
            return 0;
        }
        '''),
        after=('The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. `snprintf(title + used, sizeof title - used, …)` appends at the current end and passes the space that is left.',
               'Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. `snprintf(judul + terpakai, sizeof judul - terpakai, …)` menambahkan di akhir saat ini dan memberikan sisa ruang yang ada.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. `qsort` takes a comparison function that decides the order of two tasks: each rule only matters when the earlier ones tie.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `qsort` menerima fungsi pembanding yang memutuskan urutan dua tugas: setiap aturan baru berpengaruh ketika aturan sebelumnya seri.'),
        code=('''
        #include <stdio.h>
        #include <stdlib.h>

        typedef struct {
            int id, done, priority; /* priority: 0 high, 1 normal, 2 low */
        } T;

        int by_display_order(const void *a, const void *b) {
            const T *x = a, *y = b;
            if (x->done != y->done) return x->done - y->done;
            if (x->priority != y->priority) return x->priority - y->priority;
            return x->id - y->id;
        }

        int main(void) {
            T tasks[] = {{1, 1, 0}, {2, 0, 1}, {4, 0, 2}, {5, 0, 0}};
            qsort(tasks, 4, sizeof tasks[0], by_display_order);
            for (int i = 0; i < 4; i++) {
                printf("%d ", tasks[i].id);
            }
            printf("\\n");
            return 0;
        }
        ''', '''
        #include <stdio.h>
        #include <stdlib.h>

        typedef struct {
            int id, selesai, prioritas; /* prioritas: 0 high, 1 normal, 2 low */
        } T;

        int urutan_tampil(const void *a, const void *b) {
            const T *x = a, *y = b;
            if (x->selesai != y->selesai) return x->selesai - y->selesai;
            if (x->prioritas != y->prioritas) return x->prioritas - y->prioritas;
            return x->id - y->id;
        }

        int main(void) {
            T tugas[] = {{1, 1, 0}, {2, 0, 1}, {4, 0, 2}, {5, 0, 0}};
            qsort(tugas, 4, sizeof tugas[0], urutan_tampil);
            for (int i = 0; i < 4; i++) {
                printf("%d ", tugas[i].id);
            }
            printf("\\n");
            return 0;
        }
        '''))],
  [('Add a `rename <id> <new title>` command. Reuse `list_index`, and build the new title with `snprintf` the same way `list_add` does.',
    'Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `list_index`, dan susun judul barunya dengan `snprintf` seperti yang dilakukan `list_add`.'),
   ('Replace the fixed array of 100 tasks with a heap array that grows with `realloc` (lesson 9), and free it at the end.',
    'Ganti array tetap berisi 100 tugas dengan array heap yang bertambah lewat `realloc` (pelajaran 9), lalu bebaskan di akhir.'),
   ('Save the tasks to `tasks.txt` after each change, one task per line, and load them at start; treat a missing file as an empty list (lesson 15).',
    'Simpan tugas ke `tasks.txt` setelah setiap perubahan, satu tugas per baris, lalu muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).'),
   ('Move the task list into `tasks.h` and `tasks.c`, keep the helpers `static`, and write a test file with a `CHECK` macro for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan daftar tugas ke `tasks.h` dan `tasks.c`, jaga fungsi bantu tetap `static`, lalu tulis file tes dengan macro `CHECK` untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
