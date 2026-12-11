---
title: Error dan exception
level: intermediate
minutes: 30
summary: C tidak punya exception: kode kembalian, out-parameter, errno dan strerror, memeriksa setiap pemanggilan, membersihkan dengan satu jalur keluar, dan assert untuk bug.
---

## Error adalah nilai kembalian

C tidak punya exception. Fungsi yang bisa gagal menyatakannya lewat nilai kembalian, dan pemanggil langsung memeriksanya. Konvensi yang umum:

- Kembalikan `0` untuk berhasil dan kode error bukan nol untuk gagal, lalu kirim hasil keluar lewat parameter pointer.
- Kembalikan pointer, dengan `NULL` berarti gagal (`malloc`, `fopen`, `strchr`).
- Kembalikan jumlah, dengan jumlah yang lebih kecil berarti ada masalah (`scanf`, `fread`).

Mengabaikan nilai kembalian adalah sumber bug C yang paling umum.

<!-- diagram: exception-flow -->

```c run
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

typedef enum { OK = 0, ERR_EMPTY, ERR_NOT_NUMBER, ERR_RANGE } ParseError;

const char *error_text(ParseError e) {
    switch (e) {
        case OK: return "ok";
        case ERR_EMPTY: return "empty input";
        case ERR_NOT_NUMBER: return "not a number";
        case ERR_RANGE: return "age out of range";
    }
    return "unknown error";
}

ParseError parse_age(const char *text, int *out) {
    if (text[0] == '\0') {
        return ERR_EMPTY;
    }
    char *end;
    errno = 0;
    long n = strtol(text, &end, 10);
    if (*end != '\0') {
        return ERR_NOT_NUMBER;
    }
    if (errno == ERANGE || n < 0 || n > 150) {
        return ERR_RANGE;
    }
    *out = (int)n;
    return OK;
}

int main(void) {
    const char *inputs[] = {"42", "abc", "200", "", "99999999999999999999"};
    for (int i = 0; i < 5; i++) {
        int age;
        ParseError e = parse_age(inputs[i], &age);
        if (e == OK) {
            printf("\"%s\": age %d\n", inputs[i], age);
        } else {
            printf("\"%s\": error %d, %s\n", inputs[i], e, error_text(e));
        }
    }
    return 0;
}
```
```output
"42": age 42
"abc": error 2, not a number
"200": error 3, age out of range
"": error 1, empty input
"99999999999999999999": error 3, age out of range
```

Hasilnya keluar lewat `int *out`, dan nilai kembalian disisihkan untuk error. `enum` memberi setiap error sebuah nama dan `error_text` mengubahnya menjadi pesan, versi C dari class exception yang membawa pesan.

## errno dan strerror

Banyak fungsi pustaka melaporkan alasan kegagalan di variabel global `errno` (dari `<errno.h>`); `strerror(errno)` mengubahnya menjadi pesan yang mudah dibaca dan `perror("konteks")` mencetak pesan itu ke stderr. Baca `errno` hanya tepat setelah pemanggilan yang melaporkan kegagalan, karena pemanggilan yang berhasil bisa meninggalkan nilai lama di dalamnya.

```c run
#include <errno.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *f = fopen("settings.ini", "r");
    if (f == NULL) {
        printf("could not open settings.ini: %s (errno %d)\n", strerror(errno), errno);
        printf("using defaults\n");
    } else {
        fclose(f);
    }
    return 0;
}
```
```output
could not open settings.ini: No such file or directory (errno 44)
using defaults
```

## Membersihkan di setiap jalur

Ketika sebuah fungsi memperoleh beberapa sumber daya (memori, file) dan setiap langkah bisa gagal, setiap kegagalan harus melepaskan apa yang sudah diperoleh. Pola C yang idiomatis adalah satu bagian pembersihan di akhir, dicapai dengan `goto`: setiap kegagalan melompat ke sana, dan pembersihan membebaskan apa pun yang bukan `NULL`. Pola ini menghindari pengulangan kode pembersihan di setiap cabang.

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// copies text into two new buffers; returns 0 on success, -1 on failure
int make_pair(const char *text, char **upper_out, char **reversed_out) {
    int status = -1;
    size_t n = strlen(text);
    char *upper = NULL, *reversed = NULL;

    upper = malloc(n + 1);
    if (upper == NULL) {
        goto cleanup;
    }
    reversed = malloc(n + 1);
    if (reversed == NULL) {
        goto cleanup;
    }
    for (size_t i = 0; i < n; i++) {
        upper[i] = (text[i] >= 'a' && text[i] <= 'z') ? text[i] - 32 : text[i];
        reversed[i] = text[n - 1 - i];
    }
    upper[n] = reversed[n] = '\0';
    *upper_out = upper;
    *reversed_out = reversed;
    upper = reversed = NULL; // ownership passed to the caller
    status = 0;

cleanup:
    free(upper); // free(NULL) does nothing
    free(reversed);
    return status;
}

int main(void) {
    char *up, *rev;
    if (make_pair("nasi goreng", &up, &rev) == 0) {
        printf("%s / %s\n", up, rev);
        free(up);
        free(rev);
    }
    return 0;
}
```
```output
NASI GORENG / gnerog isan
```

`free(NULL)` didefinisikan untuk tidak melakukan apa pun, yang membuat blok pembersihan tetap sederhana. Mengatur pointer lokal menjadi `NULL` setelah menyerahkannya ke pemanggil mencegah pembersihan membebaskan memori yang kini dimiliki pemanggil.

## assert untuk bug

`assert(kondisi)` dari `<assert.h>` menghentikan program dengan pesan ketika kondisinya salah. Pakai untuk hal yang hanya bisa salah jika programnya sendiri keliru (invarian yang rusak), jangan untuk input pengguna yang salah atau file yang tidak ada. Membangun dengan `-DNDEBUG` menghapus semua assert, jadi jangan pernah menaruh pekerjaan penting di dalamnya.

<!-- quiz -->
1. Bagaimana fungsi C biasanya melaporkan kegagalan?
   - [ ] Dengan melempar exception
   - [x] Lewat nilai kembaliannya, seperti -1, bukan nol, atau NULL
   - [ ] Dengan mencetak
   > Pemanggil harus memeriksanya.
2. Kapan `errno` bermakna?
   - [ ] Selalu
   - [x] Tepat setelah pemanggilan yang melaporkan kegagalan
   - [ ] Hanya saat program mulai
   > Pemanggilan yang berhasil bisa meninggalkan nilai lama.
3. Mengapa memakai `goto cleanup` di C?
   - [x] Untuk melepas sumber daya di satu tempat pada setiap jalur kegagalan
   - [ ] Lebih cepat
   - [ ] Untuk mengulang
   > Satu jalur keluar, tanpa pembersihan yang berulang.
4. Apakah `assert` sebaiknya memeriksa input pengguna?
   - [ ] Ya
   - [x] Tidak, assert untuk bug dan bisa dihapus saat kompilasi
   - [ ] Hanya angka
   > NDEBUG menghapusnya.
<!-- /quiz -->
