import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'c'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('C has no exceptions: return codes, out-parameters, errno and strerror, checking every call, cleaning up with a single exit path, and assert for bugs.',
   'C tidak punya exception: kode kembalian, out-parameter, errno dan strerror, memeriksa setiap pemanggilan, membersihkan dengan satu jalur keluar, dan assert untuk bug.'),
  30, [
  M('''
  ## Errors are return values

  C has no exceptions. A function that can fail says so through its return value, and the caller checks it right away. Common conventions:

  - Return `0` for success and a non-zero error code for failure, and pass results out through pointer parameters.
  - Return a pointer, with `NULL` meaning failure (`malloc`, `fopen`, `strchr`).
  - Return a count, with a smaller count meaning trouble (`scanf`, `fread`).

  Ignoring a return value is the most common source of C bugs.
  ''', '''
  ## Error adalah nilai kembalian

  C tidak punya exception. Fungsi yang bisa gagal menyatakannya lewat nilai kembalian, dan pemanggil langsung memeriksanya. Konvensi yang umum:

  - Kembalikan `0` untuk berhasil dan kode error bukan nol untuk gagal, lalu kirim hasil keluar lewat parameter pointer.
  - Kembalikan pointer, dengan `NULL` berarti gagal (`malloc`, `fopen`, `strchr`).
  - Kembalikan jumlah, dengan jumlah yang lebih kecil berarti ada masalah (`scanf`, `fread`).

  Mengabaikan nilai kembalian adalah sumber bug C yang paling umum.
  '''),
  D('exception-flow'),
  R(CF(r'''
  #include <errno.h>
  #include <limits.h>
  #include <stdio.h>
  #include <stdlib.h>

  typedef enum { OK = 0, ERR_EMPTY, ERR_NOT_NUMBER, ERR_RANGE } ParseError;

  const char *error_text(ParseError e) {
      switch (e) {
          case OK: return "ok";
          case ERR_EMPTY: return "empty input";
          case ERR_NOT_NUMBER: return "not a number";
          case ERR_RANGE: return "age out of range";
      }
      return "unknown error";
  }

  ParseError parse_age(const char *text, int *out) {
      if (text[0] == '\0') {
          return ERR_EMPTY;
      }
      char *end;
      errno = 0;
      long n = strtol(text, &end, 10);
      if (*end != '\0') {
          return ERR_NOT_NUMBER;
      }
      if (errno == ERANGE || n < 0 || n > 150) {
          return ERR_RANGE;
      }
      *out = (int)n;
      return OK;
  }

  int main(void) {
      const char *inputs[] = {"42", "abc", "200", "", "99999999999999999999"};
      for (int i = 0; i < 5; i++) {
          int age;
          ParseError e = parse_age(inputs[i], &age);
          if (e == OK) {
              printf("\"%s\": age %d\n", inputs[i], age);
          } else {
              printf("\"%s\": error %d, %s\n", inputs[i], e, error_text(e));
          }
      }
      return 0;
  }
  ''')),
  M('''
  The result goes out through `int *out`, and the return value is reserved for the error. An `enum` gives each error a name and `error_text` turns it into a message, the C version of an exception class with a message.

  ## errno and strerror

  Many library functions report the reason for a failure in the global variable `errno` (from `<errno.h>`); `strerror(errno)` turns it into a readable message and `perror("context")` prints one to stderr. Only read `errno` right after a call that reported failure, since successful calls may leave old values in it.
  ''', '''
  Hasilnya keluar lewat `int *out`, dan nilai kembalian disisihkan untuk error. `enum` memberi setiap error sebuah nama dan `error_text` mengubahnya menjadi pesan, versi C dari class exception yang membawa pesan.

  ## errno dan strerror

  Banyak fungsi pustaka melaporkan alasan kegagalan di variabel global `errno` (dari `<errno.h>`); `strerror(errno)` mengubahnya menjadi pesan yang mudah dibaca dan `perror("konteks")` mencetak pesan itu ke stderr. Baca `errno` hanya tepat setelah pemanggilan yang melaporkan kegagalan, karena pemanggilan yang berhasil bisa meninggalkan nilai lama di dalamnya.
  '''),
  R(CF(r'''
  #include <errno.h>
  #include <stdio.h>
  #include <string.h>

  int main(void) {
      FILE *f = fopen("settings.ini", "r");
      if (f == NULL) {
          printf("could not open settings.ini: %s (errno %d)\n", strerror(errno), errno);
          printf("using defaults\n");
      } else {
          fclose(f);
      }
      return 0;
  }
  ''')),
  M('''
  ## Cleaning up on every path

  When a function acquires several resources (memory, files) and any step can fail, each failure must release what was already acquired. The idiomatic C pattern is a single cleanup section at the end, reached with `goto`: every failure jumps there, and the cleanup frees whatever is not `NULL`. It avoids repeating the cleanup code in every branch.
  ''', '''
  ## Membersihkan di setiap jalur

  Ketika sebuah fungsi memperoleh beberapa sumber daya (memori, file) dan setiap langkah bisa gagal, setiap kegagalan harus melepaskan apa yang sudah diperoleh. Pola C yang idiomatis adalah satu bagian pembersihan di akhir, dicapai dengan `goto`: setiap kegagalan melompat ke sana, dan pembersihan membebaskan apa pun yang bukan `NULL`. Pola ini menghindari pengulangan kode pembersihan di setiap cabang.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <stdlib.h>
  #include <string.h>

  // copies text into two new buffers; returns 0 on success, -1 on failure
  int make_pair(const char *text, char **upper_out, char **reversed_out) {
      int status = -1;
      size_t n = strlen(text);
      char *upper = NULL, *reversed = NULL;

      upper = malloc(n + 1);
      if (upper == NULL) {
          goto cleanup;
      }
      reversed = malloc(n + 1);
      if (reversed == NULL) {
          goto cleanup;
      }
      for (size_t i = 0; i < n; i++) {
          upper[i] = (text[i] >= 'a' && text[i] <= 'z') ? text[i] - 32 : text[i];
          reversed[i] = text[n - 1 - i];
      }
      upper[n] = reversed[n] = '\0';
      *upper_out = upper;
      *reversed_out = reversed;
      upper = reversed = NULL; // ownership passed to the caller
      status = 0;

  cleanup:
      free(upper); // free(NULL) does nothing
      free(reversed);
      return status;
  }

  int main(void) {
      char *up, *rev;
      if (make_pair("nasi goreng", &up, &rev) == 0) {
          printf("%s / %s\n", up, rev);
          free(up);
          free(rev);
      }
      return 0;
  }
  ''')),
  M('''
  `free(NULL)` is defined to do nothing, which keeps the cleanup block simple. Setting the local pointers to `NULL` after handing them to the caller stops the cleanup from freeing memory the caller now owns.

  ## assert for bugs

  `assert(condition)` from `<assert.h>` stops the program with a message when the condition is false. Use it for things that can only be false if the program itself is wrong (a broken invariant), never for bad user input or a missing file. Building with `-DNDEBUG` removes all asserts, so never put necessary work inside one.
  ''', '''
  `free(NULL)` didefinisikan untuk tidak melakukan apa pun, yang membuat blok pembersihan tetap sederhana. Mengatur pointer lokal menjadi `NULL` setelah menyerahkannya ke pemanggil mencegah pembersihan membebaskan memori yang kini dimiliki pemanggil.

  ## assert untuk bug

  `assert(kondisi)` dari `<assert.h>` menghentikan program dengan pesan ketika kondisinya salah. Pakai untuk hal yang hanya bisa salah jika programnya sendiri keliru (invarian yang rusak), jangan untuk input pengguna yang salah atau file yang tidak ada. Membangun dengan `-DNDEBUG` menghapus semua assert, jadi jangan pernah menaruh pekerjaan penting di dalamnya.
  '''),
], [
  Q(('How does a C function usually report failure?', 'Bagaimana fungsi C biasanya melaporkan kegagalan?'),
    [('By throwing an exception', 'Dengan melempar exception'), ('Through its return value, such as -1, non-zero or NULL', 'Lewat nilai kembaliannya, seperti -1, bukan nol, atau NULL'), ('By printing', 'Dengan mencetak')], 1,
    ('The caller must check it.', 'Pemanggil harus memeriksanya.')),
  Q(('When is `errno` meaningful?', 'Kapan `errno` bermakna?'),
    [('Always', 'Selalu'), ('Right after a call that reported failure', 'Tepat setelah pemanggilan yang melaporkan kegagalan'), ('Only at program start', 'Hanya saat program mulai')], 1,
    ('Successful calls may leave stale values.', 'Pemanggilan yang berhasil bisa meninggalkan nilai lama.')),
  Q(('Why use `goto cleanup` in C?', 'Mengapa memakai `goto cleanup` di C?'),
    [('To release resources in one place on every failure path', 'Untuk melepas sumber daya di satu tempat pada setiap jalur kegagalan'), ('It is faster', 'Lebih cepat'), ('To loop', 'Untuk mengulang')], 0,
    ('One exit path, no duplicated cleanup.', 'Satu jalur keluar, tanpa pembersihan yang berulang.')),
  Q(('Should `assert` check user input?', 'Apakah `assert` sebaiknya memeriksa input pengguna?'),
    [('Yes', 'Ya'), ('No, asserts are for bugs and can be compiled out', 'Tidak, assert untuk bug dan bisa dihapus saat kompilasi'), ('Only numbers', 'Hanya angka')], 1,
    ('NDEBUG removes them.', 'NDEBUG menghapusnya.')),
])

