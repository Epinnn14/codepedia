---
title: Ujian: Konkurensi dan async
---

<!-- quiz -->
1. Apa yang melindungi data bersama antar pthread?
   - [x] Mutex (pthread_mutex_lock / unlock)
   - [ ] Komentar
   - [ ] const
   > Atau operasi atomik untuk nilai sederhana.
2. Apa yang dikembalikan `atomic_fetch_add(&n, 1)`?
   - [ ] Nilai baru
   - [x] Nilai lama
   - [ ] Tidak ada
   > Tambahkan 1 untuk mendapat nilai baru.
3. Dalam event loop kooperatif, apa yang terjadi jika satu task menghitung sangat lama?
   - [x] Task lain terhalang sampai ia kembali
   - [ ] Ia dipindah ke core lain
   - [ ] Tidak ada
   > Task harus sering menyerahkan giliran.
<!-- /quiz -->

<!-- task -->
## Penjadwal round-robin

Simulasikan task kooperatif. Setiap baris masukan berisi `nama kerja` (nama paling banyak 15 huruf, kerja 1 sampai 1000, paling banyak 20 task). Penjadwal memberi setiap task yang belum selesai, sesuai urutan masukan, jatah paling banyak 3 unit per putaran. Cetak `<nama> ran <unit>, <sisa> left` untuk setiap jatah, dan `<nama> finished at round <r>` ketika kerja sebuah task mencapai 0. Akhiri dengan `rounds <r>`.

```c starter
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
    // tulis kodemu di sini
    printf("rounds 0\n");
    return 0;
}
```

```c solution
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
```

```tests
in:
a 4
b 2
out:
a ran 3, 1 left
b ran 2, 0 left
b finished at round 1
a ran 1, 0 left
a finished at round 2
rounds 2
---
in:
solo 7
out:
solo ran 3, 4 left
solo ran 3, 1 left
solo ran 1, 0 left
solo finished at round 3
rounds 3
---
in:
x 3
y 3
z 1
out:
x ran 3, 0 left
x finished at round 1
y ran 3, 0 left
y finished at round 1
z ran 1, 0 left
z finished at round 1
rounds 1
```

<!-- explain -->
**Teori.** Multitasking kooperatif memberi setiap task giliran dan memercayainya berhenti setelah jatah kecil; penjadwal menyimpan kemajuan setiap task di struct-nya, sehingga task melanjutkan tepat dari tempat ia berhenti. Karena hanya satu task yang berjalan pada satu waktu, tidak butuh lock. Penjadwal sistem operasi melakukan hal yang sama dengan jatah waktu, tetapi juga bisa menyela task (preemption).

**Praktik.** Penghitung `remaining` mengakhiri loop tanpa memindai ulang semua task.
<!-- /task -->

<!-- task -->
## Penghitung atomik

Sebuah server mencatat kunjungan dengan penghitung `atomic_int`, satu per halaman dalam daftar tetap: `/home`, `/shop`, `/cart`, `/help`. Setiap baris masukan adalah sebuah path; tambah penghitungnya dengan `atomic_fetch_add` lalu cetak `<path> #<n>` dengan jumlah baru halaman itu, atau `<path> 404` untuk path yang tidak dikenal. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah>`.

```c starter
#include <stdatomic.h>
#include <stdio.h>
#include <string.h>

static const char *PAGES[] = {"/home", "/shop", "/cart", "/help"};
static atomic_int counts[4];

int main(void) {
    char path[64];
    while (scanf("%63s", path) == 1) {
        // tulis kodemu di sini
        printf("%s\n", path);
    }
    return 0;
}
```

```c solution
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
```

```tests
in:
/home
/shop
/home
out:
/home #1
/shop #1
/home #2
/home 2
/shop 1
total 3
---
in:
/admin
out:
/admin 404
total 0
---
in:
/help
/cart
/x
/help
out:
/help #1
/cart #1
/x 404
/help #2
/cart 1
/help 2
total 3
```

<!-- explain -->
**Teori.** `atomic_fetch_add` melakukan baca, tambah, dan tulis sebagai satu langkah yang tidak terbagi dan mengembalikan nilai **lama**, jadi menambahkan 1 memberi nomor kunjungan ini. Dengan beberapa thread yang menangani permintaan, `counts[i]++` biasa bisa kehilangan pembaruan; versi atomik tidak. Atomik static dimulai dari nol seperti variabel static lainnya.

**Praktik.** `atomic_load` membaca nilai yang konsisten untuk ringkasannya.
<!-- /task -->
