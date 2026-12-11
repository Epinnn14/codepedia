---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Mengapa macro tes mencetak `__LINE__`?
   - [x] Untuk menunjukkan pemeriksaan mana yang gagal
   - [ ] Demi kecepatan
   - [ ] Diwajibkan
   > Bersama ekspresi dan kedua nilainya.
2. Apa yang dicapai `do { … } while (0)` di dalam macro?
   - [x] Macro berperilaku seperti satu pernyataan, aman di dalam if/else
   - [ ] Mengulang selamanya
   - [ ] Tidak ada
   > Idiom macro yang klasik.
3. Flag mana yang membuat compiler melaporkan kemungkinan bug?
   - [x] `-Wall -Wextra`
   - [ ] `-O3`
   - [ ] `-c`
   > Tambahkan -Werror agar menjadi fatal.
<!-- /quiz -->

<!-- task -->
## Perbaiki pembagi tagihan

`split_bill(total, people, shares)` seharusnya mengisi `shares` dengan bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak, sehingga jumlah bagian sama dengan total; fungsi mengembalikan -1 untuk 0 orang dan 0 jika tidak. Starter berisi versi bermasalah dan runner tes yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki fungsinya agar semua tes lulus. Lalu, untuk setiap baris masukan `total orang` (orang paling banyak 20), cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris runner harus tetap pertama.

```c starter
#include <stdio.h>

int split_bill(long total, int people, long *shares) {
    // tulis kodemu di sini
    for (int i = 0; i < people; i++) {
        shares[i] = total / people;
    }
    return 0;
}

static int run = 0, passed = 0;

void check_split(long total, int people, const long *want, int want_status) {
    long got[20] = {0};
    int status = split_bill(total, people, got);
    int ok = status == want_status;
    for (int i = 0; ok && status == 0 && i < people; i++) {
        ok = got[i] == want[i];
    }
    run++;
    passed += ok;
}

int main(void) {
    check_split(100, 4, (long[]){25, 25, 25, 25}, 0);
    check_split(10, 3, (long[]){4, 3, 3}, 0);
    check_split(5, 0, NULL, -1);
    printf("tests %d/%d\n", passed, run);
    return 0;
}
```

```c solution
#include <stdio.h>

int split_bill(long total, int people, long *shares) {
    if (people <= 0) {
        return -1;
    }
    long base = total / people, extra = total % people;
    for (int i = 0; i < people; i++) {
        shares[i] = base + (i < extra ? 1 : 0);
    }
    return 0;
}

static int run = 0, passed = 0;

void check_split(long total, int people, const long *want, int want_status) {
    long got[20] = {0};
    int status = split_bill(total, people, got);
    int ok = status == want_status;
    for (int i = 0; ok && status == 0 && i < people; i++) {
        ok = got[i] == want[i];
    }
    run++;
    passed += ok;
}

int main(void) {
    check_split(100, 4, (long[]){25, 25, 25, 25}, 0);
    check_split(10, 3, (long[]){4, 3, 3}, 0);
    check_split(5, 0, NULL, -1);
    printf("tests %d/%d\n", passed, run);

    long total;
    int people;
    while (scanf("%ld %d", &total, &people) == 2) {
        long shares[20];
        if (split_bill(total, people, shares) != 0) {
            printf("error: no people\n");
            continue;
        }
        for (int i = 0; i < people; i++) {
            printf("%ld%s", shares[i], i + 1 < people ? " " : "\n");
        }
    }
    return 0;
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Teori.** Versi yang bermasalah hanya membagi, sehingga 10 / 3 memberi tiga bagian bernilai 3 dan satu rupiah hilang; dengan 0 orang ia membagi dengan nol, yang merupakan undefined behaviour. Tes-tesnya mengodekan kedua aturan: jumlah bagian sama dengan total, dan nol orang adalah error yang dilaporkan lewat nilai kembalian. Membagikan sisa kepada `total % people` orang pertama memperbaiki jumlahnya.

**Praktik.** Tulis kasus tepi sebagai tes sebelum memperbaiki; ketika runner mencetak `tests 3/3`, fungsinya sesuai spesifikasi.
<!-- /task -->

<!-- task -->
## Macro pemeriksa

Tulis macro `CHECK(name, got, want)` yang mencetak `ok <nama>` ketika kedua nilai `long long` sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan memperbarui penghitung lulus dan gagal. Setiap baris masukan berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` dengan bilangan bulat (yang pertama boleh negatif). Evaluasi ekspresinya, pakai `CHECK`, dan akhiri dengan `<lulus> passed, <gagal> failed`.

```c starter
#include <stdio.h>

static int passed = 0, failed = 0;

// tulis kodemu di sini

int main(void) {
    char name[32];
    long long a, b, want;
    char op;
    while (scanf("%31s %lld%c%lld %lld", name, &a, &op, &b, &want) == 5) {
        printf("%s\n", name);
    }
    return 0;
}
```

```c solution
#include <stdio.h>

static int passed = 0, failed = 0;

#define CHECK(name, got, want)                                                                     \
    do {                                                                                           \
        long long g_ = (got), w_ = (want);                                                         \
        if (g_ == w_) {                                                                            \
            passed++;                                                                              \
            printf("ok %s\n", (name));                                                             \
        } else {                                                                                   \
            failed++;                                                                              \
            printf("FAIL %s: got %lld, want %lld\n", (name), g_, w_);                              \
        }                                                                                          \
    } while (0)

long long eval(long long a, char op, long long b) {
    switch (op) {
        case '+': return a + b;
        case '-': return a - b;
        default: return a * b;
    }
}

int main(void) {
    char name[32];
    long long a, b, want;
    char op;
    while (scanf("%31s %lld%c%lld %lld", name, &a, &op, &b, &want) == 5) {
        CHECK(name, eval(a, op, b), want);
    }
    printf("%d passed, %d failed\n", passed, failed);
    return 0;
}
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Teori.** Pemeriksaan tes membandingkan, melaporkan kedua nilai saat gagal, dan menghitung hasilnya, persis seperti yang dilakukan `assert_eq` di bahasa lain tanpa menghentikan program. Menyimpan `got` dan `want` di variabel lokal mengevaluasi setiap argumen tepat sekali; `do { … } while (0)` menjadikan macro satu pernyataan.

**Praktik.** `%lld%c%lld` membaca `10-15` sebagai 10, `-`, 15, dan `-3+1` sebagai -3, `+`, 1. `long long` menampung 10¹⁰.
<!-- /task -->