lesson(L, 'modules', ('Modules and packages', 'Modul dan paket'),
  ('Splitting a program into .c and .h files, declarations versus definitions, include guards, static for private functions, extern globals, the preprocessor, and building with make.',
   'Memecah program menjadi file .c dan .h, deklarasi versus definisi, include guard, static untuk fungsi privat, global extern, preprocessor, dan membangun dengan make.'),
  25, [
  M('''
  ## Header and source files

  A C module is a pair of files. The **header** (`money.h`) holds declarations: prototypes, type definitions and constants that other files need. The **source file** (`money.c`) holds the definitions. Other files `#include "money.h"` (quotes for your own headers, angle brackets for system ones), and the compiler compiles each `.c` separately before the **linker** joins them into one program.
  ''', '''
  ## File header dan source

  Modul C adalah sepasang file. **Header** (`money.h`) berisi deklarasi: prototipe, definisi tipe, dan konstanta yang dibutuhkan file lain. **File source** (`money.c`) berisi definisinya. File lain melakukan `#include "money.h"` (tanda kutip untuk header milikmu, kurung siku untuk header sistem), dan compiler mengompilasi setiap `.c` secara terpisah sebelum **linker** menggabungkannya menjadi satu program.
  '''),
  S('''
  // money.h
  #ifndef MONEY_H   // include guard: the body is read only once
  #define MONEY_H

  #include <stddef.h>

  void rupiah(long amount, char *out, size_t size);

  #endif

  // money.c
  #include "money.h"
  #include <stdio.h>

  static void group(char *s) { … }  // static: invisible outside money.c

  void rupiah(long amount, char *out, size_t size) { … }

  // main.c
  #include "money.h"
  int main(void) { … rupiah(1250000, buf, sizeof buf); … }
  '''),
  S('''
  $ cc -Wall -c money.c          # -> money.o
  $ cc -Wall -c main.c           # -> main.o
  $ cc money.o main.o -o shop    # link
  ''', 'text'),
  M('''
  **Include guards** (`#ifndef` / `#define` / `#endif`, or `#pragma once`) stop a header from being pasted twice when several files include it. A `static` function or global is private to its `.c` file, which is C's only form of encapsulation; anything without `static` is visible to the whole program, so name public functions with a prefix such as `money_`.

  ## One file, same ideas

  The runner on this page compiles a single `main.c`, so the example keeps the module's parts in one file but marks what would be public and private.
  ''', '''
  **Include guard** (`#ifndef` / `#define` / `#endif`, atau `#pragma once`) mencegah sebuah header tertempel dua kali ketika beberapa file meng-include-nya. Fungsi atau global yang `static` bersifat privat bagi file `.c`-nya, satu-satunya bentuk enkapsulasi di C; apa pun tanpa `static` terlihat oleh seluruh program, jadi beri fungsi publik awalan seperti `money_`.

  ## Satu file, gagasan yang sama

  Runner di halaman ini mengompilasi satu `main.c`, jadi contohnya menyimpan bagian-bagian modul dalam satu file tetapi menandai mana yang akan publik dan mana yang privat.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <string.h>

  /* ---- money module: public API ---- */
  void money_rupiah(long amount, char *out, size_t size);

  /* ---- money module: private parts ---- */
  static const char SEPARATOR = '.';

  static void insert_separators(const char *digits, char *out, size_t size) {
      size_t len = strlen(digits), j = 0;
      for (size_t i = 0; i < len && j + 1 < size; i++) {
          if (i > 0 && (len - i) % 3 == 0 && j + 2 < size) {
              out[j++] = SEPARATOR;
          }
          out[j++] = digits[i];
      }
      out[j] = '\0';
  }

  void money_rupiah(long amount, char *out, size_t size) {
      char digits[24], grouped[32];
      snprintf(digits, sizeof digits, "%ld", amount < 0 ? -amount : amount);
      insert_separators(digits, grouped, sizeof grouped);
      snprintf(out, size, "%sRp%s", amount < 0 ? "-" : "", grouped);
  }

  /* ---- main.c ---- */
  int main(void) {
      long amounts[] = {0, 999, 1000, 1250000, -38500};
      char buf[32];
      for (int i = 0; i < 5; i++) {
          money_rupiah(amounts[i], buf, sizeof buf);
          printf("%s\n", buf);
      }
      return 0;
  }
  ''')),
  M('''
  ## The preprocessor

  Lines starting with `#` are handled before compiling. `#include` pastes a file, `#define` creates a macro, and `#if` / `#ifdef` include code conditionally, for example per operating system or for debug builds. Macros are text replacement, so wrap parameters and the whole body in parentheses, and prefer `static inline` functions when a function will do.
  ''', '''
  ## Preprocessor

  Baris yang diawali `#` ditangani sebelum kompilasi. `#include` menempelkan sebuah file, `#define` membuat macro, dan `#if` / `#ifdef` menyertakan kode secara bersyarat, misalnya per sistem operasi atau untuk build debug. Macro adalah penggantian teks, jadi bungkus parameter dan seluruh badannya dengan kurung, dan utamakan fungsi `static inline` bila fungsi sudah cukup.
  '''),
  R(CF(r'''
  #include <stdio.h>

  #define SQUARE_BAD(x) x * x
  #define SQUARE(x) ((x) * (x))
  #define DEBUG 1

  static inline int square(int x) {
      return x * x;
  }

  int main(void) {
      printf("%d %d %d\n", SQUARE_BAD(2 + 3), SQUARE(2 + 3), square(2 + 3));
  #if DEBUG
      printf("debug output is on\n");
  #endif
  #ifdef __wasm__
      printf("compiled for WebAssembly\n");
  #else
      printf("compiled for a native CPU\n");
  #endif
      printf("this is line %d of %s\n", __LINE__, __FILE__);
      return 0;
  }
  ''')),
  M('''
  `SQUARE_BAD(2 + 3)` expands to `2 + 3 * 2 + 3`, which is 11. Predefined macros such as `__LINE__`, `__FILE__` and `__wasm__` let code report where it is or adapt to the platform. Larger projects use a build tool (`make`, CMake or Meson) to compile only the files that changed.
  ''', '''
  `SQUARE_BAD(2 + 3)` diperluas menjadi `2 + 3 * 2 + 3`, yang bernilai 11. Macro bawaan seperti `__LINE__`, `__FILE__`, dan `__wasm__` membuat kode bisa melaporkan posisinya atau menyesuaikan diri dengan platform. Proyek yang lebih besar memakai alat build (`make`, CMake, atau Meson) agar hanya mengompilasi file yang berubah.
  '''),
], [
  Q(('What goes in a header file?', 'Apa isi file header?'),
    [('Declarations other files need', 'Deklarasi yang dibutuhkan file lain'), ('All function bodies', 'Semua badan fungsi'), ('main', 'main')], 0,
    ('Definitions live in the .c file.', 'Definisi berada di file .c.')),
  Q(('What does `static` on a top-level function do?', 'Apa yang dilakukan `static` pada fungsi tingkat atas?'),
    [('Makes it private to its .c file', 'Menjadikannya privat bagi file .c-nya'), ('Makes it faster', 'Membuatnya lebih cepat'), ('Keeps values between calls', 'Mempertahankan nilai di antara pemanggilan')], 0,
    ('Inside a function, static means something else.', 'Di dalam fungsi, static berarti hal lain.')),
  Q(('Why do headers need include guards?', 'Mengapa header butuh include guard?'),
    [('To stop the same header being pasted twice', 'Agar header yang sama tidak tertempel dua kali'), ('For security', 'Demi keamanan'), ('To speed up linking', 'Untuk mempercepat linking')], 0,
    ('Duplicate type definitions are errors.', 'Definisi tipe ganda adalah error.')),
  Q(('What is `SQUARE_BAD(2 + 3)` with `#define SQUARE_BAD(x) x * x`?', 'Berapa `SQUARE_BAD(2 + 3)` dengan `#define SQUARE_BAD(x) x * x`?'),
    [('25', '25'), ('11', '11'), ('10', '10')], 1,
    ('Macros replace text, not values.', 'Macro mengganti teks, bukan nilai.')),
])

