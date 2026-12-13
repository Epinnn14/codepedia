import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'c'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('printf formats and widths, reading with scanf and checking its result, reading lines with fgets, parsing with sscanf and strtol, reading until end of input, and stderr.',
   'Format dan lebar printf, membaca dengan scanf dan memeriksa hasilnya, membaca baris dengan fgets, mem-parse dengan sscanf dan strtol, membaca sampai input habis, serta stderr.'),
  25, [
  M('''
  ## Formatted output

  `printf` takes a format string and the values to insert. The most used conversions: `%d` int, `%ld` long, `%lld` long long, `%u` unsigned, `%zu` size_t, `%f` double, `%c` char, `%s` string, `%x` hex, `%%` a literal percent sign. Between `%` and the letter you can put flags, a width and a precision: `%-8s` left-aligns in 8 columns, `%6.2f` right-aligns with 2 decimals, `%05d` pads with zeros. A wrong conversion for the type is undefined behaviour, and the compiler warns about it.
  ''', '''
  ## Output berformat

  `printf` menerima string format dan nilai-nilai yang akan disisipkan. Konversi yang paling sering dipakai: `%d` int, `%ld` long, `%lld` long long, `%u` unsigned, `%zu` size_t, `%f` double, `%c` char, `%s` string, `%x` heksadesimal, `%%` tanda persen biasa. Di antara `%` dan hurufnya kamu bisa menaruh flag, lebar, dan presisi: `%-8s` rata kiri dalam 8 kolom, `%6.2f` rata kanan dengan 2 desimal, `%05d` mengisi dengan nol. Konversi yang salah untuk tipenya adalah undefined behaviour, dan compiler memperingatkannya.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      const char *items[] = {"tea", "fried rice", "cake"};
      int qty[] = {2, 1, 3};
      double price[] = {5000, 25000, 18000.5};
      printf("%-12s%4s%12s\n", "item", "qty", "total");
      for (int i = 0; i < 3; i++) {
          printf("%-12s%4d%12.2f\n", items[i], qty[i], qty[i] * price[i]);
      }
      printf("%05d|%x|%o|%e|%5.1f%%\n", 42, 255, 8, 1234.5, 12.345);
      fprintf(stderr, "this line goes to stderr\n");
      return 0;
  }
  ''')),
  M('''
  `fprintf(stderr, …)` writes to the error stream, which stays separate from the real output: here it appears after the table. Use it for warnings and diagnostics.

  ## Reading with scanf

  `scanf` reads values in the same format language: `scanf("%d", &n)` stores an int into `n`. The `&` passes the variable's **address** so `scanf` can change it (lesson 17 explains addresses). `scanf` returns how many values it managed to read, and that return value is the only way to know whether the input was valid: always check it. `%s` reads one word; give it a width (`%19s`) so it cannot overflow the array.
  ''', '''
  `fprintf(stderr, …)` menulis ke aliran error, yang tetap terpisah dari output sebenarnya: di sini muncul setelah tabel. Pakai untuk peringatan dan diagnostik.

  ## Membaca dengan scanf

  `scanf` membaca nilai dengan bahasa format yang sama: `scanf("%d", &n)` menyimpan sebuah int ke `n`. `&` mengirim **alamat** variabelnya agar `scanf` bisa mengubahnya (pelajaran 17 menjelaskan alamat). `scanf` mengembalikan berapa nilai yang berhasil dibacanya, dan nilai kembalian itu adalah satu-satunya cara mengetahui apakah inputnya sah: selalu periksa. `%s` membaca satu kata; beri lebar (`%19s`) agar tidak melewati batas array.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      char name[20];
      int age;
      if (scanf("%19s %d", name, &age) != 2) {
          printf("expected a name and an age\n");
          return 1;
      }
      printf("%s will be %d next year\n", name, age + 1);

      double value, sum = 0;
      int count = 0;
      while (scanf("%lf", &value) == 1) { // stops at end of input or at a non-number
          sum += value;
          count++;
      }
      printf("%d numbers, sum %.2f\n", count, sum);
      return 0;
  }
  ''', ), 'Sari 24\n1.5 2.25\n3\n'),
  M('''
  `%lf` reads a `double` (in `printf`, `%f` already means double). An array name like `name` is already an address, so it takes no `&`. `scanf` skips spaces and newlines between numbers, which is convenient, but after a bad value it stops and leaves the rest unread.

  ## Reading whole lines

  For line-based input, read each line with `fgets(buf, sizeof buf, stdin)`, which keeps the newline and returns `NULL` at the end of input, then parse the line. `strcspn(buf, "\\n")` finds the newline so you can cut it off. `strtol` converts text to a number and tells you where it stopped, so you can reject `12abc`.
  ''', '''
  `%lf` membaca `double` (di `printf`, `%f` sudah berarti double). Nama array seperti `name` sudah berupa alamat, jadi tidak butuh `&`. `scanf` melewati spasi dan baris baru di antara angka, yang praktis, tetapi setelah nilai yang salah ia berhenti dan membiarkan sisanya tidak terbaca.

  ## Membaca baris utuh

  Untuk input per baris, baca setiap baris dengan `fgets(buf, sizeof buf, stdin)`, yang menyimpan karakter baris baru dan mengembalikan `NULL` di akhir input, lalu parse barisnya. `strcspn(buf, "\\n")` menemukan baris barunya sehingga bisa dipotong. `strtol` mengubah teks menjadi angka dan memberi tahu di mana ia berhenti, sehingga kamu bisa menolak `12abc`.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <stdlib.h>
  #include <string.h>

  int main(void) {
      char line[100];
      int number = 0;
      while (fgets(line, sizeof line, stdin) != NULL) {
          line[strcspn(line, "\n")] = '\0'; // remove the newline
          number++;
          char *end;
          long value = strtol(line, &end, 10);
          if (line[0] == '\0') {
              printf("%d: empty\n", number);
          } else if (*end != '\0') {
              printf("%d: \"%s\" is not a number\n", number, line);
          } else {
              printf("%d: %ld doubled is %ld\n", number, value, value * 2);
          }
      }
      return 0;
  }
  ''', ), '21\n12abc\n\n-4\n'),
  M('''
  After `strtol`, `end` points at the first character it could not use: for a clean number that is the terminator. This pattern (read a line, then parse it) handles bad input gracefully, which `scanf` alone does not.
  ''', '''
  Setelah `strtol`, `end` menunjuk ke karakter pertama yang tidak bisa dipakainya: untuk angka yang bersih itu adalah penutupnya. Pola ini (baca satu baris, lalu parse) menangani input yang salah dengan baik, hal yang tidak bisa dilakukan `scanf` sendirian.
  '''),
], [
  Q(('What does `scanf` return?', 'Apa yang dikembalikan `scanf`?'),
    [('The value it read', 'Nilai yang dibacanya'), ('How many values it stored', 'Berapa nilai yang berhasil disimpannya'), ('Nothing', 'Tidak ada')], 1,
    ('Compare it with the number you expected.', 'Bandingkan dengan jumlah yang kamu harapkan.')),
  Q(('Why does `scanf("%d", &n)` need `&`?', 'Mengapa `scanf("%d", &n)` butuh `&`?'),
    [('To pass n\'s address so scanf can store into it', 'Untuk mengirim alamat n agar scanf bisa menyimpan ke dalamnya'), ('It is a style rule', 'Itu aturan gaya'), ('To print n', 'Untuk mencetak n')], 0,
    ('C passes arguments by value.', 'C mengirim argumen berdasarkan nilai.')),
  Q(('Which format reads a double with scanf?', 'Format mana yang membaca double dengan scanf?'),
    [('`%f`', '`%f`'), ('`%lf`', '`%lf`'), ('`%d`', '`%d`')], 1,
    ('%f is for float in scanf.', '%f untuk float di scanf.')),
  Q(('What does `fgets` return at the end of input?', 'Apa yang dikembalikan `fgets` di akhir input?'),
    [('An empty string', 'String kosong'), ('`NULL`', '`NULL`'), ('-1', '-1')], 1,
    ('Loop while it is not NULL.', 'Ulangi selama hasilnya bukan NULL.')),
])

