import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

lesson(L, 'memory', ('Memory, references and copying', 'Memori, referensi, dan penyalinan'),
  ('Stack and heap, references versus pointers, value semantics and copies, std::unique_ptr and std::shared_ptr, move semantics, and the rule of zero.',
   'Stack dan heap, referensi versus pointer, semantik nilai dan salinan, std::unique_ptr dan std::shared_ptr, semantik move, dan rule of zero.'),
  35, [
  M('''
  ## Values, references and pointers

  C++ types have **value semantics** by default: assigning a `std::vector` or a struct copies all of it, so the two variables are independent. A **reference** `T&` is another name for an existing object; it must be initialised and cannot be re-seated. A **pointer** `T*` holds an address, can be `nullptr` and can be changed to point elsewhere. Prefer references for "this function works on the caller's object", and pointers (usually smart ones) when "maybe nothing" or re-pointing is needed.
  ''', '''
  ## Nilai, referensi, dan pointer

  Tipe C++ punya **semantik nilai** secara bawaan: memberikan `std::vector` atau struct menyalin seluruhnya, sehingga kedua variabel mandiri. **Referensi** `T&` adalah nama lain untuk objek yang sudah ada; harus diinisialisasi dan tidak bisa dipindah ke objek lain. **Pointer** `T*` menyimpan alamat, bisa `nullptr`, dan bisa diubah untuk menunjuk ke tempat lain. Utamakan referensi untuk "fungsi ini bekerja pada objek milik pemanggil", dan pointer (biasanya yang pintar) ketika butuh "mungkin tidak ada" atau pemindahan tunjukan.
  '''),
  D('names-objects'),
  R(X(r'''
  #include <iostream>
  #include <string>
  #include <vector>

  int main() {
      std::vector<int> a = {1, 2, 3};
      std::vector<int> b = a; // a full copy
      b.push_back(4);
      std::cout << a.size() << ' ' << b.size() << '\n';

      std::vector<int>& r = a; // another name for a
      r.push_back(99);
      std::cout << a.size() << ' ' << a.back() << '\n';

      int x = 10, y = 20;
      int* p = &x;
      *p = 15;
      p = &y; // a pointer can be re-pointed
      *p += 1;
      std::cout << x << ' ' << y << ' ' << (p == &y) << '\n';

      std::string* nothing = nullptr;
      std::cout << (nothing ? "something" : "nullptr") << '\n';
  }
  ''')),
  M('''
  ## Heap memory without new and delete

  Objects created with `new` live on the heap until someone calls `delete`; forgetting is a leak, doing it twice or using the object afterwards is undefined behaviour. Modern C++ hands that job to **smart pointers**:

  - `std::unique_ptr<T>` (from `std::make_unique`) is the single owner and deletes the object when it goes out of scope. It cannot be copied, only **moved**.
  - `std::shared_ptr<T>` (from `std::make_shared`) counts its owners and deletes the object when the last one disappears.

  Raw `new` and `delete` in everyday code are a code smell.
  ''', '''
  ## Memori heap tanpa new dan delete

  Objek yang dibuat dengan `new` tinggal di heap sampai seseorang memanggil `delete`; melupakannya adalah kebocoran, melakukannya dua kali atau memakai objek sesudahnya adalah undefined behaviour. C++ modern menyerahkan tugas itu kepada **smart pointer**:

  - `std::unique_ptr<T>` (dari `std::make_unique`) adalah satu-satunya pemilik dan menghapus objeknya ketika keluar dari cakupan. Ia tidak bisa disalin, hanya **dipindahkan**.
  - `std::shared_ptr<T>` (dari `std::make_shared`) menghitung pemiliknya dan menghapus objeknya ketika pemilik terakhir hilang.

  `new` dan `delete` mentah di kode sehari-hari adalah tanda kode yang bermasalah.
  '''),
  R(X(r'''
  #include <iostream>
  #include <memory>
  #include <string>
  #include <utility>
  #include <vector>

  struct Noisy {
      std::string name;
      explicit Noisy(std::string n) : name(std::move(n)) {
          std::cout << "create " << name << '\n';
      }
      ~Noisy() {
          std::cout << "destroy " << name << '\n';
      }
  };

  int main() {
      {
          auto owner = std::make_unique<Noisy>("unique");
          auto new_owner = std::move(owner); // ownership moves, nothing is copied
          std::cout << "owner empty? " << (owner == nullptr) << '\n';
      } // destroyed here, exactly once

      auto shared = std::make_shared<Noisy>("shared");
      {
          auto alias = shared;
          std::cout << "owners " << shared.use_count() << '\n';
      }
      std::cout << "owners " << shared.use_count() << '\n';

      std::vector<std::unique_ptr<Noisy>> list;
      list.push_back(std::make_unique<Noisy>("in a vector"));
      std::cout << "main ends\n";
  }
  ''')),
  M('''
  Objects are destroyed in reverse order of creation at the end of `main`: first the vector's element, then `shared`.

  ## Copies, moves and the rule of zero

  When a class holds only well-behaved members (`std::string`, `std::vector`, smart pointers), the compiler-generated copy and move operations do the right thing, and you write none of them: the **rule of zero**. **Moving** (`std::move`) transfers a resource instead of copying it: the source is left valid but empty. If a class manages a raw resource itself, it must define the destructor, copy and move operations (rule of five), which is a strong reason not to.
  ''', '''
  Objek dihancurkan dalam urutan terbalik dari pembuatannya di akhir `main`: pertama elemen vector, lalu `shared`.

  ## Salinan, move, dan rule of zero

  Ketika sebuah class hanya menyimpan member yang berperilaku baik (`std::string`, `std::vector`, smart pointer), operasi salin dan move yang dibuat compiler sudah benar, dan kamu tidak menulis satu pun: **rule of zero**. **Move** (`std::move`) memindahkan sumber daya alih-alih menyalinnya: sumbernya tetap sah tetapi kosong. Jika sebuah class mengelola sumber daya mentah sendiri, ia harus mendefinisikan destruktor serta operasi salin dan move (rule of five), alasan kuat untuk tidak melakukannya.
  '''),
  D('shallow-copy'),
  R(X(r'''
  #include <iostream>
  #include <string>
  #include <utility>
  #include <vector>

  struct Playlist { // rule of zero: no destructor, copy or move written by hand
      std::string name;
      std::vector<std::string> songs;
  };

  int main() {
      Playlist mine{"road trip", {"Bengawan Solo", "Kopi Dangdut"}};
      Playlist copy = mine; // deep copy of the name and every song
      copy.songs.push_back("Rayuan Pulau Kelapa");
      std::cout << mine.songs.size() << ' ' << copy.songs.size() << '\n';

      Playlist moved = std::move(mine); // steals the buffers, no song is copied
      std::cout << moved.songs.size() << " songs moved, source now has " << mine.songs.size() << '\n';

      std::vector<std::string> big(3, "x");
      std::vector<std::string> taken = std::move(big);
      big = {"reused"}; // a moved-from object can be assigned again
      std::cout << taken.size() << ' ' << big.size() << '\n';
  }
  ''')),
  M('''
  Because `std::vector` and `std::string` copy their contents, a `Playlist` copy is a **deep** copy automatically. Shallow-copy bugs appear only when a class holds a raw pointer, which the rule of zero avoids.
  ''', '''
  Karena `std::vector` dan `std::string` menyalin isinya, salinan `Playlist` otomatis menjadi salinan **dalam**. Bug salinan dangkal hanya muncul ketika sebuah class menyimpan pointer mentah, hal yang dihindari oleh rule of zero.
  '''),
], [
  Q(('What does `std::vector<int> b = a;` do?', 'Apa yang dilakukan `std::vector<int> b = a;`?'),
    [('Copies all elements; a and b are independent', 'Menyalin semua elemen; a dan b mandiri'), ('Makes b refer to a', 'Membuat b merujuk ke a'), ('Moves a into b', 'Memindahkan a ke b')], 0,
    ('Value semantics.', 'Semantik nilai.')),
  Q(('Can a `std::unique_ptr` be copied?', 'Bisakah `std::unique_ptr` disalin?'),
    [('Yes', 'Ya'), ('No, only moved', 'Tidak, hanya dipindahkan'), ('Only if const', 'Hanya jika const')], 1,
    ('There is one owner at a time.', 'Hanya ada satu pemilik pada satu waktu.')),
  Q(('When does a `std::shared_ptr` delete its object?', 'Kapan `std::shared_ptr` menghapus objeknya?'),
    [('When the last shared_ptr owning it is gone', 'Ketika shared_ptr terakhir yang memilikinya hilang'), ('Immediately', 'Segera'), ('Never', 'Tidak pernah')], 0,
    ('use_count() reports the owners.', 'use_count() melaporkan pemiliknya.')),
  Q(('What is the rule of zero?', 'Apa itu rule of zero?'),
    [('Use members that manage themselves, so you write no destructor, copy or move', 'Pakai member yang mengelola dirinya sendiri, jadi kamu tidak menulis destruktor, salinan, atau move'), ('Initialise everything to zero', 'Inisialisasi semuanya dengan nol'), ('Avoid classes', 'Hindari class')], 0,
    ('The compiler-generated versions are correct.', 'Versi yang dibuat compiler sudah benar.')),
])

