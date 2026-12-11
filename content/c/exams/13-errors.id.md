---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Apa yang dikembalikan `malloc` ketika gagal?
   - [x] `NULL`
   - [ ] -1
   - [ ] Melempar exception
   > Selalu periksa sebelum memakai pointer-nya.
2. Apa yang dilakukan `free(NULL)`?
   - [ ] Crash
   - [x] Tidak ada, itu diizinkan
   - [ ] Membebaskan semuanya
   > Itu menjaga kode pembersihan tetap sederhana.
3. Mengapa mengembalikan kode error dan mengirim hasil lewat pointer?
   - [x] Semua kemungkinan nilai hasil tetap bisa dipakai, dan error-nya terpisah
   - [ ] Lebih cepat
   - [ ] C mewajibkannya
   > Penanda seperti -1 bisa jadi hasil yang sah.
<!-- /quiz -->

<!-- task -->
## Validator konfigurasi

Setiap baris berisi `kunci=nilai`. Tulis `int parse_line(const char *line, char *key, size_t key_size, long *value)` yang mengembalikan `0` jika berhasil atau kode error: `1` tidak ada `=`, `2` kunci kosong, `3` angka salah (nilainya harus bilangan bulat dari 0 sampai 65535). Fungsi `error_text` mengubah kode menjadi `missing '='`, `empty key`, dan `bad number`. Cetak `<kunci> = <nilai>` atau `line <n>: <error>`, dengan nomor baris mulai dari 1. Kunci paling banyak 31 karakter; buang spasi di sekitar kunci dan nilai.

```c starter
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int parse_line(const char *line, char *key, size_t key_size, long *value) {
    // tulis kodemu di sini
    return 1;
}

int main(void) {
    char line[256], key[32];
    long value;
    int n = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        n++;
        printf("line %d: code %d\n", n, parse_line(line, key, sizeof key, &value));
    }
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

const char *error_text(int code) {
    switch (code) {
        case 1: return "missing '='";
        case 2: return "empty key";
        case 3: return "bad number";
    }
    return "unknown error";
}

int parse_line(const char *line, char *key, size_t key_size, long *value) {
    const char *eq = strchr(line, '=');
    if (eq == NULL) {
        return 1;
    }
    const char *start = line, *stop = eq;
    while (start < stop && isspace((unsigned char)*start)) {
        start++;
    }
    while (stop > start && isspace((unsigned char)stop[-1])) {
        stop--;
    }
    if (start == stop) {
        return 2;
    }
    snprintf(key, key_size, "%.*s", (int)(stop - start), start);

    const char *text = eq + 1;
    char *end;
    long n = strtol(text, &end, 10);
    while (isspace((unsigned char)*end)) {
        end++;
    }
    if (end == text || *end != '\0' || n < 0 || n > 65535) {
        return 3;
    }
    *value = n;
    return 0;
}

int main(void) {
    char line[256], key[32];
    long value;
    int n = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        n++;
        int code = parse_line(line, key, sizeof key, &value);
        if (code == 0) {
            printf("%s = %ld\n", key, value);
        } else {
            printf("line %d: %s\n", n, error_text(code));
        }
    }
    return 0;
}
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Teori.** C tidak punya exception, jadi `parse_line` mengembalikan kode (0 untuk berhasil) dan mengirim hasil sebenarnya keluar lewat `key` dan `value`. Fungsi terpisah memetakan kode ke pesan, menjauhkan kata-kata dari parser. `strtol` melewati spasi di awal; spasi di belakang dilewati secara manual sebelum memeriksa bahwa tidak ada hal lain yang menyusul.

**Praktik.** `%.*s` menyalin tepat bagian kunci yang sudah dipangkas tanpa mengubah baris inputnya.
<!-- /task -->

<!-- task -->
## Rantai pembagian aman

Setiap baris berisi angka awal diikuti pembagi (bilangan bulat, paling banyak 20 per baris). Bagi angka awal dengan setiap pembagi secara bergiliran memakai pembagian bilangan bulat. Tulis `int chain(const long *nums, size_t n, long *out)` yang mengembalikan 0 jika berhasil atau -1 jika ada pembagi nol. Cetak hasilnya, `undefined` untuk pembagi nol, atau `invalid` ketika ada kata di baris itu yang bukan angka.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int chain(const long *nums, size_t n, long *out) {
    // tulis kodemu di sini
    return -1;
}

int main(void) {
    char line[512];
    while (fgets(line, sizeof line, stdin) != NULL) {
        printf("%s", line);
    }
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int chain(const long *nums, size_t n, long *out) {
    if (n == 0) {
        return -1;
    }
    long acc = nums[0];
    for (size_t i = 1; i < n; i++) {
        if (nums[i] == 0) {
            return -1;
        }
        acc /= nums[i];
    }
    *out = acc;
    return 0;
}

int main(void) {
    char line[512];
    while (fgets(line, sizeof line, stdin) != NULL) {
        long nums[20];
        size_t n = 0;
        int valid = 1;
        for (char *word = strtok(line, " \t\n"); word && n < 20; word = strtok(NULL, " \t\n")) {
            char *end;
            nums[n] = strtol(word, &end, 10);
            if (*end != '\0') {
                valid = 0;
                break;
            }
            n++;
        }
        long result;
        if (!valid) {
            printf("invalid\n");
        } else if (chain(nums, n, &result) == 0) {
            printf("%ld\n", result);
        } else {
            printf("undefined\n");
        }
    }
    return 0;
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Teori.** Membagi dengan nol di C adalah undefined behaviour (bisa crash atau menghentikan program diam-diam), jadi fungsinya memeriksa setiap pembagi **sebelum** membagi dan melaporkan masalahnya lewat nilai kembalian. Pembagian bilangan bulat memotong ke arah nol, jadi -9 / 2 adalah -4.

**Praktik.** `strtok` memecah baris menjadi kata; `*end != '\0'` setelah `strtol` menangkap kata seperti `two`.
<!-- /task -->