lesson(L, 'files', ('Files and data formats', 'File dan format data'),
  ('Opening files with fopen and its modes, writing with fprintf and fputs, reading lines with fgets, checking errors, binary files with fwrite and fread, and parsing CSV lines.',
   'Membuka file dengan fopen dan mode-modenya, menulis dengan fprintf dan fputs, membaca baris dengan fgets, memeriksa error, file biner dengan fwrite dan fread, serta mem-parse baris CSV.'),
  25, [
  M('''
  ## Opening, writing and reading

  `fopen(path, mode)` returns a `FILE *`, or `NULL` with `errno` set when it fails. Modes: `"r"` read, `"w"` write (creates or empties the file), `"a"` append, and a `b` suffix for binary on systems that care. The same functions you use on the console work on files: `fprintf`, `fputs`, `fgets`, `fscanf`. Always `fclose` the file, which also flushes what is still buffered.
  ''', '''
  ## Membuka, menulis, dan membaca

  `fopen(path, mode)` mengembalikan `FILE *`, atau `NULL` dengan `errno` terisi ketika gagal. Mode: `"r"` baca, `"w"` tulis (membuat atau mengosongkan file), `"a"` tambah di akhir, dan akhiran `b` untuk biner di sistem yang memedulikannya. Fungsi yang kamu pakai di konsol juga bekerja pada file: `fprintf`, `fputs`, `fgets`, `fscanf`. Selalu `fclose` file-nya, yang juga mengirim isi buffer yang belum tertulis.
  '''),
  R(CF(r'''
  #include <errno.h>
  #include <stdio.h>
  #include <string.h>

  int main(void) {
      FILE *f = fopen("notes.txt", "w");
      if (f == NULL) {
          perror("notes.txt");
          return 1;
      }
      fprintf(f, "buy rice\n");
      fputs("call Budi\n", f);
      fclose(f);

      f = fopen("notes.txt", "a");
      fprintf(f, "pay %s bill\n", "electricity");
      fclose(f);

      f = fopen("notes.txt", "r");
      char line[100];
      int n = 0;
      while (fgets(line, sizeof line, f) != NULL) {
          printf("%d: %s", ++n, line);
      }
      fclose(f);

      if (fopen("missing.txt", "r") == NULL) {
          printf("missing.txt: %s\n", strerror(errno));
      }
      remove("notes.txt");
      return 0;
  }
  ''')),
  M('''
  `fgets` keeps the newline, which is why `printf("%s", line)` needs no `\\n`. `remove` deletes a file and returns 0 on success.

  ## Binary files

  Text files store numbers as digits. Binary files store the raw bytes of values with `fwrite(ptr, size, count, f)` and read them back with `fread`; both return how many items they actually transferred. Binary files are compact and fast but depend on the machine's byte order and type sizes, so use them for caches, not for exchanging data.
  ''', '''
  `fgets` menyimpan karakter baris baru, itulah sebabnya `printf("%s", line)` tidak butuh `\\n`. `remove` menghapus file dan mengembalikan 0 jika berhasil.

  ## File biner

  File teks menyimpan angka sebagai digit. File biner menyimpan byte mentah dari nilai dengan `fwrite(ptr, size, count, f)` dan membacanya kembali dengan `fread`; keduanya mengembalikan berapa item yang benar-benar dipindahkan. File biner ringkas dan cepat tetapi bergantung pada urutan byte dan ukuran tipe di mesin itu, jadi pakai untuk cache, bukan untuk bertukar data.
  '''),
  R(CF(r'''
  #include <stdio.h>

  typedef struct {
      int id;
      double price;
  } Item;

  int main(void) {
      Item items[3] = {{1, 5000}, {2, 18000.5}, {3, 12500}};
      FILE *f = fopen("items.bin", "wb");
      size_t written = fwrite(items, sizeof items[0], 3, f);
      fclose(f);

      Item loaded[10];
      f = fopen("items.bin", "rb");
      size_t count = fread(loaded, sizeof loaded[0], 10, f);
      fseek(f, 0, SEEK_END);
      long bytes = ftell(f);
      fclose(f);

      printf("wrote %zu, read %zu items, file has %ld bytes\n", written, count, bytes);
      for (size_t i = 0; i < count; i++) {
          printf("#%d %.1f\n", loaded[i].id, loaded[i].price);
      }
      remove("items.bin");
      return 0;
  }
  ''')),
  M('''
  `fread` asked for 10 items and returned 3, the number actually in the file. `fseek` and `ftell` move to a position and report it, here the end of the file, which gives its size.

  ## Parsing CSV

  For simple comma-separated data, read each line with `fgets`, then split it. `strtok` is tempting but skips empty fields and changes global state; `strchr` or `sscanf` with a scan set like `%31[^,]` (read up to 31 characters that are not commas) is more predictable. Real CSV with quoted fields needs a proper parser.
  ''', '''
  `fread` meminta 10 item dan mengembalikan 3, jumlah yang benar-benar ada di file. `fseek` dan `ftell` berpindah ke sebuah posisi dan melaporkannya, di sini akhir file, yang memberi ukurannya.

  ## Mem-parse CSV

  Untuk data sederhana yang dipisah koma, baca setiap baris dengan `fgets`, lalu pecah. `strtok` memang menggoda tetapi melewati field kosong dan mengubah state global; `strchr` atau `sscanf` dengan scan set seperti `%31[^,]` (baca sampai 31 karakter yang bukan koma) lebih bisa ditebak. CSV sungguhan dengan field bertanda kutip butuh parser yang layak.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      FILE *f = fopen("sales.csv", "w");
      fputs("item,qty,price\ntea,2,5000\ncake,1,18000\nbroken line\nrice,3,12000\n", f);
      fclose(f);

      f = fopen("sales.csv", "r");
      char line[128], item[32];
      int qty, line_no = 0;
      long price, total = 0;
      while (fgets(line, sizeof line, f)) {
          line_no++;
          if (line_no == 1) {
              continue; // header
          }
          if (sscanf(line, "%31[^,],%d,%ld", item, &qty, &price) != 3) {
              printf("line %d skipped\n", line_no);
              continue;
          }
          printf("%-5s %2d x %6ld\n", item, qty, price);
          total += qty * price;
      }
      fclose(f);
      remove("sales.csv");
      printf("total %ld\n", total);
      return 0;
  }
  ''')),
], [
  Q(('What does `fopen` return when the file cannot be opened?', 'Apa yang dikembalikan `fopen` ketika file tidak bisa dibuka?'),
    [('An empty FILE', 'FILE kosong'), ('`NULL`, with errno set', '`NULL`, dengan errno terisi'), ('-1', '-1')], 1,
    ('Check it before using the file.', 'Periksa sebelum memakai file-nya.')),
  Q(('What does mode `"w"` do to an existing file?', 'Apa yang dilakukan mode `"w"` pada file yang sudah ada?'),
    [('Appends to it', 'Menambahkan di akhir'), ('Empties it first', 'Mengosongkannya dulu'), ('Fails', 'Gagal')], 1,
    ('Use "a" to keep the contents.', 'Pakai "a" untuk mempertahankan isinya.')),
  Q(('What does `fread(buf, size, 10, f)` return when only 3 items remain?', 'Apa yang dikembalikan `fread(buf, size, 10, f)` ketika hanya tersisa 3 item?'),
    [('10', '10'), ('3', '3'), ('-1', '-1')], 1,
    ('It reports what it actually read.', 'Ia melaporkan apa yang benar-benar dibacanya.')),
  Q(('What does `%31[^,]` read in sscanf?', 'Apa yang dibaca `%31[^,]` di sscanf?'),
    [('Up to 31 characters that are not commas', 'Sampai 31 karakter yang bukan koma'), ('31 commas', '31 koma'), ('A number', 'Sebuah angka')], 0,
    ('A scan set with a width limit.', 'Scan set dengan batas lebar.')),
])