lesson(L, 'conditionals', ('Conditions and decisions', 'Kondisi dan keputusan'),
  ('if, else if and else, truthiness where zero is false, the ternary operator, switch with break and fall-through, and keeping conditions readable.',
   'if, else if, dan else, nilai benar-salah dengan nol sebagai salah, operator ternary, switch dengan break dan fall-through, serta menjaga kondisi tetap mudah dibaca.'),
  20, [
  M('''
  ## if, else if, else

  `if (condition) { … }` runs the block when the condition is non-zero. Chain alternatives with `else if` and finish with `else`. The first true branch wins, so order the tests from most specific to most general. Always use braces, even for one line: it prevents the classic bug of adding a second line that is not actually inside the `if`.
  ''', '''
  ## if, else if, else

  `if (kondisi) { … }` menjalankan bloknya ketika kondisinya bukan nol. Rangkai alternatif dengan `else if` dan akhiri dengan `else`. Cabang benar pertama yang menang, jadi urutkan pengujian dari yang paling spesifik ke yang paling umum. Selalu pakai kurung kurawal, bahkan untuk satu baris: ini mencegah bug klasik menambahkan baris kedua yang sebenarnya tidak berada di dalam `if`.
  '''),
  R(CF(r'''
  #include <stdio.h>

  const char *grade(int score) {
      if (score < 0 || score > 100) {
          return "invalid";
      } else if (score >= 85) {
          return "A";
      } else if (score >= 70) {
          return "B";
      } else if (score >= 55) {
          return "C";
      } else {
          return "D";
      }
  }

  int main(void) {
      int scores[] = {92, 70, 69, 12, 101};
      for (int i = 0; i < 5; i++) {
          printf("%d -> %s\n", scores[i], grade(scores[i]));
      }
      int items = 0;
      if (!items) { // zero is false, so !0 is true
          printf("cart is empty\n");
      }
      return 0;
  }
  ''')),
  M('''
  ## The ternary operator

  `condition ? a : b` is an expression: it gives `a` when the condition is true and `b` otherwise. It is handy for picking a word or a small value; for anything with side effects, use a normal `if`.
  ''', '''
  ## Operator ternary

  `kondisi ? a : b` adalah ekspresi: menghasilkan `a` ketika kondisinya benar dan `b` jika tidak. Berguna untuk memilih kata atau nilai kecil; untuk apa pun yang punya efek samping, pakai `if` biasa.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      for (int n = 0; n <= 2; n++) {
          printf("%d item%s\n", n, n == 1 ? "" : "s");
      }
      int a = 7, b = 12;
      int larger = a > b ? a : b;
      printf("larger %d, %s\n", larger, larger % 2 == 0 ? "even" : "odd");
      int weight = 2300; // grams
      int fee = weight <= 1000 ? 10000 : weight <= 5000 ? 18000 : 30000;
      printf("fee %d\n", fee);
      return 0;
  }
  ''')),
  M('''
  Nested ternaries like the `fee` line read top to bottom, but more than two levels are better written as `if`/`else if`.

  ## switch

  `switch (value)` jumps to the `case` whose constant matches, or to `default`. Execution then continues **through the following cases** until a `break`: forgetting `break` is a common bug, but listing several cases together on purpose lets them share code. `switch` works on integers and characters only, not strings.
  ''', '''
  Ternary bersarang seperti baris `fee` dibaca dari atas ke bawah, tetapi lebih dari dua tingkat sebaiknya ditulis sebagai `if`/`else if`.

  ## switch

  `switch (nilai)` melompat ke `case` yang konstantanya cocok, atau ke `default`. Eksekusi lalu berlanjut **melewati case-case berikutnya** sampai bertemu `break`: lupa `break` adalah bug umum, tetapi menyusun beberapa case bersama secara sengaja membuat mereka berbagi kode. `switch` hanya bekerja untuk integer dan karakter, bukan string.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      const char *commands = "aqx?d";
      for (int i = 0; commands[i] != '\0'; i++) {
          char c = commands[i];
          switch (c) {
              case 'a':
              case 'd':
                  printf("%c: move\n", c);
                  break;
              case 'q':
                  printf("%c: quit\n", c);
                  break;
              case 'x':
                  printf("%c: delete, ", c);
                  // no break: falls through on purpose
              case '?':
                  printf("%c: show help\n", c);
                  break;
              default:
                  printf("%c: unknown\n", c);
          }
      }
      return 0;
  }
  ''')),
  M('''
  `'x'` prints its own text and then falls into the `'?'` case. Mark intentional fall-through with a comment so readers (and linters) know it is not a mistake. To branch on strings, use `if` with `strcmp`.
  ''', '''
  `'x'` mencetak teksnya sendiri lalu jatuh ke case `'?'`. Tandai fall-through yang disengaja dengan komentar agar pembaca (dan linter) tahu itu bukan kesalahan. Untuk bercabang berdasarkan string, pakai `if` dengan `strcmp`.
  '''),
], [
  Q(('Which values count as false in a C condition?', 'Nilai mana yang dianggap salah dalam kondisi C?'),
    [('Only `false`', 'Hanya `false`'), ('Zero (and NULL)', 'Nol (dan NULL)'), ('Negative numbers', 'Bilangan negatif')], 1,
    ('Everything else is true.', 'Selain itu dianggap benar.')),
  Q(('What happens in a switch case without `break`?', 'Apa yang terjadi pada case switch tanpa `break`?'),
    [('Execution continues into the next case', 'Eksekusi berlanjut ke case berikutnya'), ('Compile error', 'Error kompilasi'), ('The switch ends', 'Switch selesai')], 0,
    ('This is fall-through.', 'Ini disebut fall-through.')),
  Q(('Can you switch on a string?', 'Bisakah switch dipakai pada string?'),
    [('Yes', 'Ya'), ('No, only integer types like int and char', 'Tidak, hanya tipe integer seperti int dan char'), ('Only with const strings', 'Hanya dengan string const')], 1,
    ('Use if with strcmp.', 'Pakai if dengan strcmp.')),
  Q(('What does `n == 1 ? "" : "s"` produce for n = 3?', 'Apa hasil `n == 1 ? "" : "s"` untuk n = 3?'),
    [('`""`', '`""`'), ('`"s"`', '`"s"`'), ('`1`', '`1`')], 1,
    ('The condition is false, so the second value is chosen.', 'Kondisinya salah, jadi nilai kedua yang dipilih.')),
])

