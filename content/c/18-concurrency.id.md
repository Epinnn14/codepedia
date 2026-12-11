---
title: Konkurensi dan async
level: advanced
minutes: 30
summary: Thread dengan pthreads atau thread C11, mutex dan data race, atomik, serta multitasking kooperatif dengan event loop buatan sendiri, model di balik I/O async.
---

## Thread di C

C standar (sejak C11) punya `<threads.h>` dan `<stdatomic.h>`, dan sistem POSIX punya **pthreads** (`<pthread.h>`) yang lebih banyak dipakai. Sebuah thread menjalankan fungsi berdampingan dengan `main`; thread-thread berbagi semua memori global dan heap. Ketika dua thread menyentuh data yang sama dan setidaknya satu menulis, terjadilah **data race**, yang merupakan undefined behaviour; lindungi data bersama dengan **mutex** atau pakai operasi atomik.

Halaman ini menjalankan C sebagai WebAssembly dengan **satu thread**, jadi `pthread_create` gagal di sini. Contoh thread adalah kode untuk dibaca dan dijalankan dengan `cc -pthread` di desktop; contoh yang bisa dijalankan menunjukkan atomik dan event loop satu thread.

```c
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
```

`counter++` sebenarnya adalah baca, tambah, tulis. Tanpa mutex, dua thread bisa membaca nilai lama yang sama dan satu penambahan hilang. `pthread_join` menunggu sebuah thread selesai, seperti menunggu sebuah task.

## Atomik

Untuk satu penghitung atau flag, variabel **atomik** lebih sederhana dan lebih cepat daripada mutex: `atomic_fetch_add` melakukan baca, tambah, dan tulis sebagai satu langkah yang tidak terbagi. Atomik juga bekerja di satu thread, jadi contoh ini berjalan di sini.

```c run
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
```
```output
/home: visit #1
/shop: visit #2
/cart: refused, shutting down
total 2
```

## Task kooperatif dan event loop

Banyak program lebih banyak menunggu daripada menghitung: menunggu jaringan, disk, atau pengguna. Alih-alih satu thread per pekerjaan, **event loop** menyimpan daftar task dan membiarkan setiap task menjalankan satu langkah kecil, lalu pindah ke task berikutnya. Setiap task mengingat posisinya di struct miliknya sendiri (**state machine**). Node.js, asyncio di Python, dan server seperti nginx bekerja dengan cara ini, dengan sistem operasi memberi tahu loop task mana yang bisa maju.

<!-- diagram: event-loop -->

```c run
#include <stdbool.h>
#include <stdio.h>

typedef struct {
    const char *name;
    int step;  // where this task is
    int steps; // how many steps it needs
    int wait;  // ticks to wait before the next step (pretend I/O)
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
```
```output
tick 1: download step 1/3
tick 1: resize step 1/2
tick 2: resize step 2/2
        resize done
tick 3: download step 2/3
tick 3: email step 1/1
        email done
tick 5: download step 3/3
        download done
```

Ketiga task saling berselang-seling di satu thread: selagi `download` "menunggu", yang lain berjalan. Tidak ada yang butuh lock, karena hanya satu task yang berjalan pada satu waktu dan setiap langkah selesai sebelum langkah berikutnya dimulai. Kompromi: task yang menghitung lama tanpa kembali akan menghalangi semua task lain.

<!-- quiz -->
1. Apa itu data race?
   - [x] Dua thread mengakses data yang sama, setidaknya satu menulis, tanpa sinkronisasi
   - [ ] Algoritma cepat
   - [ ] Error kompilasi
   > Itu undefined behaviour di C.
2. Mengapa `counter++` bisa kehilangan pembaruan antar thread?
   - [x] Ia terdiri dari baca, tambah, dan tulis yang bisa saling menyela
   - [ ] Integer lambat
   - [ ] Tidak pernah
   > Mutex atau atomik memperbaikinya.
3. Apa yang dilakukan `pthread_join`?
   - [x] Menunggu sebuah thread selesai
   - [ ] Memulai thread
   - [ ] Menggabungkan dua thread
   > Seperti menunggu sebuah task.
4. Mengapa event loop tidak butuh lock?
   - [x] Hanya satu task yang berjalan pada satu waktu, setiap langkah selesai sebelum yang berikutnya
   - [ ] Lock lambat
   - [ ] Ia memakai atomik
   > Kooperatif, bukan preemptif.
<!-- /quiz -->