lesson(L, 'functional', ('Functional programming', 'Pemrograman fungsional'),
  ('Passing functions as arguments, writing map, filter and reduce over arrays, callbacks with a context pointer instead of closures, and composing small functions.',
   'Mengirim fungsi sebagai argumen, menulis map, filter, dan reduce atas array, callback dengan pointer konteks sebagai pengganti closure, dan menyusun fungsi-fungsi kecil.'),
  25, [
  M('''
  ## Functions as values

  C functions are not closures, but function pointers still let you pass behaviour as an argument. With them you can write the classic higher-order helpers yourself: **map** applies a function to every element, **filter** keeps the elements a predicate accepts, and **reduce** folds them into one value. Each step does one thing and can be tested alone.
  ''', '''
  ## Fungsi sebagai nilai

  Fungsi C bukan closure, tetapi pointer fungsi tetap memungkinkanmu mengirim perilaku sebagai argumen. Dengannya kamu bisa menulis sendiri fungsi bantu tingkat tinggi yang klasik: **map** menerapkan fungsi ke setiap elemen, **filter** mempertahankan elemen yang diterima predikat, dan **reduce** melipat semuanya menjadi satu nilai. Setiap langkah melakukan satu hal dan bisa diuji sendiri.
  '''),
  D('pipeline'),
  R(CF(r'''
  #include <stdbool.h>
  #include <stdio.h>

  void map(const int *in, int *out, size_t n, int (*f)(int)) {
      for (size_t i = 0; i < n; i++) {
          out[i] = f(in[i]);
      }
  }

  size_t filter(const int *in, int *out, size_t n, bool (*keep)(int)) {
      size_t k = 0;
      for (size_t i = 0; i < n; i++) {
          if (keep(in[i])) {
              out[k++] = in[i];
          }
      }
      return k;
  }

  long reduce(const int *in, size_t n, long start, long (*f)(long, int)) {
      long acc = start;
      for (size_t i = 0; i < n; i++) {
          acc = f(acc, in[i]);
      }
      return acc;
  }

  int square(int x) {
      return x * x;
  }
  bool is_even(int x) {
      return x % 2 == 0;
  }
  long sum(long acc, int x) {
      return acc + x;
  }

  void print(const char *label, const int *a, size_t n) {
      printf("%s:", label);
      for (size_t i = 0; i < n; i++) {
          printf(" %d", a[i]);
      }
      printf("\n");
  }

  int main(void) {
      int nums[] = {1, 2, 3, 4, 5, 6};
      int squares[6], evens[6];
      map(nums, squares, 6, square);
      size_t k = filter(squares, evens, 6, is_even);
      print("squares", squares, 6);
      print("even squares", evens, k);
      printf("sum %ld\n", reduce(evens, k, 0, sum));
      return 0;
  }
  ''')),
  M('''
  The caller owns the output arrays and `filter` returns how many it filled, so no memory is allocated behind the caller's back.

  ## Callbacks with context

  A closure captures variables from where it was written. C callbacks cannot, so libraries pass an extra `void *context` (often called `user_data`) to every call; the callback casts it back to the type it expects. This is how you get "add 7 to everything" or "keep values above a threshold" without global variables.
  ''', '''
  Pemanggil memiliki array output dan `filter` mengembalikan berapa elemen yang diisinya, sehingga tidak ada memori yang dialokasikan diam-diam di belakang pemanggil.

  ## Callback dengan konteks

  Closure menangkap variabel dari tempat ia ditulis. Callback C tidak bisa, jadi pustaka mengirim `void *context` tambahan (sering disebut `user_data`) ke setiap pemanggilan; callback meng-cast-nya kembali ke tipe yang diharapkannya. Dengan cara ini kamu bisa "menambah 7 ke semuanya" atau "mempertahankan nilai di atas ambang" tanpa variabel global.
  '''),
  R(CF(r'''
  #include <stdbool.h>
  #include <stdio.h>

  typedef bool (*Predicate)(int value, void *ctx);

  size_t count_if(const int *a, size_t n, Predicate p, void *ctx) {
      size_t c = 0;
      for (size_t i = 0; i < n; i++) {
          c += p(a[i], ctx);
      }
      return c;
  }

  bool above(int value, void *ctx) {
      return value > *(int *)ctx;
  }

  typedef struct {
      int lo, hi;
  } Range;

  bool in_range(int value, void *ctx) {
      const Range *r = ctx;
      return value >= r->lo && value <= r->hi;
  }

  void for_each(const int *a, size_t n, void (*f)(int, void *), void *ctx) {
      for (size_t i = 0; i < n; i++) {
          f(a[i], ctx);
      }
  }

  void running_total(int value, void *ctx) {
      long *total = ctx;
      *total += value;
      printf("%ld ", *total);
  }

  int main(void) {
      int temps[] = {29, 31, 30, 35, 34, 28};
      int limit = 30;
      Range comfy = {28, 31};
      printf("above %d: %zu\n", limit, count_if(temps, 6, above, &limit));
      printf("in %d..%d: %zu\n", comfy.lo, comfy.hi, count_if(temps, 6, in_range, &comfy));
      long total = 0;
      for_each(temps, 6, running_total, &total);
      printf("\nfinal %ld\n", total);
      return 0;
  }
  ''')),
  M('''
  `running_total` changes state through its context, the C version of a closure with a mutable captured variable.

  ## Composing functions

  A pipeline can also be data: an array of function pointers applied in order. Changing the behaviour then means changing the array, not the code that runs it.
  ''', '''
  `running_total` mengubah state lewat konteksnya, versi C dari closure dengan variabel tangkapan yang bisa diubah.

  ## Menyusun fungsi

  Pipeline juga bisa berupa data: array berisi pointer fungsi yang diterapkan berurutan. Mengubah perilakunya lalu berarti mengubah array-nya, bukan kode yang menjalankannya.
  '''),
  R(CF(r'''
  #include <stdio.h>

  typedef double (*Step)(double);

  double add_tax(double x) {
      return x * 1.11;
  }
  double round_hundred(double x) {
      return (long)(x / 100 + 0.5) * 100.0;
  }
  double minus_voucher(double x) {
      return x > 10000 ? x - 10000 : 0;
  }

  double run(double x, const Step *steps, size_t n) {
      for (size_t i = 0; i < n; i++) {
          x = steps[i](x);
      }
      return x;
  }

  int main(void) {
      Step checkout[] = {minus_voucher, add_tax, round_hundred};
      Step other_order[] = {add_tax, round_hundred, minus_voucher};
      double prices[] = {25000, 8000, 123456};
      for (int i = 0; i < 3; i++) {
          printf("%9.0f -> %9.0f | %9.0f\n", prices[i], run(prices[i], checkout, 3),
                 run(prices[i], other_order, 3));
      }
      return 0;
  }
  ''')),
  M('''
  The same three steps in a different order give different totals, which is easy to see and to test when the order is a list of functions.
  ''', '''
  Tiga langkah yang sama dengan urutan berbeda memberi total yang berbeda, hal yang mudah dilihat dan diuji ketika urutannya berupa daftar fungsi.
  '''),
], [
  Q(('What does a filter function need from the caller in C?', 'Apa yang dibutuhkan fungsi filter dari pemanggil di C?'),
    [('Input, output buffer, length and a predicate function', 'Input, buffer output, panjang, dan fungsi predikat'), ('A lambda', 'Sebuah lambda'), ('Nothing', 'Tidak ada')], 0,
    ('It returns how many items it kept.', 'Ia mengembalikan berapa item yang dipertahankannya.')),
  Q(('Why do C callbacks often take a `void *ctx`?', 'Mengapa callback C sering menerima `void *ctx`?'),
    [('To carry extra data, since C has no closures', 'Untuk membawa data tambahan, karena C tidak punya closure'), ('For speed', 'Demi kecepatan'), ('It is required by the compiler', 'Diwajibkan compiler')], 0,
    ('The callback casts it back to the real type.', 'Callback meng-cast-nya kembali ke tipe sebenarnya.')),
  Q(('What does reduce do?', 'Apa yang dilakukan reduce?'),
    [('Folds all elements into one value', 'Melipat semua elemen menjadi satu nilai'), ('Removes elements', 'Menghapus elemen'), ('Sorts', 'Mengurutkan')], 0,
    ('Sum, product and max are reductions.', 'Jumlah, hasil kali, dan maks adalah reduksi.')),
  Q(('What is `Step checkout[]` in the last example?', 'Apa itu `Step checkout[]` di contoh terakhir?'),
    [('An array of function pointers applied in order', 'Array berisi pointer fungsi yang diterapkan berurutan'), ('A list of numbers', 'Daftar angka'), ('A macro', 'Sebuah macro')], 0,
    ('Behaviour stored as data.', 'Perilaku yang disimpan sebagai data.')),
])
