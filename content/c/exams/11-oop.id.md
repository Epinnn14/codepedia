---
title: Ujian: Class, struct, dan objek
---

<!-- quiz -->
1. Bagaimana C meniru method?
   - [x] Fungsi yang parameter pertamanya pointer ke struct
   - [ ] Dengan kata kunci class
   - [ ] Tidak bisa
   > C++ mengirim `this` dengan cara yang sama.
2. Apa yang dilakukan designated initializer seperti `{.qty = 2}` pada field lain?
   - [ ] Membiarkan sampah
   - [x] Mengaturnya menjadi nol
   - [ ] Menyalin qty
   > Inisialisasi sebagian membuat sisanya nol.
3. Apa itu enum di C?
   - [x] Konstanta integer bernama
   - [ ] Daftar string
   - [ ] Sebuah class
   > Setiap nama adalah nilai int.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Definisikan `typedef struct { char owner[32]; long balance; } Account;` dengan `void deposit(Account *a, long n)` dan `int withdraw(Account *a, long n)` (mengembalikan 0 dan tidak mengubah apa pun ketika dana kurang). Baris pertama masukan adalah pemiliknya; setiap baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.

```c starter
#include <stdio.h>
#include <string.h>

typedef struct {
    char owner[32];
    long balance;
} Account;

// tulis kodemu di sini

int main(void) {
    Account acc = {0};
    if (scanf("%31s", acc.owner) != 1) {
        return 1;
    }
    printf("%s: %ld\n", acc.owner, acc.balance);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <string.h>

typedef struct {
    char owner[32];
    long balance;
} Account;

void deposit(Account *a, long n) {
    a->balance += n;
}

int withdraw(Account *a, long n) {
    if (n > a->balance) {
        return 0;
    }
    a->balance -= n;
    return 1;
}

int main(void) {
    Account acc = {0};
    if (scanf("%31s", acc.owner) != 1) {
        return 1;
    }
    char cmd[16];
    long n;
    while (scanf("%15s %ld", cmd, &n) == 2) {
        int ok = 1;
        if (strcmp(cmd, "deposit") == 0) {
            deposit(&acc, n);
        } else {
            ok = withdraw(&acc, n);
        }
        if (ok) {
            printf("ok %ld\n", acc.balance);
        } else {
            printf("error: insufficient funds (%ld)\n", acc.balance);
        }
    }
    printf("%s: %ld\n", acc.owner, acc.balance);
    return 0;
}
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Teori.** Fungsi yang mengubah rekening menerima `Account *` dan memakai `->` untuk menjangkau field-nya; mengirim struct sebagai nilai hanya akan mengubah salinannya. `withdraw` melaporkan kegagalan lewat nilai kembaliannya dan tidak menyentuh saldo, sehingga rekening tidak pernah bisa negatif.

**Praktik.** `Account acc = {0};` dimulai dengan pemilik kosong dan saldo nol.
<!-- /task -->

<!-- task -->
## Bangun datar dengan tagged union

Definisikan `typedef enum { CIRCLE, RECT, TRIANGLE } Kind;` dan struct yang menyimpan jenis serta angka-angkanya, dengan fungsi `area` dan `perimeter` yang melakukan `switch` pada jenisnya. Setiap baris berisi `circle r`, `rect w h`, atau `triangle a b c`; cetak `<jenis> area=<a> perimeter=<p>` dengan dua desimal. Pakai 3.14159265358979 untuk pi dan rumus Heron untuk segitiga.

```c starter
#include <math.h>
#include <stdio.h>
#include <string.h>

typedef enum { CIRCLE, RECT, TRIANGLE } Kind;

// tulis kodemu di sini

int main(void) {
    char kind[16];
    while (scanf("%15s", kind) == 1) {
        printf("%s\n", kind);
        scanf("%*[^\n]");
    }
    return 0;
}
```

```c solution
#include <math.h>
#include <stdio.h>
#include <string.h>

typedef enum { CIRCLE, RECT, TRIANGLE } Kind;

typedef struct {
    Kind kind;
    double a, b, c;
} Shape;

static const double PI = 3.14159265358979;

double area(const Shape *s) {
    switch (s->kind) {
        case CIRCLE: return PI * s->a * s->a;
        case RECT: return s->a * s->b;
        case TRIANGLE: {
            double p = (s->a + s->b + s->c) / 2;
            return sqrt(p * (p - s->a) * (p - s->b) * (p - s->c));
        }
    }
    return 0;
}

double perimeter(const Shape *s) {
    switch (s->kind) {
        case CIRCLE: return 2 * PI * s->a;
        case RECT: return 2 * (s->a + s->b);
        case TRIANGLE: return s->a + s->b + s->c;
    }
    return 0;
}

int main(void) {
    char kind[16];
    while (scanf("%15s", kind) == 1) {
        Shape s = {0};
        if (strcmp(kind, "circle") == 0) {
            s.kind = CIRCLE;
            scanf("%lf", &s.a);
        } else if (strcmp(kind, "rect") == 0) {
            s.kind = RECT;
            scanf("%lf %lf", &s.a, &s.b);
        } else {
            s.kind = TRIANGLE;
            scanf("%lf %lf %lf", &s.a, &s.b, &s.c);
        }
        printf("%s area=%.2f perimeter=%.2f\n", kind, area(&s), perimeter(&s));
    }
    return 0;
}
```

```tests
in:
circle 1
out:
circle area=3.14 perimeter=6.28
---
in:
rect 2 3.5
triangle 3 4 5
out:
rect area=7.00 perimeter=11.00
triangle area=6.00 perimeter=12.00
---
in:
circle 2.5
triangle 2 2 2
out:
circle area=19.63 perimeter=15.71
triangle area=1.73 perimeter=6.00
```

<!-- explain -->
**Teori.** Struct dengan field `kind` dan `switch` padanya adalah **tagged union**, versi C dari hierarki class dengan kumpulan varian yang tetap. Dengan semua nilai enum tertangani dan tanpa `default`, compiler (dengan `-Wswitch`) memperingatkan ketika jenis baru ditambahkan tetapi belum ditangani. Rumus Heron: dengan `p` setengah keliling, luas = √(p(p−a)(p−b)(p−c)).

**Praktik.** Blok `{ … }` setelah `case TRIANGLE:` memungkinkan deklarasi variabel lokal di sana.
<!-- /task -->
