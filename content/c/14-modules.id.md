---
title: Modul dan paket
level: intermediate
minutes: 25
summary: Memecah program menjadi file .c dan .h, deklarasi versus definisi, include guard, static untuk fungsi privat, global extern, preprocessor, dan membangun dengan make.
---

## File header dan source

Modul C adalah sepasang file. **Header** (`money.h`) berisi deklarasi: prototipe, definisi tipe, dan konstanta yang dibutuhkan file lain. **File source** (`money.c`) berisi definisinya. File lain melakukan `#include "money.h"` (tanda kutip untuk header milikmu, kurung siku untuk header sistem), dan compiler mengompilasi setiap `.c` secara terpisah sebelum **linker** menggabungkannya menjadi satu program.

```c
// money.h
#ifndef MONEY_H   // include guard: the body is read only once
#define MONEY_H

#include <stddef.h>

void rupiah(long amount, char *out, size_t size);

#endif

// money.c
#include "money.h"
#include <stdio.h>

static void group(char *s) { … }  // static: invisible outside money.c

void rupiah(long amount, char *out, size_t size) { … }

// main.c
#include "money.h"
int main(void) { … rupiah(1250000, buf, sizeof buf); … }
```

```text
$ cc -Wall -c money.c          # -> money.o
$ cc -Wall -c main.c           # -> main.o
$ cc money.o main.o -o shop    # link
```

**Include guard** (`#ifndef` / `#define` / `#endif`, atau `#pragma once`) mencegah sebuah header tertempel dua kali ketika beberapa file meng-include-nya. Fungsi atau global yang `static` bersifat privat bagi file `.c`-nya, satu-satunya bentuk enkapsulasi di C; apa pun tanpa `static` terlihat oleh seluruh program, jadi beri fungsi publik awalan seperti `money_`.

## Satu file, gagasan yang sama

Runner di halaman ini mengompilasi satu `main.c`, jadi contohnya menyimpan bagian-bagian modul dalam satu file tetapi menandai mana yang akan publik dan mana yang privat.

```c run
#include <stdio.h>
#include <string.h>

/* ---- money module: public API ---- */
void money_rupiah(long amount, char *out, size_t size);

/* ---- money module: private parts ---- */
static const char SEPARATOR = '.';

static void insert_separators(const char *digits, char *out, size_t size) {
    size_t len = strlen(digits), j = 0;
    for (size_t i = 0; i < len && j + 1 < size; i++) {
        if (i > 0 && (len - i) % 3 == 0 && j + 2 < size) {
            out[j++] = SEPARATOR;
        }
        out[j++] = digits[i];
    }
    out[j] = '\0';
}

void money_rupiah(long amount, char *out, size_t size) {
    char digits[24], grouped[32];
    snprintf(digits, sizeof digits, "%ld", amount < 0 ? -amount : amount);
    insert_separators(digits, grouped, sizeof grouped);
    snprintf(out, size, "%sRp%s", amount < 0 ? "-" : "", grouped);
}

/* ---- main.c ---- */
int main(void) {
    long amounts[] = {0, 999, 1000, 1250000, -38500};
    char buf[32];
    for (int i = 0; i < 5; i++) {
        money_rupiah(amounts[i], buf, sizeof buf);
        printf("%s\n", buf);
    }
    return 0;
}
```
```output
Rp0
Rp999
Rp1.000
Rp1.250.000
-Rp38.500
```

## Preprocessor

Baris yang diawali `#` ditangani sebelum kompilasi. `#include` menempelkan sebuah file, `#define` membuat macro, dan `#if` / `#ifdef` menyertakan kode secara bersyarat, misalnya per sistem operasi atau untuk build debug. Macro adalah penggantian teks, jadi bungkus parameter dan seluruh badannya dengan kurung, dan utamakan fungsi `static inline` bila fungsi sudah cukup.

```c run
#include <stdio.h>

#define SQUARE_BAD(x) x *x
#define SQUARE(x) ((x) * (x))
#define DEBUG 1

static inline int square(int x) {
    return x * x;
}

int main(void) {
    printf("%d %d %d\n", SQUARE_BAD(2 + 3), SQUARE(2 + 3), square(2 + 3));
#if DEBUG
    printf("debug output is on\n");
#endif
#ifdef __wasm__
    printf("compiled for WebAssembly\n");
#else
    printf("compiled for a native CPU\n");
#endif
    printf("this is line %d of %s\n", __LINE__, __FILE__);
    return 0;
}
```
```output
11 25 25
debug output is on
compiled for WebAssembly
this is line 21 of /project/main.c
```

`SQUARE_BAD(2 + 3)` diperluas menjadi `2 + 3 * 2 + 3`, yang bernilai 11. Macro bawaan seperti `__LINE__`, `__FILE__`, dan `__wasm__` membuat kode bisa melaporkan posisinya atau menyesuaikan diri dengan platform. Proyek yang lebih besar memakai alat build (`make`, CMake, atau Meson) agar hanya mengompilasi file yang berubah.

<!-- quiz -->
1. Apa isi file header?
   - [x] Deklarasi yang dibutuhkan file lain
   - [ ] Semua badan fungsi
   - [ ] main
   > Definisi berada di file .c.
2. Apa yang dilakukan `static` pada fungsi tingkat atas?
   - [x] Menjadikannya privat bagi file .c-nya
   - [ ] Membuatnya lebih cepat
   - [ ] Mempertahankan nilai di antara pemanggilan
   > Di dalam fungsi, static berarti hal lain.
3. Mengapa header butuh include guard?
   - [x] Agar header yang sama tidak tertempel dua kali
   - [ ] Demi keamanan
   - [ ] Untuk mempercepat linking
   > Definisi tipe ganda adalah error.
4. Berapa `SQUARE_BAD(2 + 3)` dengan `#define SQUARE_BAD(x) x * x`?
   - [ ] 25
   - [x] 11
   - [ ] 10
   > Macro mengganti teks, bukan nilai.
<!-- /quiz -->
