---
title: Testing dan debugging
level: advanced
minutes: 25
summary: assert, framework tes kecil yang dibangun dari macro, menguji kasus tepi, warning compiler dan sanitizer sebagai penemu bug dini, serta debugging dengan printf memakai __func__ dan __LINE__.
---

## Testing di C

C tidak punya test runner bawaan, jadi proyek memakai pustaka (Unity, CMocka, Check, criterion) atau segelintir macro. Gagasan intinya sama di mana-mana: panggil fungsi dengan input yang diketahui, bandingkan hasilnya dengan nilai yang diharapkan, dan laporkan file serta barisnya ketika berbeda. Simpan logika di fungsi yang menerima input dan mengembalikan output (tanpa mencetak di dalamnya), agar mudah diuji.

```c run
#include <stdio.h>
#include <string.h>

static int tests_run = 0, tests_failed = 0;

#define CHECK_EQ_INT(got, want)                                                                    \
    do {                                                                                           \
        int g_ = (got), w_ = (want);                                                               \
        tests_run++;                                                                               \
        if (g_ != w_) {                                                                            \
            tests_failed++;                                                                        \
            printf("FAIL %s:%d: %s is %d, want %d\n", __func__, __LINE__, #got, g_, w_);           \
        }                                                                                          \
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
```
```output
FAIL test_discount:31: discount(999, 50) is 500, want 499
FAIL test_vowels:37: count_vowels("AIR") is 0, want 2
6 run, 2 failed
```

Dua tes gagal, dan masing-masing memberi tahu dengan tepat di mana dan mengapa. `discount(999, 50)` menghasilkan 500 karena pembagian bilangan bulat membulatkan potongan `999 * 50 / 100` ke bawah menjadi 499 sebelum dikurangkan, jadi harapan 499 itulah yang salah; `count_vowels("AIR")` menghasilkan 0 karena `strchr` membedakan huruf besar kecil, jadi kodenya yang salah. Tes yang gagal selalu berarti salah satu dari keduanya, dan pesannya membantumu memutuskan yang mana. `#got` mengubah ekspresi menjadi string, dan `do { … } while (0)` membuat macro berperilaku seperti satu pernyataan.

## Biarkan perkakas menemukan bug lebih awal

- Kompilasi dengan warning menyala: `cc -Wall -Wextra -Werror` menangkap variabel yang tidak dipakai, format `printf` yang salah, return yang hilang, dan `if (x = 0)`.
- **Sanitizer** menambahkan pemeriksaan saat berjalan di desktop: `-fsanitize=address` melaporkan akses di luar batas, use-after-free, dan kebocoran beserta stack trace; `-fsanitize=undefined` melaporkan overflow bertanda dan shift yang salah.
- Debugger (`gdb`, `lldb`) berhenti saat crash dan menampilkan call stack serta variabel.

```text
$ cc -Wall -Wextra -g -fsanitize=address,undefined main.c -o main && ./main
==4211==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x602000000014
WRITE of size 4 at 0x602000000014 thread T0
    #0 0x4011d6 in fill main.c:7
    #1 0x401243 in main main.c:13
```

## Debugging dengan printf

Mencetak nilai di titik-titik penting tetap menjadi cara tercepat memahami loop yang berperilaku aneh. Cetak ke `stderr` agar tidak bercampur dengan output sebenarnya, dan sertakan `__func__` serta `__LINE__` agar kamu tahu dari mana setiap baris berasal. Macro kecil yang bisa dimatikan menjauhkan cetakan ini dari build rilis.

```c run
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
```
```output
digit sum of 4096 is 19
[digit_sum:13] n=4096 sum=0
[digit_sum:13] n=409 sum=6
[digit_sum:13] n=40 sum=15
[digit_sum:13] n=4 sum=15
```

Mengatur `DEBUG` menjadi 0 mengubah setiap `TRACE` menjadi kosong, tanpa biaya saat berjalan. Baris trace muncul setelah hasilnya di sini karena standard error ditampilkan setelah standard output.

<!-- quiz -->
1. Apakah C standar menyertakan framework unit test?
   - [ ] Ya
   - [x] Tidak, pakai pustaka atau beberapa macro
   - [ ] Hanya assert.h yang cukup untuk laporan
   > Unity, CMocka, dan Check umum dipakai.
2. Apa yang dilakukan `#got` di dalam macro?
   - [x] Mengubah teks sumber argumennya menjadi string
   - [ ] Menjadikannya komentar
   - [ ] Menghitungnya
   > Ia mencetak ekspresi yang gagal.
3. Apa yang ditangkap `-fsanitize=address`?
   - [x] Akses di luar batas, use-after-free, dan kebocoran
   - [ ] Error sintaks
   - [ ] Kode yang lambat
   > Ia menambahkan pemeriksaan saat berjalan.
4. Mengapa mencetak baris debug ke stderr?
   - [x] Agar tetap terpisah dari output sebenarnya
   - [ ] stderr lebih cepat
   - [ ] stdout tidak bisa mencetak angka
   > Program yang membaca outputmu tidak bingung.
<!-- /quiz -->
