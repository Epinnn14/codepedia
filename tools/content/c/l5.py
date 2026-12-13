import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'c'

lesson(L, 'memory', ('Memory, references and copying', 'Memori, referensi, dan penyalinan'),
  ('Addresses and pointers, the stack and the heap, malloc and free, pointer arithmetic, shallow versus deep copies of structs, and the classic memory bugs: leaks, dangling pointers and double free.',
   'Alamat dan pointer, stack dan heap, malloc dan free, aritmetika pointer, salinan dangkal versus dalam dari struct, dan bug memori klasik: kebocoran, dangling pointer, dan double free.'),
  35, [
  M('''
  ## Addresses and pointers

  Every variable lives at an address in memory. `&x` gives that address, and a **pointer** variable stores it: `int *p = &x;`. Reading or writing `*p` (dereferencing) works on `x` itself. A pointer that points nowhere should be `NULL`. Pointers are how C passes large data without copying, lets functions change their arguments, and manages heap memory.
  ''', '''
  ## Alamat dan pointer

  Setiap variabel tinggal di sebuah alamat di memori. `&x` memberi alamat itu, dan variabel **pointer** menyimpannya: `int *p = &x;`. Membaca atau menulis `*p` (dereferensi) bekerja pada `x` itu sendiri. Pointer yang tidak menunjuk ke mana pun sebaiknya `NULL`. Pointer adalah cara C mengirim data besar tanpa menyalin, membiarkan fungsi mengubah argumennya, dan mengelola memori heap.
  '''),
  D('names-objects'),
  R(CF(r'''
  #include <stdio.h>

  int main(void) {
      int x = 10;
      int *p = &x;
      *p = 25; // changes x
      printf("x=%d *p=%d same address: %d\n", x, *p, p == &x);

      int a[4] = {10, 20, 30, 40};
      int *q = a; // an array name becomes a pointer to its first element
      printf("%d %d %d\n", *q, *(q + 2), q[3]);
      q++;
      printf("after q++: %d, moved %td element(s), %zu bytes\n", *q, q - a, (q - a) * sizeof *q);

      int *nothing = NULL;
      if (nothing == NULL) {
          printf("check for NULL before using a pointer\n");
      }
      return 0;
  }
  ''')),
  M('''
  **Pointer arithmetic** counts in elements, not bytes: `q + 2` skips two ints. `q[3]` is just shorthand for `*(q + 3)`, which is why arrays and pointers feel interchangeable.

  ## Stack and heap

  Local variables live on the **stack**: they are created when the function starts and vanish when it returns, so never return the address of a local. Memory from `malloc` lives on the **heap** until you `free` it, so it can outlive the function that created it. Every `malloc` needs exactly one `free`; forgetting it is a **leak**, freeing twice or using memory after `free` is undefined behaviour.
  ''', '''
  **Aritmetika pointer** menghitung dalam elemen, bukan byte: `q + 2` melewati dua int. `q[3]` hanyalah singkatan `*(q + 3)`, itulah sebabnya array dan pointer terasa bisa saling menggantikan.

  ## Stack dan heap

  Variabel lokal tinggal di **stack**: dibuat ketika fungsi dimulai dan hilang ketika fungsi kembali, jadi jangan pernah mengembalikan alamat variabel lokal. Memori dari `malloc` tinggal di **heap** sampai kamu `free`, sehingga bisa hidup lebih lama dari fungsi yang membuatnya. Setiap `malloc` butuh tepat satu `free`; melupakannya adalah **kebocoran**, membebaskan dua kali atau memakai memori setelah `free` adalah undefined behaviour.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <stdlib.h>
  #include <string.h>

  char *repeat(const char *word, int times) {
      size_t len = strlen(word);
      char *out = malloc(len * times + 1); // heap: survives the return
      if (out == NULL) {
          return NULL;
      }
      out[0] = '\0';
      for (int i = 0; i < times; i++) {
          strcat(out, word);
      }
      return out;
  }

  /* WRONG: returns the address of a local that dies with the function
  char *broken(void) {
      char buf[16] = "temporary";
      return buf;
  }
  */

  int main(void) {
      char *s = repeat("na", 4);
      printf("%s (%zu chars)\n", s, strlen(s));
      free(s);
      s = NULL; // the pointer would dangle otherwise

      int *counts = calloc(5, sizeof *counts); // like malloc, but zero-filled
      counts[2] = 7;
      for (int i = 0; i < 5; i++) {
          printf("%d ", counts[i]);
      }
      printf("\n");
      free(counts);
      return 0;
  }
  ''')),
  M('''
  Setting a pointer to `NULL` right after `free` turns a later accidental use into an obvious `NULL` check instead of a silent read of recycled memory. Tools such as Valgrind and AddressSanitizer (`-fsanitize=address`) find leaks and use-after-free on a desktop.

  ## Shallow and deep copies

  Assigning a struct copies its fields. If a field is a pointer, only the **address** is copied, so both structs now share the same heap buffer: a **shallow copy**. Changing the text through one changes it for both, and freeing both is a double free. A **deep copy** allocates a new buffer and copies the contents.
  ''', '''
  Mengatur pointer menjadi `NULL` tepat setelah `free` mengubah pemakaian tak sengaja di kemudian hari menjadi pemeriksaan `NULL` yang jelas, bukan pembacaan diam-diam atas memori yang sudah didaur ulang. Alat seperti Valgrind dan AddressSanitizer (`-fsanitize=address`) menemukan kebocoran dan use-after-free di desktop.

  ## Salinan dangkal dan dalam

  Memberikan struct menyalin field-field-nya. Jika sebuah field berupa pointer, hanya **alamat**-nya yang tersalin, sehingga kedua struct kini berbagi buffer heap yang sama: **salinan dangkal**. Mengubah teks lewat salah satunya mengubahnya untuk keduanya, dan membebaskan keduanya adalah double free. **Salinan dalam** mengalokasikan buffer baru dan menyalin isinya.
  '''),
  D('shallow-copy'),
  R(CF(r'''
  #include <stdio.h>
  #include <stdlib.h>
  #include <string.h>

  typedef struct {
      int id;
      char *name; // owned heap string
  } User;

  char *dup_string(const char *s) {
      char *copy = malloc(strlen(s) + 1);
      if (copy) {
          strcpy(copy, s);
      }
      return copy;
  }

  User user_copy(const User *u) { // deep copy
      User c = *u;
      c.name = dup_string(u->name);
      return c;
  }

  int main(void) {
      User a = {1, dup_string("sari")};
      User shallow = a;           // shares a.name
      User deep = user_copy(&a);  // owns its own buffer

      a.name[0] = 'S';
      printf("a=%s shallow=%s deep=%s\n", a.name, shallow.name, deep.name);
      printf("shallow shares the buffer: %d, deep does: %d\n", shallow.name == a.name, deep.name == a.name);

      free(a.name); // frees the shared buffer once
      free(deep.name);
      // free(shallow.name); would be a double free
      return 0;
  }
  ''')),
  M('''
  Decide who **owns** each heap buffer and document it: the owner frees it, everyone else only borrows. That single rule prevents leaks, double frees and dangling pointers, and it is exactly what Rust's compiler checks for you.
  ''', '''
  Tentukan siapa yang **memiliki** setiap buffer heap dan dokumentasikan: pemiliknya yang membebaskan, yang lain hanya meminjam. Satu aturan itu mencegah kebocoran, double free, dan dangling pointer, dan itulah yang diperiksa compiler Rust untukmu.
  '''),
], [
  Q(('What does `*p = 5;` do when `p = &x`?', 'Apa yang dilakukan `*p = 5;` ketika `p = &x`?'),
    [('Sets x to 5', 'Mengatur x menjadi 5'), ('Sets p to 5', 'Mengatur p menjadi 5'), ('Nothing', 'Tidak ada')], 0,
    ('Dereferencing writes to the pointed-to variable.', 'Dereferensi menulis ke variabel yang ditunjuk.')),
  Q(('Why must you not return the address of a local array?', 'Mengapa alamat array lokal tidak boleh dikembalikan?'),
    [('The local disappears when the function returns', 'Variabel lokal hilang ketika fungsi kembali'), ('It is too slow', 'Terlalu lambat'), ('Arrays cannot be returned', 'Array tidak bisa dikembalikan')], 0,
    ('Use malloc or let the caller pass a buffer.', 'Pakai malloc atau biarkan pemanggil mengirim buffer.')),
  Q(('What does `q + 2` mean for an `int *q`?', 'Apa arti `q + 2` untuk `int *q`?'),
    [('Two bytes further', 'Dua byte lebih jauh'), ('Two ints further', 'Dua int lebih jauh'), ('The value plus 2', 'Nilainya ditambah 2')], 1,
    ('Pointer arithmetic counts elements.', 'Aritmetika pointer menghitung elemen.')),
  Q(('What does assigning a struct with a `char *` field copy?', 'Apa yang tersalin saat memberikan struct dengan field `char *`?'),
    [('The whole string', 'Seluruh string'), ('Only the pointer, so both share the string', 'Hanya pointer-nya, jadi keduanya berbagi string'), ('Nothing', 'Tidak ada')], 1,
    ('Write a deep-copy function when you need independence.', 'Tulis fungsi salinan dalam ketika butuh kemandirian.')),
])

