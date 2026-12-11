---
title: Konkurensi dan async
level: advanced
minutes: 30
summary: std::thread dan join, std::mutex dan lock_guard, std::atomic, std::async dan future, coroutine sebagai fungsi yang bisa dilanjutkan, dan mengapa data race adalah undefined behaviour.
---

## Thread, mutex, dan atomik

`std::thread t(f);` menjalankan `f` berdampingan dengan thread saat ini; `t.join()` menunggunya (`std::jthread` dari C++20 melakukan join otomatis). Thread berbagi memori, dan dua thread yang menyentuh data yang sama dengan setidaknya satu penulis adalah **data race**, yang merupakan undefined behaviour. Lindungi data bersama dengan `std::mutex`, dikunci lewat `std::lock_guard` atau `std::scoped_lock` agar terbuka di setiap jalur (RAII lagi), atau pakai `std::atomic<T>` untuk nilai tunggal.

Halaman ini menjalankan C++ sebagai WebAssembly dengan **satu thread**, jadi membuat `std::thread` gagal di sini. Contoh thread adalah kode untuk dibaca; contoh yang bisa dijalankan menunjukkan atomik, future, dan coroutine, yang bekerja di satu thread.

```cpp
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
    workers.clear();              // jthread joins in its destructor
    std::cout << counter << '\n'; // always 400000
}
```

Tanpa mutex, `++counter` (baca, tambah, tulis) dari empat thread akan kehilangan pembaruan, dan programnya mengandung undefined behaviour.

## Atomik dan future

`std::atomic<int>` membuat setiap operasi tidak terbagi; `fetch_add` mengembalikan nilai lama. `std::async` menjalankan sebuah fungsi dan mengembalikan `std::future`, yang `get()`-nya menunggu dan mengembalikan hasilnya. Dengan `std::launch::deferred`, fungsinya dijalankan secara malas di thread yang memanggil `get()`, yang juga bekerja di sini.

```cpp run
#include <atomic>
#include <future>
#include <iostream>
#include <numeric>
#include <vector>

std::atomic<int> visits{0};

void handle(const char *path) {
    int n = visits.fetch_add(1) + 1;
    std::cout << path << " visit #" << n << '\n';
}

long sum_range(const std::vector<int> &v, std::size_t from, std::size_t to) {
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
```
```output
/home visit #1
/shop visit #2
total 2
1275 + 3775 = 5050
```

## Coroutine

**Coroutine** C++20 adalah fungsi yang bisa menangguhkan dirinya (`co_yield`, `co_await`) lalu dilanjutkan nanti, sambil mempertahankan variabel lokalnya. Ia adalah bahan dasar untuk generator dan untuk I/O async, ketika event loop melanjutkan setiap task saat datanya siap, semuanya di satu thread. Pustaka standar C++20 hanya menyediakan mesinnya, jadi tipe `Generator` kecil di bawah ditulis secara manual; pustaka (dan `std::generator` dari C++23) menyediakan yang siap pakai.

<!-- diagram: event-loop -->

```cpp run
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
        for (auto &t : tasks) {
            if (!t.handle.done()) {
                t.handle.resume(); // run until the next co_yield or the end
                if (!t.handle.done()) {
                    std::cout << "tick " << tick << ": " << t.handle.promise().step << '\n';
                    any_running = true;
                }
            }
        }
    }
    for (auto &t : tasks) {
        t.handle.destroy();
    }
}
```
```output
tick 1: download step 1/3
tick 1: resize step 1/2
tick 1: email step 1/1
tick 2: download step 2/3
tick 2: resize step 2/2
tick 3: download step 3/3
```

Setiap `job` mengingat penghitung loop-nya di antara pelanjutan, sehingga tiga job saling berselang-seling di satu thread tanpa lock. Framework async sungguhan (Boost.Asio, cppcoro) melanjutkan task ketika socket atau timer siap, bukan dalam giliran yang tetap.

<!-- quiz -->
1. Mengapa memakai `std::lock_guard` alih-alih memanggil lock dan unlock?
   - [x] Ia membuka kunci otomatis di setiap jalan keluar dari cakupan
   - [ ] Lebih cepat
   - [ ] unlock tidak ada
   > RAII yang diterapkan pada lock.
2. Apa yang dikembalikan `fetch_add(1)` pada `std::atomic<int>`?
   - [x] Nilai lama
   - [ ] Nilai baru
   - [ ] Tidak ada
   > Tambahkan 1 untuk nilai baru.
3. Apa yang dilakukan `future.get()`?
   - [x] Menunggu hasilnya lalu mengembalikannya
   - [ ] Memulai thread
   - [ ] Membatalkan task
   > get hanya bisa dipanggil sekali.
4. Apa yang membuat sebuah fungsi menjadi coroutine?
   - [x] Memakai co_yield, co_await, atau co_return di badannya
   - [ ] Kata kunci async
   - [ ] Berjalan di thread
   > State-nya bertahan di antara pelanjutan.
<!-- /quiz -->
