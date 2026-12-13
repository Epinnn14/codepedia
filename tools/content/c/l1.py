import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'c'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What C is for, main and printf, #include, compiling before running, reading compiler errors, and why undefined behaviour matters.',
   'Untuk apa C dibuat, main dan printf, #include, mengompilasi sebelum menjalankan, membaca error compiler, dan mengapa undefined behaviour penting.'),
  15, [
  M('''
  ## What C is

  C is a small, compiled language from 1972 that still runs most of the world's software underneath: operating system kernels (Linux, Windows, macOS), databases (SQLite, PostgreSQL), language runtimes (CPython, PHP, Ruby), embedded devices and drivers. It gives you direct control over memory and very little help: no classes, no exceptions, no garbage collector, no bounds checks. Learning C shows you what the higher-level languages do for you.

  On this page your program is compiled by the real `clang` compiler built for WebAssembly and run in your browser. Here `int` is 32 bits and pointers and `long` are 32 bits too, as on a 32-bit machine.
  ''', '''
  ## Apa itu C

  C adalah bahasa kecil yang dikompilasi, lahir tahun 1972, dan masih menjalankan sebagian besar perangkat lunak dunia di lapisan bawahnya: kernel sistem operasi (Linux, Windows, macOS), database (SQLite, PostgreSQL), runtime bahasa (CPython, PHP, Ruby), perangkat embedded, dan driver. C memberimu kendali langsung atas memori dan sangat sedikit bantuan: tanpa class, tanpa exception, tanpa garbage collector, tanpa pemeriksaan batas array. Belajar C memperlihatkan apa yang dikerjakan bahasa tingkat tinggi untukmu.

  Di halaman ini programmu dikompilasi oleh compiler `clang` sungguhan yang dibangun untuk WebAssembly lalu dijalankan di browsermu. Di sini `int` berukuran 32 bit, dan pointer serta `long` juga 32 bit, seperti di mesin 32-bit.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  Every C program starts in `int main(void)`. `#include <stdio.h>` brings in the declarations for standard input and output, including `printf`. `printf` prints formatted text: `%d` is replaced by an `int`, `%s` by a string, and `\\n` ends the line. Returning `0` from `main` tells the operating system the program succeeded.
  ''', '''
  ## Program pertamamu

  Setiap program C dimulai di `int main(void)`. `#include <stdio.h>` membawa deklarasi untuk input dan output standar, termasuk `printf`. `printf` mencetak teks berformat: `%d` diganti dengan sebuah `int`, `%s` dengan string, dan `\\n` mengakhiri baris. Mengembalikan `0` dari `main` memberi tahu sistem operasi bahwa program berhasil.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      printf("hello what can we build now?\n");
      int year = 2026;
      printf("%d lessons in %d\n", 20, year);
      printf("no newline, ");
      printf("then one\n");
      puts("puts adds the newline itself");
      return 0;
  }
  ''')),
  M('''
  Statements end with `;` and blocks are wrapped in `{ }`. Forgetting `\\n` leaves the cursor on the same line, which is why the third and fourth `printf` print one line together.

  ## Comments

  `//` comments run to the end of the line; `/* … */` comments can span several lines. Comments are removed before compiling, so they cost nothing at run time.

  ## Compile errors and warnings

  C is compiled to machine code before it runs. The compiler checks syntax and types; when it refuses, it prints the file, line and column, then the problem. With `-Wall` it also prints **warnings** for code that compiles but is probably wrong: treat them as errors. (This page shows errors only, so the warnings mentioned in these lessons appear when you compile on your own machine.)
  ''', '''
  Pernyataan diakhiri `;` dan blok dibungkus `{ }`. Lupa `\\n` membuat kursor tetap di baris yang sama, itulah sebabnya `printf` ketiga dan keempat mencetak satu baris bersama.

  ## Komentar

  Komentar `//` berlaku sampai akhir baris; komentar `/* … */` bisa membentang beberapa baris. Komentar dibuang sebelum kompilasi, jadi tidak memakan biaya saat program berjalan.

  ## Error dan warning kompilasi

  C dikompilasi menjadi kode mesin sebelum dijalankan. Compiler memeriksa sintaks dan tipe; ketika menolak, ia mencetak file, baris, dan kolom, lalu masalahnya. Dengan `-Wall` ia juga mencetak **warning** untuk kode yang bisa dikompilasi tetapi kemungkinan besar salah: perlakukan warning seperti error. (Halaman ini hanya menampilkan error, jadi warning yang disebut di pelajaran ini muncul ketika kamu mengompilasi di komputermu sendiri.)
  '''),
  R(CF(r'''
  #include <stdio.h>

  /* Adds 11% tax to a price in rupiah. */
  int with_tax(int price) {
      return price + price * 11 / 100;
  }

  int main(void) {
      printf("start\n");
      int total = with_tax(12500) // the semicolon is missing
      printf("%d\n", total);
      return 0;
  }
  ''')),
  M('''
  Read the message from the top: `main.c:10:32` means file, line, column, and `expected ';'` says what the compiler wanted; the caret line even shows where the semicolon belongs. Notice that `start` is not printed: nothing runs until the whole program compiles.

  ## Undefined behaviour

  Some mistakes are not caught at all. Reading past the end of an array, using a variable before giving it a value or overflowing a signed integer is **undefined behaviour**: the C standard says nothing about what happens, so the program may print garbage, crash, or seem to work. That is why C programmers lean on warnings, `assert` and careful habits. An `assert` stops the program with a message when its condition is false.
  ''', '''
  Baca pesannya dari atas: `main.c:10:32` berarti file, baris, kolom, dan `expected ';'` menyatakan apa yang diharapkan compiler; baris bertanda caret bahkan menunjukkan tempat titik koma seharusnya berada. Perhatikan bahwa `start` tidak tercetak: tidak ada yang berjalan sampai seluruh program berhasil dikompilasi.

  ## Undefined behaviour

  Sebagian kesalahan sama sekali tidak tertangkap. Membaca melewati akhir array, memakai variabel sebelum diberi nilai, atau membuat integer bertanda overflow adalah **undefined behaviour**: standar C tidak mengatakan apa pun tentang apa yang terjadi, jadi program bisa mencetak sampah, crash, atau tampak berjalan baik. Itulah sebabnya programmer C mengandalkan warning, `assert`, dan kebiasaan yang cermat. `assert` menghentikan program dengan pesan ketika kondisinya salah.
  '''),
  R(CF(r'''
  #include <assert.h>
  #include <stdio.h>

  int main(void) {
      int scores[3] = {90, 75, 60};
      int count = 3;
      printf("first %d, last %d\n", scores[0], scores[count - 1]);
      int index = 3;
      assert(index < count); // stops here instead of reading past the end
      printf("never printed %d\n", scores[index]);
      return 0;
  }
  ''')),
  M('''
  The assertion message goes to standard error and names the condition, the file, the function and the line. Without the `assert`, `scores[3]` would read whatever memory happens to follow the array.
  ''', '''
  Pesan assertion masuk ke standard error dan menyebut kondisinya, file, fungsi, serta barisnya. Tanpa `assert`, `scores[3]` akan membaca memori apa pun yang kebetulan berada setelah array.
  '''),
], [
  Q(('Where does a C program start?', 'Di mana program C dimulai?'),
    [('At `int main(void)`', 'Di `int main(void)`'), ('At the first line', 'Di baris pertama'), ('At `#include`', 'Di `#include`')], 0,
    ('main returns an int status.', 'main mengembalikan status berupa int.')),
  Q(('What does `#include <stdio.h>` provide?', 'Apa yang disediakan `#include <stdio.h>`?'),
    [('Declarations for printf, scanf and other I/O', 'Deklarasi printf, scanf, dan I/O lainnya'), ('A garbage collector', 'Garbage collector'), ('Nothing', 'Tidak ada')], 0,
    ('Headers declare what a library offers.', 'Header mendeklarasikan apa yang ditawarkan pustaka.')),
  Q(('What does undefined behaviour mean?', 'Apa arti undefined behaviour?'),
    [('The program always crashes', 'Program selalu crash'), ('The standard does not say what happens, so anything may', 'Standar tidak menyatakan apa yang terjadi, jadi apa pun bisa terjadi'), ('A compile error', 'Error kompilasi')], 1,
    ('It may even seem to work.', 'Ia bahkan bisa tampak berjalan baik.')),
  Q(('Why is `start` not printed when the program has a syntax error later on?', 'Mengapa `start` tidak tercetak ketika program punya error sintaks di bagian lain?'),
    [('The whole program must compile before anything runs', 'Seluruh program harus terkompilasi sebelum apa pun berjalan'), ('printf is broken', 'printf rusak'), ('Output is buffered forever', 'Output tertahan selamanya')], 0,
    ('C is compiled ahead of time.', 'C dikompilasi lebih dulu.')),
])

