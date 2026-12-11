---
title: Ujian: List, array, dan tuple
---

<!-- quiz -->
1. Apa yang diterima fungsi ketika kamu mengirim array `int` kepadanya?
   - [ ] Salinan array
   - [x] Pointer ke elemen pertama
   - [ ] Panjangnya
   > Kirim panjangnya secara terpisah.
2. Argumen apa yang dibutuhkan `qsort`?
   - [x] Array, jumlah, ukuran elemen, fungsi pembanding
   - [ ] Hanya array
   - [ ] Array dan jumlah
   > Ia bekerja untuk tipe elemen apa pun.
3. Apa yang dikembalikan `realloc` ketika gagal?
   - [ ] Pointer lama
   - [x] `NULL`, dengan blok lama tidak tersentuh
   - [ ] Program keluar
   > Simpan pointer lama sampai berhasil.
<!-- /quiz -->

<!-- task -->
## Papan peringkat

Setiap baris berisi `nama skor` (nama paling banyak 15 huruf, paling banyak 100 pemain). Cetak pemain terurut berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad (`strcmp`). Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat (1, 2, 2, 4). Pakai `qsort`.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[16];
    int score;
} Player;

int main(void) {
    Player players[100];
    size_t n = 0;
    while (n < 100 && scanf("%15s %d", players[n].name, &players[n].score) == 2) {
        n++;
    }
    // tulis kodemu di sini
    printf("%zu\n", n);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[16];
    int score;
} Player;

int by_rank(const void *a, const void *b) {
    const Player *x = a, *y = b;
    if (x->score != y->score) {
        return (y->score > x->score) - (y->score < x->score);
    }
    return strcmp(x->name, y->name);
}

int main(void) {
    Player players[100];
    size_t n = 0;
    while (n < 100 && scanf("%15s %d", players[n].name, &players[n].score) == 2) {
        n++;
    }
    qsort(players, n, sizeof players[0], by_rank);
    size_t rank = 0;
    for (size_t i = 0; i < n; i++) {
        if (i == 0 || players[i].score != players[i - 1].score) {
            rank = i + 1;
        }
        printf("%zu. %s %d\n", rank, players[i].name, players[i].score);
    }
    return 0;
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Teori.** Pembanding menerima `const void *` lalu mengubahnya menjadi `const Player *`. Membandingkan `y` dengan `x` mengurutkan dari tinggi ke rendah; nilai seri diteruskan ke `strcmp` pada nama. `qsort` tidak stabil, jadi pemutus seri harus menjadi bagian dari pembanding. Peringkat bersama hanya berubah ketika skornya berbeda dari pemain sebelumnya, lalu melompat ke posisi `i + 1`.

**Praktik.** `(y > x) - (y < x)` memberi -1, 0, atau 1 tanpa risiko overflow dari pengurangan.
<!-- /task -->

<!-- task -->
## List angka yang bisa bertambah

Baca bilangan bulat sampai input habis (jumlahnya bisa berapa saja). Simpan dalam array yang bertambah dengan `realloc`, menggandakan kapasitasnya mulai dari 2. Cetak `count <n> capacity <c>`, lalu angka-angkanya dalam urutan terbalik dipisah spasi (baris kosong jika tidak ada).

```c starter
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *items = NULL;
    size_t len = 0, cap = 0;
    int value;
    while (scanf("%d", &value) == 1) {
        // tulis kodemu di sini
    }
    printf("count %zu capacity %zu\n", len, cap);
    free(items);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *items = NULL;
    size_t len = 0, cap = 0;
    int value;
    while (scanf("%d", &value) == 1) {
        if (len == cap) {
            size_t new_cap = cap ? cap * 2 : 2;
            int *bigger = realloc(items, new_cap * sizeof *bigger);
            if (bigger == NULL) {
                free(items);
                return 1;
            }
            items = bigger;
            cap = new_cap;
        }
        items[len++] = value;
    }
    printf("count %zu capacity %zu\n", len, cap);
    for (size_t i = len; i > 0; i--) {
        printf("%d%s", items[i - 1], i > 1 ? " " : "");
    }
    printf("\n");
    free(items);
    return 0;
}
```

```tests
in:
1 2 3
out:
count 3 capacity 4
3 2 1
---
in:
5
-1
7
8
9
out:
count 5 capacity 8
9 8 7 -1 5
---
in:
out:
count 0 capacity 0
```

<!-- explain -->
**Teori.** Menggandakan kapasitas berarti hanya sedikit pemanggilan `realloc` bahkan untuk banyak item, sehingga menambahkan item cepat secara rata-rata. `realloc(NULL, size)` berperilaku seperti `malloc`, sehingga alokasi pertama memakai jalur kode yang sama. Simpan ke variabel sementara agar kegagalan tidak menghilangkan blok lama.

**Praktik.** Menghitung mundur dengan `size_t` memakai `i > 0` dan `i - 1`, karena `i >= 0` untuk unsigned selalu benar.
<!-- /task -->