lesson(L, 'concurrency', ('Concurrency and async', 'Konkurensi dan async'),
  ('Threads with pthreads or C11 threads, mutexes and data races, atomics, and cooperative multitasking with a hand-written event loop, the model behind async I/O.',
   'Thread dengan pthreads atau thread C11, mutex dan data race, atomik, serta multitasking kooperatif dengan event loop buatan sendiri, model di balik I/O async.'),
  30, [
  M('''
  ## Threads in C

  Standard C (since C11) has `<threads.h>` and `<stdatomic.h>`, and POSIX systems have the more widely used **pthreads** (`<pthread.h>`). A thread runs a function alongside `main`; threads share all global and heap memory. When two threads touch the same data and at least one writes, you have a **data race**, which is undefined behaviour; protect shared data with a **mutex** or use atomic operations.

  This page runs C as WebAssembly with **one thread**, so `pthread_create` fails here. The thread examples are code to read and run with `cc -pthread` on a desktop; the runnable ones show atomics and a single-threaded event loop.
  ''', '''
  ## Thread di C

  C standar (sejak C11) punya `<threads.h>` dan `<stdatomic.h>`, dan sistem POSIX punya **pthreads** (`<pthread.h>`) yang lebih banyak dipakai. Sebuah thread menjalankan fungsi berdampingan dengan `main`; thread-thread berbagi semua memori global dan heap. Ketika dua thread menyentuh data yang sama dan setidaknya satu menulis, terjadilah **data race**, yang merupakan undefined behaviour; lindungi data bersama dengan **mutex** atau pakai operasi atomik.

  Halaman ini menjalankan C sebagai WebAssembly dengan **satu thread**, jadi `pthread_create` gagal di sini. Contoh thread adalah kode untuk dibaca dan dijalankan dengan `cc -pthread` di desktop; contoh yang bisa dijalankan menunjukkan atomik dan event loop satu thread.
  '''),
  S(CF(r'''
  #include <pthread.h>
  #include <stdio.h>

  static long counter = 0;
  static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

  void *work(void *arg) {
      int times = *(int *)arg;
      for (int i = 0; i < times; i++) {
          pthread_mutex_lock(&lock); // only one thread at a time past this line
          counter++;
          pthread_mutex_unlock(&lock);
      }
      return NULL;
  }

  int main(void) {
      pthread_t threads[4];
      int times = 100000;
      for (int i = 0; i < 4; i++) {
          pthread_create(&threads[i], NULL, work, &times);
      }
      for (int i = 0; i < 4; i++) {
          pthread_join(threads[i], NULL); // wait for each one
      }
      printf("%ld\n", counter); // always 400000; without the mutex, often less
      return 0;
  }
  ''')),
  M('''
  `counter++` is really read, add, write. Without the mutex two threads can read the same old value and one increment is lost. `pthread_join` waits for a thread to finish, like awaiting a task.

  ## Atomics

  For a single counter or flag, an **atomic** variable is simpler and faster than a mutex: `atomic_fetch_add` does the read, add and write as one indivisible step. Atomics work on one thread too, so this example runs here.
  ''', '''
  `counter++` sebenarnya adalah baca, tambah, tulis. Tanpa mutex, dua thread bisa membaca nilai lama yang sama dan satu penambahan hilang. `pthread_join` menunggu sebuah thread selesai, seperti menunggu sebuah task.

  ## Atomik

  Untuk satu penghitung atau flag, variabel **atomik** lebih sederhana dan lebih cepat daripada mutex: `atomic_fetch_add` melakukan baca, tambah, dan tulis sebagai satu langkah yang tidak terbagi. Atomik juga bekerja di satu thread, jadi contoh ini berjalan di sini.
  '''),
  R(CF(r'''
  #include <stdatomic.h>
  #include <stdbool.h>
  #include <stdio.h>

  static atomic_int visits = 0;
  static atomic_bool shutting_down = false;

  void handle_request(const char *path) {
      if (atomic_load(&shutting_down)) {
          printf("%s: refused, shutting down\n", path);
          return;
      }
      int n = atomic_fetch_add(&visits, 1) + 1; // returns the old value
      printf("%s: visit #%d\n", path, n);
  }

  int main(void) {
      handle_request("/home");
      handle_request("/shop");
      atomic_store(&shutting_down, true);
      handle_request("/cart");
      printf("total %d\n", atomic_load(&visits));
      return 0;
  }
  ''')),
  M('''
  ## Cooperative tasks and event loops

  Many programs wait more than they compute: for the network, the disk or the user. Instead of one thread per job, an **event loop** keeps a list of tasks and lets each one run a small step, then moves to the next. Each task remembers where it was in its own struct (a **state machine**). Node.js, Python's asyncio and servers like nginx work this way, with the operating system telling the loop which tasks can make progress.
  ''', '''
  ## Task kooperatif dan event loop

  Banyak program lebih banyak menunggu daripada menghitung: menunggu jaringan, disk, atau pengguna. Alih-alih satu thread per pekerjaan, **event loop** menyimpan daftar task dan membiarkan setiap task menjalankan satu langkah kecil, lalu pindah ke task berikutnya. Setiap task mengingat posisinya di struct miliknya sendiri (**state machine**). Node.js, asyncio di Python, dan server seperti nginx bekerja dengan cara ini, dengan sistem operasi memberi tahu loop task mana yang bisa maju.
  '''),
  D('event-loop'),
  R(CF(r'''
  #include <stdbool.h>
  #include <stdio.h>

  typedef struct {
      const char *name;
      int step;     // where this task is
      int steps;    // how many steps it needs
      int wait;     // ticks to wait before the next step (pretend I/O)
      int delay;
  } Task;

  bool task_poll(Task *t, int tick) { // runs one step if ready; returns true when finished
      if (t->wait > 0) {
          t->wait--;
          return false;
      }
      t->step++;
      printf("tick %d: %s step %d/%d\n", tick, t->name, t->step, t->steps);
      t->wait = t->delay;
      return t->step == t->steps;
  }

  int main(void) {
      Task tasks[] = {{"download", 0, 3, 0, 1}, {"resize", 0, 2, 0, 0}, {"email", 0, 1, 2, 0}};
      int n = 3, done = 0;
      bool finished[3] = {false};
      for (int tick = 1; done < n; tick++) {
          for (int i = 0; i < n; i++) {
              if (!finished[i] && task_poll(&tasks[i], tick)) {
                  finished[i] = true;
                  done++;
                  printf("        %s done\n", tasks[i].name);
              }
          }
      }
      return 0;
  }
  ''')),
  M('''
  The three tasks interleave on one thread: while `download` "waits", the others run. Nothing ever needs a lock, because only one task runs at a time and each step finishes before the next begins. The trade-off: a task that computes for a long time without returning blocks all the others.
  ''', '''
  Ketiga task saling berselang-seling di satu thread: selagi `download` "menunggu", yang lain berjalan. Tidak ada yang butuh lock, karena hanya satu task yang berjalan pada satu waktu dan setiap langkah selesai sebelum langkah berikutnya dimulai. Kompromi: task yang menghitung lama tanpa kembali akan menghalangi semua task lain.
  '''),
], [
  Q(('What is a data race?', 'Apa itu data race?'),
    [('Two threads accessing the same data, at least one writing, without synchronisation', 'Dua thread mengakses data yang sama, setidaknya satu menulis, tanpa sinkronisasi'), ('A fast algorithm', 'Algoritma cepat'), ('A compile error', 'Error kompilasi')], 0,
    ('It is undefined behaviour in C.', 'Itu undefined behaviour di C.')),
  Q(('Why can `counter++` lose updates between threads?', 'Mengapa `counter++` bisa kehilangan pembaruan antar thread?'),
    [('It is a read, an add and a write that can interleave', 'Ia terdiri dari baca, tambah, dan tulis yang bisa saling menyela'), ('Integers are slow', 'Integer lambat'), ('It never does', 'Tidak pernah')], 0,
    ('A mutex or an atomic fixes it.', 'Mutex atau atomik memperbaikinya.')),
  Q(('What does `pthread_join` do?', 'Apa yang dilakukan `pthread_join`?'),
    [('Waits for a thread to finish', 'Menunggu sebuah thread selesai'), ('Starts a thread', 'Memulai thread'), ('Merges two threads', 'Menggabungkan dua thread')], 0,
    ('Like awaiting a task.', 'Seperti menunggu sebuah task.')),
  Q(('Why does the event loop need no locks?', 'Mengapa event loop tidak butuh lock?'),
    [('Only one task runs at a time, each step finishes before the next', 'Hanya satu task yang berjalan pada satu waktu, setiap langkah selesai sebelum yang berikutnya'), ('Locks are slow', 'Lock lambat'), ('It uses atomics', 'Ia memakai atomik')], 0,
    ('Cooperative, not preemptive.', 'Kooperatif, bukan preemptif.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('assert, a tiny test framework built from macros, testing edge cases, compiler warnings and sanitizers as early bug finders, and printf debugging with __func__ and __LINE__.',
   'assert, framework tes kecil yang dibangun dari macro, menguji kasus tepi, warning compiler dan sanitizer sebagai penemu bug dini, serta debugging dengan printf memakai __func__ dan __LINE__.'),
  25, [
  M('''
  ## Testing in C

  C has no built-in test runner, so projects either use a library (Unity, CMocka, Check, criterion) or a handful of macros. The core idea is the same everywhere: call a function with known inputs, compare the result with the expected value, and report the file and line when they differ. Keep logic in functions that take inputs and return outputs (no printing inside), so they are easy to test.
  ''', '''
  ## Testing di C

  C tidak punya test runner bawaan, jadi proyek memakai pustaka (Unity, CMocka, Check, criterion) atau segelintir macro. Gagasan intinya sama di mana-mana: panggil fungsi dengan input yang diketahui, bandingkan hasilnya dengan nilai yang diharapkan, dan laporkan file serta barisnya ketika berbeda. Simpan logika di fungsi yang menerima input dan mengembalikan output (tanpa mencetak di dalamnya), agar mudah diuji.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <string.h>

  static int tests_run = 0, tests_failed = 0;

  #define CHECK_EQ_INT(got, want)                                                                \
      do {                                                                                       \
          int g_ = (got), w_ = (want);                                                           \
          tests_run++;                                                                           \
          if (g_ != w_) {                                                                        \
              tests_failed++;                                                                    \
              printf("FAIL %s:%d: %s is %d, want %d\n", __func__, __LINE__, #got, g_, w_);       \
          }                                                                                      \
      } while (0)

  int discount(int price, int percent) {
      return price - price * percent / 100;
  }

  int count_vowels(const char *s) {
      int n = 0;
      for (; *s; s++) {
          n += strchr("aeiou", *s) != NULL;
      }
      return n;
  }

  void test_discount(void) {
      CHECK_EQ_INT(discount(50000, 10), 45000);
      CHECK_EQ_INT(discount(1000, 0), 1000);
      CHECK_EQ_INT(discount(999, 50), 499);
  }

  void test_vowels(void) {
      CHECK_EQ_INT(count_vowels("rendang"), 2);
      CHECK_EQ_INT(count_vowels(""), 0);
      CHECK_EQ_INT(count_vowels("AIR"), 2);
  }

  int main(void) {
      test_discount();
      test_vowels();
      printf("%d run, %d failed\n", tests_run, tests_failed);
      return tests_failed != 0;
  }
  ''')),
  M('''
  Two tests fail, and each tells you exactly where and why. `discount(999, 50)` gives 500 because integer division rounds the discount `999 * 50 / 100` down to 499 before subtracting it, so the expectation of 499 was wrong; `count_vowels("AIR")` gives 0 because `strchr` is case-sensitive, so the code is wrong. A failing test always means one of the two, and the message helps you decide which. `#got` turns the expression into a string, and `do { … } while (0)` makes the macro behave like one statement.

  ## Let the tools find bugs early

  - Compile with warnings on: `cc -Wall -Wextra -Werror` catches unused variables, wrong `printf` formats, missing returns and `if (x = 0)`.
  - **Sanitizers** add run-time checks on a desktop: `-fsanitize=address` reports out-of-bounds access, use-after-free and leaks with a stack trace; `-fsanitize=undefined` reports signed overflow and bad shifts.
  - A debugger (`gdb`, `lldb`) stops at a crash and shows the call stack and variables.
  ''', '''
  Dua tes gagal, dan masing-masing memberi tahu dengan tepat di mana dan mengapa. `discount(999, 50)` menghasilkan 500 karena pembagian bilangan bulat membulatkan potongan `999 * 50 / 100` ke bawah menjadi 499 sebelum dikurangkan, jadi harapan 499 itulah yang salah; `count_vowels("AIR")` menghasilkan 0 karena `strchr` membedakan huruf besar kecil, jadi kodenya yang salah. Tes yang gagal selalu berarti salah satu dari keduanya, dan pesannya membantumu memutuskan yang mana. `#got` mengubah ekspresi menjadi string, dan `do { … } while (0)` membuat macro berperilaku seperti satu pernyataan.

  ## Biarkan perkakas menemukan bug lebih awal

  - Kompilasi dengan warning menyala: `cc -Wall -Wextra -Werror` menangkap variabel yang tidak dipakai, format `printf` yang salah, return yang hilang, dan `if (x = 0)`.
  - **Sanitizer** menambahkan pemeriksaan saat berjalan di desktop: `-fsanitize=address` melaporkan akses di luar batas, use-after-free, dan kebocoran beserta stack trace; `-fsanitize=undefined` melaporkan overflow bertanda dan shift yang salah.
  - Debugger (`gdb`, `lldb`) berhenti saat crash dan menampilkan call stack serta variabel.
  '''),
  S('''
  $ cc -Wall -Wextra -g -fsanitize=address,undefined main.c -o main && ./main
  ==4211==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x602000000014
  WRITE of size 4 at 0x602000000014 thread T0
      #0 0x4011d6 in fill main.c:7
      #1 0x401243 in main main.c:13
  ''', 'text'),
  M('''
  ## printf debugging

  Printing values at key points is still the fastest way to understand a misbehaving loop. Print to `stderr` so it does not mix with real output, and include `__func__` and `__LINE__` so you know where each line came from. A small macro that you can switch off keeps these prints out of release builds.
  ''', '''
  ## Debugging dengan printf

  Mencetak nilai di titik-titik penting tetap menjadi cara tercepat memahami loop yang berperilaku aneh. Cetak ke `stderr` agar tidak bercampur dengan output sebenarnya, dan sertakan `__func__` serta `__LINE__` agar kamu tahu dari mana setiap baris berasal. Macro kecil yang bisa dimatikan menjauhkan cetakan ini dari build rilis.
  '''),
  R(CF(r'''
  #include <stdio.h>

  #define DEBUG 1
  #if DEBUG
  #define TRACE(...) (fprintf(stderr, "[%s:%d] ", __func__, __LINE__), fprintf(stderr, __VA_ARGS__))
  #else
  #define TRACE(...) ((void)0)
  #endif

  int digit_sum(int n) {
      int sum = 0;
      while (n > 0) {
          TRACE("n=%d sum=%d\n", n, sum);
          sum += n % 10;
          n /= 10;
      }
      return sum;
  }

  int main(void) {
      printf("digit sum of 4096 is %d\n", digit_sum(4096));
      return 0;
  }
  ''')),
  M('''
  Setting `DEBUG` to 0 turns every `TRACE` into nothing, with no cost at run time. The trace lines appear after the result here because standard error is shown after standard output.
  ''', '''
  Mengatur `DEBUG` menjadi 0 mengubah setiap `TRACE` menjadi kosong, tanpa biaya saat berjalan. Baris trace muncul setelah hasilnya di sini karena standard error ditampilkan setelah standard output.
  '''),
], [
  Q(('Does standard C include a unit-test framework?', 'Apakah C standar menyertakan framework unit test?'),
    [('Yes', 'Ya'), ('No, use a library or a few macros', 'Tidak, pakai pustaka atau beberapa macro'), ('Only assert.h is enough for reports', 'Hanya assert.h yang cukup untuk laporan')], 1,
    ('Unity, CMocka and Check are common.', 'Unity, CMocka, dan Check umum dipakai.')),
  Q(('What does `#got` do inside a macro?', 'Apa yang dilakukan `#got` di dalam macro?'),
    [('Turns the argument\'s source text into a string', 'Mengubah teks sumber argumennya menjadi string'), ('Comments it out', 'Menjadikannya komentar'), ('Counts it', 'Menghitungnya')], 0,
    ('It prints the expression that failed.', 'Ia mencetak ekspresi yang gagal.')),
  Q(('What does `-fsanitize=address` catch?', 'Apa yang ditangkap `-fsanitize=address`?'),
    [('Out-of-bounds access, use-after-free and leaks', 'Akses di luar batas, use-after-free, dan kebocoran'), ('Syntax errors', 'Error sintaks'), ('Slow code', 'Kode yang lambat')], 0,
    ('It adds checks at run time.', 'Ia menambahkan pemeriksaan saat berjalan.')),
  Q(('Why print debug lines to stderr?', 'Mengapa mencetak baris debug ke stderr?'),
    [('They stay separate from the real output', 'Agar tetap terpisah dari output sebenarnya'), ('stderr is faster', 'stderr lebih cepat'), ('stdout cannot print numbers', 'stdout tidak bisa mencetak angka')], 0,
    ('Programs reading your output are not confused.', 'Program yang membaca outputmu tidak bingung.')),
])

lesson(L, 'idioms', ('Idioms and style', 'Idiom dan gaya'),
  ('const correctness, size_t for sizes, sizeof *ptr, designated initialisers and compound literals, enums over magic numbers, checking every return value, bounded string functions, and naming.',
   'const correctness, size_t untuk ukuran, sizeof *ptr, designated initializer dan compound literal, enum sebagai ganti angka ajaib, memeriksa setiap nilai kembalian, fungsi string yang berbatas, dan penamaan.'),
  25, [
  M('''
  ## Small habits that prevent big bugs

  - Use `const` for everything a function only reads: `const char *name`, `const Item *items`.
  - Use `size_t` for sizes, counts and indexes; it is what `sizeof` and `strlen` return.
  - Write `malloc(n * sizeof *p)` instead of repeating the type: it stays correct if the type changes.
  - Use `snprintf` and `strncat` with the buffer size, never `gets`, and avoid `strcpy` into fixed buffers.
  - Check every return value that can signal failure.
  ''', '''
  ## Kebiasaan kecil yang mencegah bug besar

  - Pakai `const` untuk semua yang hanya dibaca fungsi: `const char *name`, `const Item *items`.
  - Pakai `size_t` untuk ukuran, jumlah, dan indeks; itulah yang dikembalikan `sizeof` dan `strlen`.
  - Tulis `malloc(n * sizeof *p)` alih-alih mengulang tipenya: tetap benar jika tipenya berubah.
  - Pakai `snprintf` dan `strncat` dengan ukuran buffer, jangan pernah `gets`, dan hindari `strcpy` ke buffer berukuran tetap.
  - Periksa setiap nilai kembalian yang bisa menandakan kegagalan.
  '''),
  R(CF(r'''
  #include <stdio.h>
  #include <stdlib.h>

  typedef struct {
      const char *name;
      int qty;
      long price;
  } Line;

  long total(const Line *lines, size_t n) { // const: only reads
      long sum = 0;
      for (size_t i = 0; i < n; i++) {
          sum += lines[i].qty * lines[i].price;
      }
      return sum;
  }

  int main(void) {
      Line cart[] = {
          {.name = "tea", .qty = 2, .price = 5000},
          {.name = "cake", .qty = 1, .price = 18000},
          {.name = "rice", .price = 12000}, // qty defaults to 0
      };
      size_t n = sizeof cart / sizeof cart[0];
      printf("%zu lines, total %ld\n", n, total(cart, n));

      Line *copy = malloc(n * sizeof *copy); // sizeof *copy follows the pointer's type
      if (copy == NULL) {
          fprintf(stderr, "out of memory\n");
          return 1;
      }
      for (size_t i = 0; i < n; i++) {
          copy[i] = cart[i];
      }
      copy[2].qty = 3;
      printf("copy total %ld\n", total(copy, n));
      printf("compound literal total %ld\n", total((Line[]){{"water", 4, 3000}}, 1));
      free(copy);
      return 0;
  }
  ''')),
  M('''
  **Designated initialisers** (`.qty = 2`) name each field, so adding a field to the struct does not silently shift values, and missing fields become zero. A **compound literal** like `(Line[]){…}` creates an unnamed array right where it is needed.

  ## Names instead of magic numbers

  An `enum` gives names to related integer constants, `static const` gives a typed name to a single value, and a `switch` over an enum lets the compiler warn when a case is missing (`-Wswitch`). Group related state into a struct rather than passing many loose parameters.
  ''', '''
  **Designated initializer** (`.qty = 2`) menamai setiap field, sehingga menambah field ke struct tidak diam-diam menggeser nilai, dan field yang tidak disebut menjadi nol. **Compound literal** seperti `(Line[]){…}` membuat array tanpa nama tepat di tempat yang membutuhkannya.

  ## Nama sebagai ganti angka ajaib

  `enum` memberi nama pada konstanta integer yang berkaitan, `static const` memberi nama bertipe untuk satu nilai, dan `switch` atas enum memungkinkan compiler memperingatkan ketika ada case yang hilang (`-Wswitch`). Kelompokkan state yang berkaitan ke dalam struct alih-alih mengirim banyak parameter lepas.
  '''),
  R(CF(r'''
  #include <stdbool.h>
  #include <stdio.h>

  typedef enum { SIZE_SMALL, SIZE_MEDIUM, SIZE_LARGE, SIZE_COUNT } CupSize;

  static const int PRICES[SIZE_COUNT] = {
      [SIZE_SMALL] = 15000,
      [SIZE_MEDIUM] = 20000,
      [SIZE_LARGE] = 26000,
  };
  static const char *const NAMES[SIZE_COUNT] = {"small", "medium", "large"};

  typedef struct {
      CupSize size;
      bool extra_shot;
      int sugar_level; // 0 to 3
  } Coffee;

  int coffee_price(const Coffee *c) {
      return PRICES[c->size] + (c->extra_shot ? 6000 : 0);
  }

  int main(void) {
      Coffee orders[] = {
          {.size = SIZE_MEDIUM},
          {.size = SIZE_LARGE, .extra_shot = true, .sugar_level = 1},
      };
      for (size_t i = 0; i < sizeof orders / sizeof orders[0]; i++) {
          const Coffee *c = &orders[i];
          printf("%-6s shot:%d sugar:%d -> %d\n", NAMES[c->size], c->extra_shot, c->sugar_level, coffee_price(c));
      }
      return 0;
  }
  ''')),
  M('''
  Indexing the tables with `[SIZE_SMALL] = …` keeps names and prices in step, and `SIZE_COUNT` as the last enum value gives the table size for free.

  ## Style

  - Format with a tool (`clang-format`) and let it settle style debates.
  - `snake_case` for functions and variables, `UPPER_CASE` for macros and enum constants, a module prefix (`money_`, `order_`) for public names.
  - Keep functions short, give each one clear ownership rules for any pointers it returns, and document them in the header.
  - Compile with `-Wall -Wextra`, and read every warning.
  ''', '''
  Mengindeks tabel dengan `[SIZE_SMALL] = …` menjaga nama dan harga tetap selaras, dan `SIZE_COUNT` sebagai nilai enum terakhir memberi ukuran tabel secara gratis.

  ## Gaya

  - Format dengan alat (`clang-format`) dan biarkan ia menyelesaikan perdebatan gaya.
  - `snake_case` untuk fungsi dan variabel, `UPPER_CASE` untuk macro dan konstanta enum, awalan modul (`money_`, `order_`) untuk nama publik.
  - Jaga fungsi tetap pendek, beri setiap fungsi aturan kepemilikan yang jelas untuk pointer yang dikembalikannya, dan dokumentasikan di header.
  - Kompilasi dengan `-Wall -Wextra`, dan baca setiap warning.
  '''),
], [
  Q(('Why write `malloc(n * sizeof *p)`?', 'Mengapa menulis `malloc(n * sizeof *p)`?'),
    [('It stays correct if p\'s type changes', 'Tetap benar jika tipe p berubah'), ('It is faster', 'Lebih cepat'), ('It zeroes memory', 'Mengosongkan memori')], 0,
    ('No type name to keep in sync.', 'Tidak ada nama tipe yang harus diselaraskan.')),
  Q(('What do designated initialisers do with fields you leave out?', 'Apa yang dilakukan designated initializer pada field yang tidak disebut?'),
    [('Leave garbage', 'Membiarkan sampah'), ('Set them to zero', 'Mengaturnya menjadi nol'), ('Compile error', 'Error kompilasi')], 1,
    ('Partial initialisation zeroes the rest.', 'Inisialisasi sebagian membuat sisanya nol.')),
  Q(('Which type should hold array lengths and indexes?', 'Tipe mana yang sebaiknya menyimpan panjang array dan indeks?'),
    [('`int`', '`int`'), ('`size_t`', '`size_t`'), ('`char`', '`char`')], 1,
    ('It is what sizeof and strlen return.', 'Itulah yang dikembalikan sizeof dan strlen.')),
  Q(('Why use an enum instead of the numbers 0, 1, 2?', 'Mengapa memakai enum alih-alih angka 0, 1, 2?'),
    [('Names make code readable and switches can warn about missing cases', 'Nama membuat kode mudah dibaca dan switch bisa memperingatkan case yang hilang'), ('Enums are smaller', 'Enum lebih kecil'), ('Numbers are not allowed', 'Angka tidak diizinkan')], 0,
    ('Magic numbers hide meaning.', 'Angka ajaib menyembunyikan makna.')),
])