lesson(L, 'variables', ('Variables, values and types', 'Variabel, nilai, dan tipe'),
  ('Declaring and initialising variables, int, double, char and bool, sizeof and integer ranges, const and #define, and how values are converted.',
   'Mendeklarasikan dan menginisialisasi variabel, int, double, char, dan bool, sizeof dan rentang integer, const dan #define, serta cara nilai dikonversi.'),
  20, [
  M('''
  ## Declaring variables

  A variable has a type, a name and, ideally, a starting value: `int count = 3;`. The type fixes how many bytes the variable uses and what operations make sense. A local variable that is declared without a value holds garbage until you assign one, so always initialise.

  - `int`: whole numbers, here from about -2.1 to 2.1 billion.
  - `double`: decimal numbers with about 15 significant digits.
  - `char`: one byte, used for characters such as `'A'`.
  - `bool` (from `<stdbool.h>`): `true` or `false`, which are just 1 and 0.
  ''', '''
  ## Mendeklarasikan variabel

  Variabel punya tipe, nama, dan idealnya nilai awal: `int count = 3;`. Tipe menentukan berapa byte yang dipakai variabel dan operasi apa yang masuk akal. Variabel lokal yang dideklarasikan tanpa nilai berisi sampah sampai kamu memberinya nilai, jadi selalu inisialisasi.

  - `int`: bilangan bulat, di sini sekitar -2,1 sampai 2,1 miliar.
  - `double`: bilangan desimal dengan sekitar 15 digit bermakna.
  - `char`: satu byte, dipakai untuk karakter seperti `'A'`.
  - `bool` (dari `<stdbool.h>`): `true` atau `false`, yang sebenarnya hanya 1 dan 0.
  '''),
  R(CF(r'''
  #include <stdbool.h>
  #include <stdio.h>

  int main(void) {
      int count = 3;
      count = count + 1;
      double price = 12500.50;
      char grade = 'A';
      bool paid = true;
      printf("%d %.2f %c %d\n", count, price, grade, paid);
      printf("%c is stored as %d\n", grade, grade);
      int a = 7, b = 2; // two variables in one declaration
      printf("%d %d\n", a, b);
      return 0;
  }
  ''')),
  M('''
  A `char` is a small integer: `'A'` is 65 in ASCII, so printing it with `%d` shows the number. `bool` prints as `1` because `printf` has no special format for it.

  ## Sizes and ranges

  `sizeof` gives the size of a type or variable in bytes. `<stdint.h>` provides fixed-size types such as `int32_t` and `int64_t` when the exact size matters, and `<limits.h>` holds the limits like `INT_MAX`.
  ''', '''
  `char` adalah integer kecil: `'A'` bernilai 65 dalam ASCII, jadi mencetaknya dengan `%d` menampilkan angkanya. `bool` tercetak sebagai `1` karena `printf` tidak punya format khusus untuknya.

  ## Ukuran dan rentang

  `sizeof` memberi ukuran sebuah tipe atau variabel dalam byte. `<stdint.h>` menyediakan tipe berukuran tetap seperti `int32_t` dan `int64_t` ketika ukuran persisnya penting, dan `<limits.h>` menyimpan batas-batas seperti `INT_MAX`.
  '''),
  R(CF(r'''
  #include <limits.h>
  #include <stdint.h>
  #include <stdio.h>

  int main(void) {
      printf("char %zu, int %zu, long %zu, long long %zu, double %zu\n", sizeof(char), sizeof(int),
             sizeof(long), sizeof(long long), sizeof(double));
      printf("int from %d to %d\n", INT_MIN, INT_MAX);
      int64_t population = 8100000000; // too big for int
      uint8_t level = 255;              // unsigned: 0 to 255
      printf("%lld %u\n", (long long)population, level);
      return 0;
  }
  ''')),
  M('''
  `%zu` prints a `size_t`, the unsigned type `sizeof` returns. On a 64-bit desktop `long` is usually 8 bytes; here it is 4, which is exactly why portable code uses `int64_t` when it needs 64 bits.

  ## Constants

  `const int MAX = 100;` makes a variable read-only: assigning to it is a compile error. Older code uses the preprocessor instead: `#define TAX_RATE 0.11` replaces the text `TAX_RATE` before compiling. Prefer `const` (it has a type and a scope) and keep `#define` for things like array sizes in older code.
  ''', '''
  `%zu` mencetak `size_t`, tipe unsigned yang dikembalikan `sizeof`. Di desktop 64-bit, `long` biasanya 8 byte; di sini 4 byte, dan justru karena itulah kode yang portabel memakai `int64_t` ketika butuh 64 bit.

  ## Konstanta

  `const int MAX = 100;` membuat variabel hanya-baca: memberinya nilai baru adalah error kompilasi. Kode lama memakai preprocessor sebagai gantinya: `#define TAX_RATE 0.11` mengganti teks `TAX_RATE` sebelum kompilasi. Utamakan `const` (punya tipe dan cakupan) dan simpan `#define` untuk hal seperti ukuran array di kode lama.
  '''),
  R(CF(r'''
  #include <stdio.h>

  #define TAX_RATE 0.11
  const int MAX_USERS = 100;

  int main(void) {
      const double price = 20000;
      printf("%.0f %d\n", price * (1 + TAX_RATE), MAX_USERS);

      // conversions
      int whole = 7 / 2;           // integer division: 3
      double exact = 7 / 2.0;      // one double operand: 3.5
      int truncated = (int)9.99;   // a cast drops the fraction: 9
      double ratio = (double)1 / 3;
      printf("%d %.1f %d %.4f\n", whole, exact, truncated, ratio);
      return 0;
  }
  ''')),
  M('''
  ## Conversions

  C converts between number types **silently**: when an `int` meets a `double`, the `int` becomes a `double` first; assigning a `double` to an `int` drops the fraction. A **cast** like `(double)1` makes the conversion explicit. The classic bug is `1 / 3`, which is `0` because both operands are integers.
  ''', '''
  ## Konversi

  C mengonversi antar tipe angka **diam-diam**: ketika `int` bertemu `double`, `int` lebih dulu menjadi `double`; memberikan `double` ke `int` membuang pecahannya. **Cast** seperti `(double)1` membuat konversinya eksplisit. Bug klasiknya adalah `1 / 3`, yang bernilai `0` karena kedua operannya bilangan bulat.
  '''),
], [
  Q(('What does an uninitialised local `int x;` contain?', 'Apa isi variabel lokal `int x;` yang belum diinisialisasi?'),
    [('0', '0'), ('Garbage: whatever was in memory', 'Sampah: apa pun yang ada di memori'), ('A compile error', 'Error kompilasi')], 1,
    ('Always give variables a starting value.', 'Selalu beri variabel nilai awal.')),
  Q(('What does `sizeof(int)` return here?', 'Apa yang dikembalikan `sizeof(int)` di sini?'),
    [('2', '2'), ('4', '4'), ('8', '8')], 1,
    ('Use int64_t when you need 8 bytes.', 'Pakai int64_t ketika butuh 8 byte.')),
  Q(('What is `7 / 2` in C?', 'Berapa `7 / 2` di C?'),
    [('3.5', '3.5'), ('3', '3'), ('4', '4')], 1,
    ('Both operands are ints, so the fraction is dropped.', 'Kedua operan int, jadi pecahannya dibuang.')),
  Q(('Why prefer `const` over `#define` for a constant?', 'Mengapa lebih memilih `const` daripada `#define` untuk konstanta?'),
    [('const has a type and a scope', 'const punya tipe dan cakupan'), ('#define is slower', '#define lebih lambat'), ('There is no difference', 'Tidak ada bedanya')], 0,
    ('#define is plain text replacement.', '#define hanya penggantian teks.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic and integer division, %, ++ and compound assignment, comparison and logical operators with short-circuiting, bitwise operators, and overflow.',
   'Aritmetika dan pembagian bilangan bulat, %, ++ dan assignment gabungan, operator perbandingan dan logika dengan short-circuit, operator bitwise, dan overflow.'),
  20, [
  M('''
  ## Arithmetic

  `+ - * /` work as expected, with one catch: dividing two integers truncates toward zero. `%` gives the remainder and takes the sign of the left operand. `x += 5` is short for `x = x + 5`, and `x++` adds one. Use `++` as a statement on its own line; combining it with other reads of the same variable in one expression is undefined behaviour.
  ''', '''
  ## Aritmetika

  `+ - * /` bekerja seperti yang diharapkan, dengan satu jebakan: membagi dua bilangan bulat memotong ke arah nol. `%` memberi sisa bagi dan mengikuti tanda operan kirinya. `x += 5` adalah singkatan `x = x + 5`, dan `x++` menambah satu. Pakai `++` sebagai pernyataan di barisnya sendiri; menggabungkannya dengan pembacaan lain atas variabel yang sama dalam satu ekspresi adalah undefined behaviour.
  '''),
  R(CF(r'''
  #include <math.h>
  #include <stdio.h>

  int main(void) {
      printf("%d %d %d %d %d\n", 17 + 5, 17 - 5, 17 * 5, 17 / 5, 17 % 5);
      printf("%d %d %d\n", -7 / 2, -7 % 2, 7 % -2);
      printf("%.2f %.1f %.0f\n", 17 / 5.0, pow(2, 10), sqrt(81));
      int stock = 10;
      stock -= 3;
      stock *= 2;
      stock++;
      printf("%d\n", stock);
      int seconds = 3725;
      printf("%d:%02d:%02d\n", seconds / 3600, seconds % 3600 / 60, seconds % 60);
      return 0;
  }
  ''')),
  M('''
  `pow` and `sqrt` come from `<math.h>` and work on `double`. `%02d` pads a number with zeros to two digits, handy for clocks.

  ## Comparison and logic

  Comparisons (`== != < > <= >=`) produce `1` for true and `0` for false. `&&`, `||` and `!` combine them and **short-circuit**: in `a && b`, `b` is not evaluated when `a` is false, which makes guards like `n != 0 && total / n > 10` safe. In conditions, zero means false and any other value means true.
  ''', '''
  `pow` dan `sqrt` berasal dari `<math.h>` dan bekerja pada `double`. `%02d` mengisi angka dengan nol sampai dua digit, berguna untuk jam.

  ## Perbandingan dan logika

  Perbandingan (`== != < > <= >=`) menghasilkan `1` untuk benar dan `0` untuk salah. `&&`, `||`, dan `!` menggabungkannya dan melakukan **short-circuit**: pada `a && b`, `b` tidak dievaluasi ketika `a` salah, sehingga penjaga seperti `n != 0 && total / n > 10` aman. Dalam kondisi, nol berarti salah dan nilai lain berarti benar.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      int age = 20, n = 0, total = 50;
      printf("%d %d %d\n", age >= 18, age == 21, age != 21);
      printf("%d %d %d\n", age > 18 && age < 30, age < 13 || age > 60, !(age > 18));
      if (n != 0 && total / n > 10) { // safe: the division never runs when n is 0
          printf("high average\n");
      } else {
          printf("no average\n");
      }
      int x = 5;
      if (x = 0) { // a classic bug: assignment, not comparison
          printf("never\n");
      }
      printf("x is now %d\n", x);
      return 0;
  }
  ''')),
  M('''
  `if (x = 0)` assigns 0 and then tests it, so the branch never runs and `x` is changed. Compiling with `-Wall` flags this line with a warning, one more reason to read warnings.

  ## Bitwise operators and overflow

  `& | ^ ~ << >>` work on the individual bits of integers; they are used for flags, masks and fast multiplication by powers of two. Unsigned integers **wrap around** on overflow (255 + 1 is 0 in an 8-bit `unsigned char`). Signed overflow is undefined behaviour, so check before you compute when values can grow large.
  ''', '''
  `if (x = 0)` memberi nilai 0 lalu mengujinya, sehingga cabangnya tidak pernah berjalan dan `x` berubah. Mengompilasi dengan `-Wall` menandai baris ini dengan warning, satu alasan lagi untuk membaca warning.

  ## Operator bitwise dan overflow

  `& | ^ ~ << >>` bekerja pada bit-bit individual sebuah integer; dipakai untuk flag, mask, dan perkalian cepat dengan pangkat dua. Integer unsigned **berputar** saat overflow (255 + 1 menjadi 0 di `unsigned char` 8-bit). Overflow integer bertanda adalah undefined behaviour, jadi periksa sebelum menghitung ketika nilainya bisa membesar.
  '''),
  R(CF(r'''
  #include <limits.h>
  #include <stdio.h>

  enum { READ = 1, WRITE = 2, EXEC = 4 };

  int main(void) {
      int perms = READ | WRITE;
      printf("%d %d %d\n", perms, (perms & WRITE) != 0, (perms & EXEC) != 0);
      perms &= ~WRITE; // clear one flag
      printf("%d %d %d\n", perms, 1 << 10, 0x2A ^ 0xFF);

      unsigned char level = 255;
      level++;
      printf("wrapped to %d\n", level);

      int big = INT_MAX - 5, step = 10;
      if (big > INT_MAX - step) {
          printf("adding %d would overflow\n", step);
      } else {
          printf("%d\n", big + step);
      }
      return 0;
  }
  ''')),
  M('''
  The check `big > INT_MAX - step` rearranges `big + step > INT_MAX` so that the test itself cannot overflow.
  ''', '''
  Pemeriksaan `big > INT_MAX - step` menyusun ulang `big + step > INT_MAX` sehingga ujiannya sendiri tidak bisa overflow.
  '''),
], [
  Q(('What is `-7 / 2` in C?', 'Berapa `-7 / 2` di C?'),
    [('-4', '-4'), ('-3', '-3'), ('-3.5', '-3.5')], 1,
    ('Integer division truncates toward zero.', 'Pembagian bilangan bulat memotong ke arah nol.')),
  Q(('Why is `n != 0 && total / n > 10` safe when n is 0?', 'Mengapa `n != 0 && total / n > 10` aman ketika n bernilai 0?'),
    [('&& short-circuits, so the division is skipped', '&& melakukan short-circuit, jadi pembagiannya dilewati'), ('Division by zero gives 0', 'Pembagian dengan nol menghasilkan 0'), ('It is not safe', 'Tidak aman')], 0,
    ('The right side runs only if the left is true.', 'Sisi kanan hanya berjalan jika sisi kiri benar.')),
  Q(('What does `if (x = 0)` do?', 'Apa yang dilakukan `if (x = 0)`?'),
    [('Compares x with 0', 'Membandingkan x dengan 0'), ('Assigns 0 to x, and the condition is false', 'Memberi x nilai 0, dan kondisinya salah'), ('A syntax error', 'Error sintaks')], 1,
    ('Use == to compare.', 'Pakai == untuk membandingkan.')),
  Q(('What happens when an `unsigned char` holding 255 is incremented?', 'Apa yang terjadi ketika `unsigned char` berisi 255 ditambah satu?'),
    [('It becomes 256', 'Menjadi 256'), ('It wraps to 0', 'Berputar menjadi 0'), ('Undefined behaviour', 'Undefined behaviour')], 1,
    ('Unsigned arithmetic wraps; signed overflow is undefined.', 'Aritmetika unsigned berputar; overflow bertanda tidak terdefinisi.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('Strings as char arrays ending in a zero byte, string literals, strlen, strcmp, strcpy and snprintf, searching with strchr and strstr, and changing case.',
   'String sebagai array char yang diakhiri byte nol, literal string, strlen, strcmp, strcpy dan snprintf, mencari dengan strchr dan strstr, serta mengubah besar kecil huruf.'),
  25, [
  M('''
  ## A string is an array of char

  C has no string type. A string is a sequence of `char` ending with a zero byte `'\\0'` that marks the end. `char name[] = "Sari";` creates an array of 5 bytes: the four letters plus the terminator. Functions in `<string.h>` walk the bytes until they find that zero.
  ''', '''
  ## String adalah array char

  C tidak punya tipe string. String adalah deretan `char` yang diakhiri byte nol `'\\0'` sebagai penanda akhir. `char name[] = "Sari";` membuat array berukuran 5 byte: empat huruf ditambah penutupnya. Fungsi-fungsi di `<string.h>` menelusuri byte sampai menemukan nol itu.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <string.h>

  int main(void) {
      char name[] = "Sari";
      printf("%s has %zu letters, array size %zu\n", name, strlen(name), sizeof name);
      for (size_t i = 0; name[i] != '\0'; i++) {
          printf("[%c]", name[i]);
      }
      printf("\n");
      name[0] = 'M'; // arrays can be changed
      printf("%s\n", name);

      const char *greeting = "hello"; // a pointer to a read-only literal
      printf("%s %c %zu\n", greeting, greeting[1], strlen(greeting));
      return 0;
  }
  ''')),
  M('''
  `sizeof name` counts the terminator, `strlen` does not. A string literal like `"hello"` lives in read-only memory, so point at it with `const char *`; changing it is undefined behaviour.

  ## Comparing and copying

  `==` on two strings compares their **addresses**, not their contents. Use `strcmp(a, b)`, which returns 0 when equal, a negative number when `a` sorts first and a positive one otherwise. To copy or build a string into an array, `snprintf(buf, sizeof buf, …)` is the safe choice: it never writes past the buffer and always adds the terminator. `strcpy` and `strcat` do not check the size.
  ''', '''
  `sizeof name` menghitung penutupnya, `strlen` tidak. Literal string seperti `"hello"` berada di memori hanya-baca, jadi tunjuk dengan `const char *`; mengubahnya adalah undefined behaviour.

  ## Membandingkan dan menyalin

  `==` pada dua string membandingkan **alamat**-nya, bukan isinya. Pakai `strcmp(a, b)`, yang mengembalikan 0 jika sama, angka negatif jika `a` berada lebih dulu, dan positif jika sebaliknya. Untuk menyalin atau menyusun string ke dalam array, `snprintf(buf, sizeof buf, …)` adalah pilihan yang aman: tidak pernah menulis melewati buffer dan selalu menambahkan penutup. `strcpy` dan `strcat` tidak memeriksa ukuran.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <string.h>

  int main(void) {
      char a[] = "apple";
      char b[] = "apple";
      printf("same address? %d  same text? %d\n", a == b, strcmp(a, b) == 0);
      printf("%d %d\n", strcmp("apple", "banana") < 0, strcmp("pear", "Pear") > 0);

      char label[12];
      int n = snprintf(label, sizeof label, "%s-%03d", "order", 7);
      printf("%s (%d chars)\n", label, n);
      n = snprintf(label, sizeof label, "%s", "a very long name");
      printf("%s (wanted %d chars)\n", label, n);

      char full[32] = "Budi";
      strncat(full, " Santoso", sizeof full - strlen(full) - 1);
      printf("%s\n", full);
      return 0;
  }
  ''')),
  M('''
  When the text does not fit, `snprintf` cuts it and returns how many characters it **wanted** to write, so `n >= sizeof label` tells you the result was truncated. Lower-case letters sort after upper-case ones in ASCII, which is why `"pear"` compares greater than `"Pear"`.

  ## Searching and changing case

  `strchr(s, c)` finds the first character `c` and `strstr(s, sub)` finds a substring; both return a pointer into `s`, or `NULL` if not found. Subtracting `s` from that pointer gives the index. `<ctype.h>` has `toupper`, `tolower`, `isdigit`, `isalpha` and `isspace` for single characters.
  ''', '''
  Ketika teksnya tidak muat, `snprintf` memotongnya dan mengembalikan berapa karakter yang **ingin** ditulisnya, sehingga `n >= sizeof label` memberi tahu bahwa hasilnya terpotong. Huruf kecil berada setelah huruf kapital dalam ASCII, itulah sebabnya `"pear"` lebih besar daripada `"Pear"`.

  ## Mencari dan mengubah besar kecil huruf

  `strchr(s, c)` mencari karakter `c` pertama dan `strstr(s, sub)` mencari substring; keduanya mengembalikan pointer ke dalam `s`, atau `NULL` jika tidak ditemukan. Mengurangkan `s` dari pointer itu memberi indeksnya. `<ctype.h>` punya `toupper`, `tolower`, `isdigit`, `isalpha`, dan `isspace` untuk karakter tunggal.
  '''),
  R(CF(r'''
  #include <ctype.h>
  #include <stdio.h>
  #include <string.h>

  int main(void) {
      const char *email = "sari.dewi@example.com";
      const char *at = strchr(email, '@');
      if (at != NULL) {
          printf("user: %.*s, domain: %s, @ at index %td\n", (int)(at - email), email, at + 1, at - email);
      }
      printf("%s\n", strstr(email, "dewi") ? "contains dewi" : "no dewi");

      char shout[] = "Halo, Dunia 2026";
      int digits = 0;
      for (char *p = shout; *p; p++) {
          *p = (char)toupper((unsigned char)*p);
          if (isdigit((unsigned char)*p)) {
              digits++;
          }
      }
      printf("%s, %d digits\n", shout, digits);
      return 0;
  }
  ''')),
  M('''
  `%.*s` prints only the first N characters, with N passed as an argument. The cast to `unsigned char` before `toupper` and `isdigit` avoids undefined behaviour for bytes above 127. These functions work byte by byte, so accented letters in UTF-8 (which take two or more bytes) need a Unicode library.
  ''', '''
  `%.*s` hanya mencetak N karakter pertama, dengan N dikirim sebagai argumen. Cast ke `unsigned char` sebelum `toupper` dan `isdigit` menghindari undefined behaviour untuk byte di atas 127. Fungsi-fungsi ini bekerja per byte, jadi huruf beraksen dalam UTF-8 (yang memakai dua byte atau lebih) butuh pustaka Unicode.
  '''),
], [
  Q(('How does C know where a string ends?', 'Bagaimana C tahu di mana string berakhir?'),
    [('It stores the length', 'Ia menyimpan panjangnya'), ('A zero byte `\'\\0\'` marks the end', 'Byte nol `\'\\0\'` menandai akhirnya'), ('At the first space', 'Di spasi pertama')], 1,
    ('strlen counts bytes up to that zero.', 'strlen menghitung byte sampai nol itu.')),
  Q(('What does `a == b` compare for two char arrays?', 'Apa yang dibandingkan `a == b` untuk dua array char?'),
    [('Their contents', 'Isinya'), ('Their addresses', 'Alamatnya'), ('Their lengths', 'Panjangnya')], 1,
    ('Use strcmp for contents.', 'Pakai strcmp untuk isi.')),
  Q(('Why prefer `snprintf` over `strcpy`?', 'Mengapa lebih memilih `snprintf` daripada `strcpy`?'),
    [('It never writes past the buffer size you give it', 'Ia tidak pernah menulis melewati ukuran buffer yang kamu berikan'), ('It is shorter to type', 'Lebih pendek diketik'), ('strcpy is deprecated in C17', 'strcpy dihapus di C17')], 0,
    ('Buffer overflows are a classic security bug.', 'Buffer overflow adalah bug keamanan klasik.')),
  Q(('What does `strchr(s, \'@\')` return when there is no @?', 'Apa yang dikembalikan `strchr(s, \'@\')` ketika tidak ada @?'),
    [('-1', '-1'), ('`NULL`', '`NULL`'), ('0', '0')], 1,
    ('Always check before using the pointer.', 'Selalu periksa sebelum memakai pointer-nya.')),
])