lesson(L, 'concurrency', ('Concurrency and async', 'Konkurensi dan async'),
  ('std::thread and join, std::mutex and lock_guard, std::atomic, std::async and futures, coroutines as resumable functions, and why data races are undefined behaviour.',
   'std::thread dan join, std::mutex dan lock_guard, std::atomic, std::async dan future, coroutine sebagai fungsi yang bisa dilanjutkan, dan mengapa data race adalah undefined behaviour.'),
  30, [
  M('''
  ## Threads, mutexes and atomics

  `std::thread t(f);` runs `f` alongside the current thread; `t.join()` waits for it (C++20's `std::jthread` joins automatically). Threads share memory, and two threads touching the same data with at least one writer is a **data race**, which is undefined behaviour. Protect shared data with a `std::mutex`, locked through `std::lock_guard` or `std::scoped_lock` so it unlocks on every path (RAII again), or use `std::atomic<T>` for single values.

  This page runs C++ as WebAssembly with **one thread**, so creating a `std::thread` fails here. The thread examples are code to read; the runnable ones show atomics, futures and coroutines, which work on one thread.
  ''', '''
  ## Thread, mutex, dan atomik

  `std::thread t(f);` menjalankan `f` berdampingan dengan thread saat ini; `t.join()` menunggunya (`std::jthread` dari C++20 melakukan join otomatis). Thread berbagi memori, dan dua thread yang menyentuh data yang sama dengan setidaknya satu penulis adalah **data race**, yang merupakan undefined behaviour. Lindungi data bersama dengan `std::mutex`, dikunci lewat `std::lock_guard` atau `std::scoped_lock` agar terbuka di setiap jalur (RAII lagi), atau pakai `std::atomic<T>` untuk nilai tunggal.

  Halaman ini menjalankan C++ sebagai WebAssembly dengan **satu thread**, jadi membuat `std::thread` gagal di sini. Contoh thread adalah kode untuk dibaca; contoh yang bisa dijalankan menunjukkan atomik, future, dan coroutine, yang bekerja di satu thread.
  '''),
  S(X(r'''
  #include <iostream>
  #include <mutex>
  #include <thread>
  #include <vector>

  int main() {
      long counter = 0;
      std::mutex m;
      std::vector<std::jthread> workers;
      for (int i = 0; i < 4; ++i) {
          workers.emplace_back([&] {
              for (int k = 0; k < 100000; ++k) {
                  std::lock_guard lock(m); // unlocked when lock goes out of scope
                  ++counter;
              }
          });
      }
      workers.clear(); // jthread joins in its destructor
      std::cout << counter << '\n'; // always 400000
  }
  ''')),
  M('''
  Without the mutex, `++counter` (read, add, write) from four threads would lose updates, and the program would have undefined behaviour.

  ## Atomics and futures

  `std::atomic<int>` makes each operation indivisible; `fetch_add` returns the old value. `std::async` runs a function and gives back a `std::future`, whose `get()` waits for and returns the result. With `std::launch::deferred` the function runs lazily on the thread that calls `get()`, which also works here.
  ''', '''
  Tanpa mutex, `++counter` (baca, tambah, tulis) dari empat thread akan kehilangan pembaruan, dan programnya mengandung undefined behaviour.

  ## Atomik dan future

  `std::atomic<int>` membuat setiap operasi tidak terbagi; `fetch_add` mengembalikan nilai lama. `std::async` menjalankan sebuah fungsi dan mengembalikan `std::future`, yang `get()`-nya menunggu dan mengembalikan hasilnya. Dengan `std::launch::deferred`, fungsinya dijalankan secara malas di thread yang memanggil `get()`, yang juga bekerja di sini.
  '''),
  R(X(r'''
  #include <atomic>
  #include <future>
  #include <iostream>
  #include <numeric>
  #include <vector>

  std::atomic<int> visits{0};

  void handle(const char* path) {
      int n = visits.fetch_add(1) + 1;
      std::cout << path << " visit #" << n << '\n';
  }

  long sum_range(const std::vector<int>& v, std::size_t from, std::size_t to) {
      return std::accumulate(v.begin() + from, v.begin() + to, 0L);
  }

  int main() {
      handle("/home");
      handle("/shop");
      std::cout << "total " << visits.load() << '\n';

      std::vector<int> data(100);
      std::iota(data.begin(), data.end(), 1); // 1..100
      auto left = std::async(std::launch::deferred, sum_range, std::cref(data), 0, 50);
      auto right = std::async(std::launch::deferred, sum_range, std::cref(data), 50, 100);
      std::cout << left.get() << " + " << right.get() << " = " << 5050 << '\n';
  }
  ''')),
  M('''
  On a desktop, `std::launch::async` would run each half on its own thread; the code that uses the futures stays the same.

  ## Coroutines

  A C++20 **coroutine** is a function that can suspend itself (`co_yield`, `co_await`) and be resumed later, keeping its local variables. It is the building block for generators and for async I/O, where an event loop resumes each task when its data is ready, all on one thread. The standard library in C++20 provides only the machinery, so the small `Generator` type below is written by hand; libraries (and C++23's `std::generator`) provide ready-made ones.
  ''', '''
  ## Coroutine

  **Coroutine** C++20 adalah fungsi yang bisa menangguhkan dirinya (`co_yield`, `co_await`) lalu dilanjutkan nanti, sambil mempertahankan variabel lokalnya. Ia adalah bahan dasar untuk generator dan untuk I/O async, ketika event loop melanjutkan setiap task saat datanya siap, semuanya di satu thread. Pustaka standar C++20 hanya menyediakan mesinnya, jadi tipe `Generator` kecil di bawah ditulis secara manual; pustaka (dan `std::generator` dari C++23) menyediakan yang siap pakai.
  '''),
  D('event-loop'),
  R(X(r'''
  #include <coroutine>
  #include <iostream>
  #include <string>
  #include <vector>

  struct Task {
      struct promise_type {
          std::string step;
          Task get_return_object() {
              return Task{std::coroutine_handle<promise_type>::from_promise(*this)};
          }
          std::suspend_always initial_suspend() {
              return {};
          }
          std::suspend_always final_suspend() noexcept {
              return {};
          }
          std::suspend_always yield_value(std::string s) {
              step = std::move(s);
              return {};
          }
          void return_void() {}
          void unhandled_exception() {}
      };
      std::coroutine_handle<promise_type> handle;
  };

  Task job(std::string name, int steps) {
      for (int i = 1; i <= steps; ++i) {
          co_yield name + " step " + std::to_string(i) + "/" + std::to_string(steps);
      }
  }

  int main() {
      std::vector<Task> tasks = {job("download", 3), job("resize", 2), job("email", 1)};
      bool any_running = true;
      for (int tick = 1; any_running; ++tick) { // a tiny event loop
          any_running = false;
          for (auto& t : tasks) {
              if (!t.handle.done()) {
                  t.handle.resume(); // run until the next co_yield or the end
                  if (!t.handle.done()) {
                      std::cout << "tick " << tick << ": " << t.handle.promise().step << '\n';
                      any_running = true;
                  }
              }
          }
      }
      for (auto& t : tasks) {
          t.handle.destroy();
      }
  }
  ''')),
  M('''
  Each `job` remembers its loop counter between resumes, so three jobs interleave on one thread without any locks. Real async frameworks (Boost.Asio, cppcoro) resume tasks when a socket or timer is ready instead of in a fixed rotation.
  ''', '''
  Setiap `job` mengingat penghitung loop-nya di antara pelanjutan, sehingga tiga job saling berselang-seling di satu thread tanpa lock. Framework async sungguhan (Boost.Asio, cppcoro) melanjutkan task ketika socket atau timer siap, bukan dalam giliran yang tetap.
  '''),
], [
  Q(('Why use `std::lock_guard` instead of calling lock and unlock?', 'Mengapa memakai `std::lock_guard` alih-alih memanggil lock dan unlock?'),
    [('It unlocks automatically on every path out of the scope', 'Ia membuka kunci otomatis di setiap jalan keluar dari cakupan'), ('It is faster', 'Lebih cepat'), ('unlock does not exist', 'unlock tidak ada')], 0,
    ('RAII applied to locks.', 'RAII yang diterapkan pada lock.')),
  Q(('What does `fetch_add(1)` on a `std::atomic<int>` return?', 'Apa yang dikembalikan `fetch_add(1)` pada `std::atomic<int>`?'),
    [('The old value', 'Nilai lama'), ('The new value', 'Nilai baru'), ('Nothing', 'Tidak ada')], 0,
    ('Add 1 for the new value.', 'Tambahkan 1 untuk nilai baru.')),
  Q(('What does `future.get()` do?', 'Apa yang dilakukan `future.get()`?'),
    [('Waits for the result and returns it', 'Menunggu hasilnya lalu mengembalikannya'), ('Starts a thread', 'Memulai thread'), ('Cancels the task', 'Membatalkan task')], 0,
    ('get can be called once.', 'get hanya bisa dipanggil sekali.')),
  Q(('What makes a function a coroutine?', 'Apa yang membuat sebuah fungsi menjadi coroutine?'),
    [('Using co_yield, co_await or co_return in its body', 'Memakai co_yield, co_await, atau co_return di badannya'), ('The async keyword', 'Kata kunci async'), ('Running in a thread', 'Berjalan di thread')], 0,
    ('Its state survives between resumes.', 'State-nya bertahan di antara pelanjutan.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('Unit tests with a framework such as GoogleTest or Catch2, a tiny test helper with templates and std::source_location, static_assert for compile-time checks, sanitizers, and debugging output.',
   'Unit test dengan framework seperti GoogleTest atau Catch2, fungsi bantu tes kecil dengan template dan std::source_location, static_assert untuk pemeriksaan saat kompilasi, sanitizer, dan output debugging.'),
  25, [
  M('''
  ## Test frameworks

  C++ projects test with a library: **GoogleTest** and **Catch2** are the most common, and CMake's `ctest` runs them. A test calls code with known inputs and checks the results with macros such as `EXPECT_EQ(got, want)`, which print both values and the line on failure. Keep logic in functions that take inputs and return outputs so they are easy to test.
  ''', '''
  ## Framework tes

  Proyek C++ menguji dengan pustaka: **GoogleTest** dan **Catch2** paling umum, dan `ctest` dari CMake menjalankannya. Sebuah tes memanggil kode dengan input yang diketahui lalu memeriksa hasilnya dengan macro seperti `EXPECT_EQ(hasil, harapan)`, yang mencetak kedua nilai serta barisnya saat gagal. Simpan logika di fungsi yang menerima input dan mengembalikan output agar mudah diuji.
  '''),
  S(X(r'''
  #include <gtest/gtest.h>
  #include "discount.hpp"

  TEST(Discount, TenPercent) {
      EXPECT_EQ(discount(50000, 10), 45000);
  }

  TEST(Discount, ZeroPercentKeepsPrice) {
      EXPECT_EQ(discount(1000, 0), 1000);
  }
  ''')),
  M('''
  ## A small test helper

  The runner here has no framework, but the core idea fits in a few lines: a function template compares any two comparable values, and `std::source_location` (C++20) reports the caller's file and line without macros.
  ''', '''
  ## Fungsi bantu tes kecil

  Runner di sini tidak punya framework, tetapi gagasan intinya muat dalam beberapa baris: template fungsi membandingkan dua nilai apa pun yang bisa dibandingkan, dan `std::source_location` (C++20) melaporkan file dan baris pemanggil tanpa macro.
  '''),
  R(X(r'''
  #include <iostream>
  #include <source_location>
  #include <string>

  int tests_run = 0, tests_failed = 0;

  template <typename A, typename B>
  void check_eq(const A& got, const B& want, std::source_location where = std::source_location::current()) {
      ++tests_run;
      if (!(got == want)) {
          ++tests_failed;
          std::cout << "FAIL line " << where.line() << ": got " << got << ", want " << want << '\n';
      }
  }

  long discount(long price, int percent) {
      return price - price * percent / 100;
  }

  std::string initials(const std::string& name) {
      std::string out;
      bool start = true;
      for (char c : name) {
          if (c == ' ') {
              start = true;
          } else if (start) {
              out += c;
              out += '.';
              start = false;
          }
      }
      return out;
  }

  int main() {
      check_eq(discount(50000, 10), 45000);
      check_eq(discount(999, 50), 499);
      check_eq(initials("budi santoso"), "B.S.");
      check_eq(initials("Ana"), "A.");
      std::cout << tests_run << " run, " << tests_failed << " failed\n";
      return tests_failed != 0;
  }
  ''')),
  M('''
  The first failure is in the expectation: `discount(999, 50)` rounds the discount down, so the price is 500. The second is in the code: `initials` copies the first letter as it is, and the test expects capitals. A failing test means either the code or the test is wrong, and printing both values shows which.

  ## Compile-time checks and tools

  - `static_assert(condition)` checks facts at compile time, including results of `constexpr` functions, so some tests cost nothing at run time.
  - Compile with `-Wall -Wextra` and treat warnings as errors.
  - On a desktop, `-fsanitize=address,undefined` reports out-of-bounds access, use-after-free, leaks and signed overflow with a stack trace; a debugger (`gdb`, `lldb`, or the one in your IDE) stops at the failure.
  ''', '''
  Kegagalan pertama ada di harapannya: `discount(999, 50)` membulatkan potongannya ke bawah, jadi harganya 500. Yang kedua ada di kodenya: `initials` menyalin huruf pertama apa adanya, sementara tesnya mengharapkan huruf kapital. Tes yang gagal berarti kodenya atau tesnya yang salah, dan mencetak kedua nilai menunjukkan yang mana.

  ## Pemeriksaan saat kompilasi dan perkakas

  - `static_assert(kondisi)` memeriksa fakta saat kompilasi, termasuk hasil fungsi `constexpr`, sehingga sebagian tes tidak memakan biaya saat berjalan.
  - Kompilasi dengan `-Wall -Wextra` dan perlakukan warning sebagai error.
  - Di desktop, `-fsanitize=address,undefined` melaporkan akses di luar batas, use-after-free, kebocoran, dan overflow bertanda beserta stack trace; debugger (`gdb`, `lldb`, atau yang ada di IDE-mu) berhenti di titik kegagalan.
  '''),
  R(X(r'''
  #include <iostream>

  constexpr long long factorial(int n) {
      return n <= 1 ? 1 : n * factorial(n - 1);
  }

  constexpr bool is_leap(int year) {
      return (year % 4 == 0 && year % 100 != 0) || year % 400 == 0;
  }

  static_assert(factorial(5) == 120);
  static_assert(is_leap(2024) && !is_leap(1900) && is_leap(2000));

  #define TRACE(x) (std::cerr << "[line " << __LINE__ << "] " #x " = " << (x) << '\n')

  int main() {
      int total = 0;
      for (int year = 2023; year <= 2026; ++year) {
          TRACE(is_leap(year));
          total += is_leap(year) ? 366 : 365;
      }
      std::cout << "days " << total << ", 20! = " << factorial(20) << '\n';
  }
  ''')),
  M('''
  The `static_assert` lines were checked by the compiler; if `is_leap` had a bug, the program would not compile. Trace lines go to `std::cerr`, which appears after the normal output here.
  ''', '''
  Baris `static_assert` sudah diperiksa compiler; jika `is_leap` punya bug, programnya tidak akan terkompilasi. Baris trace masuk ke `std::cerr`, yang muncul setelah output biasa di sini.
  '''),
], [
  Q(('Which libraries are commonly used for C++ unit tests?', 'Pustaka mana yang umum dipakai untuk unit test C++?'),
    [('GoogleTest and Catch2', 'GoogleTest dan Catch2'), ('<iostream>', '<iostream>'), ('CMake only', 'Hanya CMake')], 0,
    ('ctest runs them.', 'ctest menjalankannya.')),
  Q(('What does `std::source_location::current()` as a default argument give?', 'Apa yang diberikan `std::source_location::current()` sebagai argumen bawaan?'),
    [('The caller\'s file and line', 'File dan baris pemanggil'), ('The current time', 'Waktu sekarang'), ('The function\'s own line', 'Baris fungsinya sendiri')], 0,
    ('A macro-free way to report where a check failed.', 'Cara tanpa macro untuk melaporkan di mana pemeriksaan gagal.')),
  Q(('When is `static_assert(factorial(5) == 120)` checked?', 'Kapan `static_assert(factorial(5) == 120)` diperiksa?'),
    [('At compile time', 'Saat kompilasi'), ('At run time', 'Saat berjalan'), ('Never', 'Tidak pernah')], 0,
    ('factorial must be constexpr.', 'factorial harus constexpr.')),
  Q(('What does `-fsanitize=address` find?', 'Apa yang ditemukan `-fsanitize=address`?'),
    [('Out-of-bounds access, use-after-free and leaks', 'Akses di luar batas, use-after-free, dan kebocoran'), ('Style issues', 'Masalah gaya'), ('Slow code', 'Kode yang lambat')], 0,
    ('With a stack trace.', 'Beserta stack trace.')),
])

lesson(L, 'idioms', ('Idioms and style', 'Idiom dan gaya'),
  ('RAII everywhere, const correctness, auto and range-for, structured bindings, algorithms over raw loops, enum class, [[nodiscard]], std::string_view and std::span parameters, and avoiding raw new.',
   'RAII di mana-mana, const correctness, auto dan range-for, structured binding, algoritma alih-alih loop mentah, enum class, [[nodiscard]], parameter std::string_view dan std::span, serta menghindari new mentah.'),
  25, [
  M('''
  ## Modern C++ in a few rules

  - Let objects manage resources (RAII): containers, `std::string`, smart pointers, file streams. No raw `new`/`delete`.
  - Make everything `const` that does not change, and pass read-only inputs as `const T&`, `std::string_view` or `std::span<const T>`.
  - Use `auto` when the type is obvious or long, range-for and structured bindings for loops, and an algorithm when one names what the loop does.
  - Prefer `enum class`, `constexpr` and `[[nodiscard]]` to make mistakes compile errors or warnings.
  ''', '''
  ## C++ modern dalam beberapa aturan

  - Biarkan objek mengelola sumber daya (RAII): container, `std::string`, smart pointer, stream file. Tanpa `new`/`delete` mentah.
  - Jadikan `const` semua yang tidak berubah, dan kirim input hanya-baca sebagai `const T&`, `std::string_view`, atau `std::span<const T>`.
  - Pakai `auto` ketika tipenya jelas atau panjang, range-for dan structured binding untuk loop, dan algoritma ketika ada yang menamai apa yang dilakukan loop itu.
  - Utamakan `enum class`, `constexpr`, dan `[[nodiscard]]` agar kesalahan menjadi error kompilasi atau warning.
  '''),
  R(X(r'''
  #include <algorithm>
  #include <iostream>
  #include <map>
  #include <numeric>
  #include <span>
  #include <string>
  #include <vector>

  struct Line {
      std::string item;
      int qty = 1;
      long price = 0;
  };

  [[nodiscard]] long total(std::span<const Line> lines) {
      return std::accumulate(lines.begin(), lines.end(), 0L, [](long sum, const Line& l) { return sum + l.qty * l.price; });
  }

  int main() {
      const std::vector<Line> cart = {{"tea", 2, 5000}, {"cake", 1, 18000}, {.item = "rice", .price = 12000}};
      std::cout << cart.size() << " lines, total " << total(cart) << '\n';

      const auto most = std::ranges::max_element(cart, {}, [](const Line& l) { return l.qty * l.price; });
      std::cout << "biggest line: " << most->item << '\n';

      std::map<std::string, int> stock = {{"rice", 25}, {"salt", 0}};
      for (const auto& [name, qty] : stock) {
          std::cout << name << (qty > 0 ? " in stock" : " sold out") << '\n';
      }
      Line extra[] = {{"water", 4, 3000}};
      std::cout << total(extra) << '\n';
  }
  ''')),
  M('''
  `std::span<const Line>` accepts a vector, an array or part of one without copying, like `std::string_view` for text. The third `Line` uses designated initialisers and keeps the default `qty = 1`. `std::ranges::max_element(cart, {}, projection)` compares by a computed key; the `{}` means "use the default comparison".

  ## Small types beat comments

  A strong type turns a comment into a compiler check. `enum class` replaces magic numbers, a tiny struct like `Rupiah` keeps money from being mixed with counts, and `explicit` constructors stop accidental conversions.
  ''', '''
  `std::span<const Line>` menerima vector, array, atau sebagiannya tanpa menyalin, seperti `std::string_view` untuk teks. `Line` ketiga memakai designated initializer dan mempertahankan nilai bawaan `qty = 1`. `std::ranges::max_element(cart, {}, proyeksi)` membandingkan berdasarkan kunci yang dihitung; `{}` berarti "pakai perbandingan bawaan".

  ## Tipe kecil mengalahkan komentar

  Tipe yang kuat mengubah komentar menjadi pemeriksaan compiler. `enum class` menggantikan angka ajaib, struct kecil seperti `Rupiah` mencegah uang tercampur dengan jumlah barang, dan konstruktor `explicit` menghentikan konversi yang tidak disengaja.
  '''),
  R(X(r'''
  #include <array>
  #include <compare>
  #include <format>
  #include <iostream>

  struct Rupiah {
      long value;
      auto operator<=>(const Rupiah&) const = default;
      Rupiah operator+(Rupiah o) const {
          return {value + o.value};
      }
  };

  enum class CupSize { Small, Medium, Large };
  constexpr std::array<Rupiah, 3> PRICES = {Rupiah{15000}, Rupiah{20000}, Rupiah{26000}};
  constexpr std::array<const char*, 3> NAMES = {"small", "medium", "large"};

  struct Coffee {
      CupSize size = CupSize::Medium;
      bool extra_shot = false;
      int sugar = 1;
  };

  [[nodiscard]] Rupiah price(const Coffee& c) {
      Rupiah p = PRICES[static_cast<int>(c.size)];
      return c.extra_shot ? p + Rupiah{6000} : p;
  }

  int main() {
      const Coffee orders[] = {{}, {.size = CupSize::Large, .extra_shot = true, .sugar = 0}};
      for (const auto& c : orders) {
          std::cout << std::format("{:<6} shot:{} sugar:{} -> {}\n", NAMES[static_cast<int>(c.size)], c.extra_shot, c.sugar,
                                   price(c).value);
      }
      std::cout << std::boolalpha << (price(orders[0]) < price(orders[1])) << '\n';
  }
  ''')),
  M('''
  ## Style

  - Format with `clang-format` and lint with `clang-tidy`, which also suggests modern replacements.
  - `snake_case` or `camelCase` for functions and variables, `PascalCase` for types; pick one and be consistent. Follow the project's existing guide (C++ Core Guidelines, Google, LLVM).
  - Keep headers small, include what you use, and never `using namespace` in a header.
  - Compile with warnings on and treat them as errors.
  ''', '''
  ## Gaya

  - Format dengan `clang-format` dan periksa dengan `clang-tidy`, yang juga menyarankan pengganti yang modern.
  - `snake_case` atau `camelCase` untuk fungsi dan variabel, `PascalCase` untuk tipe; pilih satu dan konsisten. Ikuti panduan yang sudah dipakai proyek (C++ Core Guidelines, Google, LLVM).
  - Jaga header tetap kecil, include apa yang kamu pakai, dan jangan pernah `using namespace` di header.
  - Kompilasi dengan warning menyala dan perlakukan sebagai error.
  '''),
], [
  Q(('Which parameter type accepts a vector, an array or part of one without copying?', 'Tipe parameter mana yang menerima vector, array, atau sebagiannya tanpa menyalin?'),
    [('`std::span<const T>`', '`std::span<const T>`'), ('`std::vector<T>`', '`std::vector<T>`'), ('`T*` only', 'Hanya `T*`')], 0,
    ('Like string_view for text.', 'Seperti string_view untuk teks.')),
  Q(('What does `[[nodiscard]]` on a function do?', 'Apa yang dilakukan `[[nodiscard]]` pada sebuah fungsi?'),
    [('Warns if the caller ignores the result', 'Memperingatkan jika pemanggil mengabaikan hasilnya'), ('Makes it inline', 'Menjadikannya inline'), ('Prevents copying', 'Mencegah penyalinan')], 0,
    ('Useful for results and errors.', 'Berguna untuk hasil dan error.')),
  Q(('Why avoid raw `new` and `delete`?', 'Mengapa menghindari `new` dan `delete` mentah?'),
    [('Smart pointers and containers free memory automatically and correctly', 'Smart pointer dan container membebaskan memori secara otomatis dan benar'), ('They are slow', 'Keduanya lambat'), ('They are deprecated', 'Keduanya usang')], 0,
    ('RAII prevents leaks and double frees.', 'RAII mencegah kebocoran dan double free.')),
  Q(('What does `.qty = 2` in `Line{.item = "tea", .qty = 2}` do?', 'Apa yang dilakukan `.qty = 2` di `Line{.item = "tea", .qty = 2}`?'),
    [('Sets that field by name; others keep their defaults', 'Mengatur field itu berdasarkan nama; yang lain mempertahankan nilai bawaannya'), ('Creates a map', 'Membuat map'), ('Nothing', 'Tidak ada')], 0,
    ('Designated initialisers (C++20).', 'Designated initializer (C++20).')),
])