lesson(L, 'loops', ('Loops and repetition', 'Loop dan perulangan'),
  ('for loops with a counter, while and do-while, break and continue, nested loops, and common loop mistakes such as off-by-one errors.',
   'Loop for dengan penghitung, while dan do-while, break dan continue, loop bersarang, serta kesalahan loop yang umum seperti selisih satu.'),
  20, [
  M('''
  ## for

  `for (init; condition; step) { … }` is the workhorse: it initialises a counter, checks the condition before each turn, and runs the step after each turn. Declare the counter inside the `for` so it only exists in the loop. Arrays start at index 0, so a loop over `n` items runs while `i < n`.
  ''', '''
  ## for

  `for (init; kondisi; langkah) { … }` adalah pekerja utamanya: menginisialisasi penghitung, memeriksa kondisi sebelum setiap putaran, dan menjalankan langkah setelah setiap putaran. Deklarasikan penghitung di dalam `for` agar hanya ada di dalam loop. Array dimulai dari indeks 0, jadi loop atas `n` item berjalan selama `i < n`.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      for (int i = 0; i < 5; i++) {
          printf("%d ", i);
      }
      printf("\n");
      for (int i = 10; i > 0; i -= 3) {
          printf("%d ", i);
      }
      printf("\n");
      int prices[] = {12000, 5000, 18000, 7500};
      int n = sizeof prices / sizeof prices[0];
      int total = 0;
      for (int i = 0; i < n; i++) {
          total += prices[i];
      }
      printf("%d items, total %d, average %.1f\n", n, total, (double)total / n);
      return 0;
  }
  ''')),
  M('''
  `sizeof prices / sizeof prices[0]` computes the number of elements of an array declared in the same scope. It does **not** work on a pointer, such as an array passed to a function (lesson 9).

  ## while and do-while

  `while (condition)` repeats as long as the condition holds and is the natural choice when you do not know the number of turns in advance. `do { … } while (condition);` checks at the end, so the body runs at least once, which suits menus and retry prompts.
  ''', '''
  `sizeof prices / sizeof prices[0]` menghitung jumlah elemen array yang dideklarasikan di cakupan yang sama. Cara ini **tidak** berlaku untuk pointer, seperti array yang dikirim ke fungsi (pelajaran 9).

  ## while dan do-while

  `while (kondisi)` mengulang selama kondisinya terpenuhi dan menjadi pilihan alami ketika jumlah putarannya tidak diketahui sebelumnya. `do { … } while (kondisi);` memeriksa di akhir, sehingga badannya berjalan setidaknya sekali, cocok untuk menu dan permintaan ulang.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      int balance = 1000000, years = 0;
      while (balance < 2000000) {
          balance += balance * 7 / 100;
          years++;
      }
      printf("doubled after %d years: %d\n", years, balance);

      int n = 0;
      do {
          printf("runs once even though n is %d\n", n);
      } while (n > 0);

      int digits = 0, number = 90210;
      do {
          digits++;
          number /= 10;
      } while (number != 0);
      printf("%d digits\n", digits);
      return 0;
  }
  ''')),
  M('''
  Counting digits uses `do-while` so that the number `0` still counts as one digit.

  ## break, continue and nested loops

  `break` leaves the innermost loop immediately; `continue` skips to the next turn. In nested loops `break` only exits the inner one, so to stop everything use a flag, put the loops in a function and `return`, or (sparingly) `goto`.
  ''', '''
  Menghitung digit memakai `do-while` agar angka `0` tetap dihitung sebagai satu digit.

  ## break, continue, dan loop bersarang

  `break` langsung keluar dari loop terdalam; `continue` melompat ke putaran berikutnya. Di loop bersarang, `break` hanya keluar dari loop dalam, jadi untuk menghentikan semuanya pakai flag, taruh loop-nya di fungsi lalu `return`, atau (seperlunya) `goto`.
  '''),
  R(CF(r'''
  #include <stdbool.h>
  #include <stdio.h>

  int main(void) {
      for (int i = 1; i <= 10; i++) {
          if (i % 3 == 0) {
              continue; // skip multiples of 3
          }
          if (i > 8) {
              break;
          }
          printf("%d ", i);
      }
      printf("\n");

      for (int row = 1; row <= 3; row++) {
          for (int col = 1; col <= 4; col++) {
              printf("%4d", row * col);
          }
          printf("\n");
      }

      int grid[3][3] = {{1, 2, 3}, {4, 0, 6}, {7, 8, 9}};
      bool found = false;
      for (int r = 0; r < 3 && !found; r++) {
          for (int c = 0; c < 3; c++) {
              if (grid[r][c] == 0) {
                  printf("zero at row %d col %d\n", r, c);
                  found = true;
                  break;
              }
          }
      }
      return 0;
  }
  ''')),
  M('''
  The outer loop's condition `r < 3 && !found` is the flag pattern: once the inner loop sets `found`, the outer loop stops too.
  ''', '''
  Kondisi loop luar `r < 3 && !found` adalah pola flag: begitu loop dalam mengatur `found`, loop luar juga berhenti.
  '''),
], [
  Q(('How many times does `for (int i = 0; i < 5; i++)` run?', 'Berapa kali `for (int i = 0; i < 5; i++)` berjalan?'),
    [('4', '4'), ('5', '5'), ('6', '6')], 1,
    ('i takes 0, 1, 2, 3, 4.', 'i bernilai 0, 1, 2, 3, 4.')),
  Q(('When is do-while the right choice?', 'Kapan do-while menjadi pilihan yang tepat?'),
    [('When the body must run at least once', 'Ketika badannya harus berjalan setidaknya sekali'), ('Never', 'Tidak pernah'), ('For counting up', 'Untuk menghitung naik')], 0,
    ('The condition is checked at the end.', 'Kondisinya diperiksa di akhir.')),
  Q(('What does `break` inside an inner loop exit?', 'Dari mana `break` di dalam loop dalam keluar?'),
    [('Both loops', 'Kedua loop'), ('Only the inner loop', 'Hanya loop dalam'), ('The function', 'Fungsinya')], 1,
    ('Use a flag or return to stop the outer one.', 'Pakai flag atau return untuk menghentikan yang luar.')),
  Q(('Does `sizeof arr / sizeof arr[0]` work on an array parameter of a function?', 'Apakah `sizeof arr / sizeof arr[0]` berlaku untuk parameter array sebuah fungsi?'),
    [('Yes', 'Ya'), ('No, the parameter is really a pointer', 'Tidak, parameternya sebenarnya pointer'), ('Only for char arrays', 'Hanya untuk array char')], 1,
    ('Pass the length separately.', 'Kirim panjangnya secara terpisah.')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('Declaring and defining functions, prototypes, parameters passed by value, returning results through pointers, static local variables, recursion and the call stack.',
   'Mendeklarasikan dan mendefinisikan fungsi, prototipe, parameter yang dikirim berdasarkan nilai, mengembalikan hasil lewat pointer, variabel lokal static, rekursi, dan call stack.'),
  25, [
  M('''
  ## Defining a function

  A function has a return type, a name, typed parameters and a body: `int add(int a, int b) { return a + b; }`. `void` means it returns nothing; `(void)` in the parameter list means it takes nothing. A function must be declared before it is called, so either define it above `main` or write a **prototype** (the first line followed by `;`) at the top. Headers like `<stdio.h>` are mostly prototypes.
  ''', '''
  ## Mendefinisikan fungsi

  Fungsi punya tipe kembalian, nama, parameter bertipe, dan badan: `int add(int a, int b) { return a + b; }`. `void` berarti tidak mengembalikan apa pun; `(void)` di daftar parameter berarti tidak menerima apa pun. Fungsi harus dideklarasikan sebelum dipanggil, jadi definisikan di atas `main` atau tulis **prototipe** (baris pertamanya diikuti `;`) di bagian atas. Header seperti `<stdio.h>` sebagian besar berisi prototipe.
  '''),
  D('call-stack'),
  R(CF(r'''
  #include <stdio.h>

  double with_tax(double price, double rate); // prototype
  void print_line(const char *label, double value);

  int main(void) {
      print_line("tea", with_tax(5000, 0.11));
      print_line("rice", with_tax(12500, 0.11));
      return 0;
  }

  double with_tax(double price, double rate) {
      return price * (1 + rate);
  }

  void print_line(const char *label, double value) {
      printf("%-6s %10.2f\n", label, value);
  }
  ''')),
  M('''
  ## Pass by value

  C copies every argument into the function's parameter. Changing the parameter changes the copy, not the caller's variable. To let a function change a variable, pass its **address** with `&` and have the function take a pointer (`int *`); writing through `*p` changes the original. The same trick returns more than one result.
  ''', '''
  ## Pass by value

  C menyalin setiap argumen ke parameter fungsi. Mengubah parameter berarti mengubah salinannya, bukan variabel milik pemanggil. Agar fungsi bisa mengubah sebuah variabel, kirim **alamat**-nya dengan `&` dan buat fungsi menerima pointer (`int *`); menulis lewat `*p` mengubah aslinya. Trik yang sama dipakai untuk mengembalikan lebih dari satu hasil.
  '''),
  R(CF(r'''
  #include <stdio.h>

  void try_reset(int n) {
      n = 0; // changes the copy only
  }

  void reset(int *n) {
      *n = 0; // writes to the caller's variable
  }

  void min_max(const int *values, int count, int *lo, int *hi) {
      *lo = *hi = values[0];
      for (int i = 1; i < count; i++) {
          if (values[i] < *lo) {
              *lo = values[i];
          }
          if (values[i] > *hi) {
              *hi = values[i];
          }
      }
  }

  int main(void) {
      int score = 42;
      try_reset(score);
      printf("%d\n", score);
      reset(&score);
      printf("%d\n", score);

      int data[] = {7, 3, 9, 4};
      int lo, hi;
      min_max(data, 4, &lo, &hi);
      printf("min %d max %d\n", lo, hi);
      return 0;
  }
  ''')),
  M('''
  `const int *values` promises the function will not change the array, and the compiler enforces it.

  ## static locals and recursion

  A local variable marked `static` keeps its value between calls (it lives for the whole program but is visible only inside the function). A function may call itself: **recursion** fits problems that contain smaller copies of themselves. Each call gets its own frame on the call stack, so very deep recursion runs out of stack; prefer loops when a loop is just as clear.
  ''', '''
  `const int *values` menjanjikan bahwa fungsi tidak akan mengubah array-nya, dan compiler menegakkannya.

  ## Lokal static dan rekursi

  Variabel lokal bertanda `static` mempertahankan nilainya di antara pemanggilan (hidup sepanjang program tetapi hanya terlihat di dalam fungsi). Fungsi boleh memanggil dirinya sendiri: **rekursi** cocok untuk masalah yang berisi salinan lebih kecil dari dirinya. Setiap pemanggilan mendapat frame sendiri di call stack, sehingga rekursi yang sangat dalam kehabisan stack; utamakan loop ketika loop sama jelasnya.
  '''),
  R(CF(r'''
  #include <stdio.h>

  int next_ticket(void) {
      static int counter = 0; // initialised once
      counter++;
      return counter;
  }

  long long factorial(int n) {
      if (n <= 1) {
          return 1; // base case stops the recursion
      }
      return n * factorial(n - 1);
  }

  int gcd(int a, int b) {
      return b == 0 ? a : gcd(b, a % b);
  }

  int main(void) {
      printf("%d %d %d\n", next_ticket(), next_ticket(), next_ticket());
      printf("%lld %lld\n", factorial(5), factorial(20));
      printf("%d\n", gcd(84, 36));
      return 0;
  }
  ''')),
  M('''
  C does not specify the order in which function arguments are evaluated: clang (used here) runs the three `next_ticket()` calls left to right, while gcc usually prints `3 2 1`. When calls have side effects, make them in separate statements. `factorial(20)` needs `long long`: it is about 2.4 × 10¹⁸.
  ''', '''
  C tidak menentukan urutan evaluasi argumen fungsi: clang (yang dipakai di sini) menjalankan tiga pemanggilan `next_ticket()` dari kiri ke kanan, sedangkan gcc biasanya mencetak `3 2 1`. Ketika pemanggilan punya efek samping, lakukan di pernyataan terpisah. `factorial(20)` butuh `long long`: nilainya sekitar 2,4 × 10¹⁸.
  '''),
], [
  Q(('What is a function prototype?', 'Apa itu prototipe fungsi?'),
    [('A declaration of the signature, ending with `;`', 'Deklarasi signature yang diakhiri `;`'), ('A draft function', 'Fungsi coretan'), ('A macro', 'Macro')], 0,
    ('It lets you call a function defined later.', 'Ia memungkinkanmu memanggil fungsi yang didefinisikan belakangan.')),
  Q(('Can a function change its caller\'s `int` passed as `f(x)`?', 'Bisakah fungsi mengubah `int` milik pemanggil yang dikirim sebagai `f(x)`?'),
    [('Yes', 'Ya'), ('No, it gets a copy; pass `&x` instead', 'Tidak, ia mendapat salinan; kirim `&x` sebagai gantinya'), ('Only if x is global', 'Hanya jika x global')], 1,
    ('C is pass by value.', 'C bersifat pass by value.')),
  Q(('What does `static int counter = 0;` inside a function do?', 'Apa yang dilakukan `static int counter = 0;` di dalam fungsi?'),
    [('Resets counter on every call', 'Mengatur ulang counter setiap pemanggilan'), ('Keeps counter\'s value between calls', 'Mempertahankan nilai counter di antara pemanggilan'), ('Makes it a constant', 'Menjadikannya konstanta')], 1,
    ('Initialised once, lives for the whole program.', 'Diinisialisasi sekali, hidup sepanjang program.')),
  Q(('What stops a recursive function?', 'Apa yang menghentikan fungsi rekursif?'),
    [('A base case that returns without recursing', 'Kasus dasar yang kembali tanpa rekursi'), ('The compiler', 'Compiler'), ('Nothing', 'Tidak ada')], 0,
    ('Without it the stack overflows.', 'Tanpanya stack meluap.')),
])
