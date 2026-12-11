---
title: Ujian: Idiom dan gaya
---

<!-- quiz -->
1. Mana yang lebih aman untuk menyusun string di buffer tetap?
   - [ ] `sprintf(buf, …)`
   - [x] `snprintf(buf, sizeof buf, …)`
   - [ ] `strcpy`
   > Ia tidak pernah menulis melewati buffer.
2. Apa yang dilakukan `{[SIZE_LARGE] = 26000}` di penginisialisasi array?
   - [x] Mengatur elemen di indeks SIZE_LARGE
   - [ ] Membuat map
   - [ ] Tidak ada
   > Penginisialisasi array bertanda menjaga tabel tetap selaras dengan enum.
3. Mengapa memakai `const` pada parameter pointer yang hanya dibaca?
   - [x] Mendokumentasikan dan menegakkan bahwa fungsi tidak akan mengubah datanya
   - [ ] Lebih cepat
   - [ ] Diwajibkan
   > Pemanggil bisa mengirim data hanya-baca dengan aman.
<!-- /quiz -->

<!-- task -->
## Refaktor ke idiom

Starter-nya berjalan tetapi memakai `int` untuk ukuran, angka ajaib, dan `sprintf` tanpa pemeriksaan. Tulis ulang `void summary(const long *nums, size_t n, char *out, size_t out_size)` secara idiomatis (indeks `size_t`, input `const`, `snprintf` dengan ukuran buffer). Fungsi itu menulis `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berupa `-` ketika tidak ada angka. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat bersih (paling banyak 100), lalu cetak ringkasannya.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void summary(long *nums, int n, char *out) {
    long sum = 0, max = -999999999;
    int evens = 0;
    for (int i = 0; i < n; i++) {
        sum = sum + nums[i];
        if (nums[i] > max)
            max = nums[i];
        if (nums[i] % 2 == 0)
            evens = evens + 1;
    }
    // tulis kodemu di sini
    if (n == 0)
        sprintf(out, "count=%d sum=%ld max=- evens=%d", n, sum, evens);
    else
        sprintf(out, "count=%d sum=%ld max=%ld evens=%d", n, sum, max, evens);
}

int main(void) {
    long nums[100];
    int n = 0;
    char line[64], out[128];
    while (fgets(line, 64, stdin) && n < 100) {
        char *end;
        long v = strtol(line, &end, 10);
        if (end != line && (*end == '\n' || *end == '\0'))
            nums[n++] = v;
    }
    summary(nums, n, out);
    printf("%s\n", out);
    return 0;
}
```

```c solution
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { MAX_NUMS = 100 };

void summary(const long *nums, size_t n, char *out, size_t out_size) {
    long sum = 0;
    size_t evens = 0;
    for (size_t i = 0; i < n; i++) {
        sum += nums[i];
        evens += nums[i] % 2 == 0;
    }
    char max_text[24] = "-";
    if (n > 0) {
        long max = nums[0];
        for (size_t i = 1; i < n; i++) {
            if (nums[i] > max) {
                max = nums[i];
            }
        }
        snprintf(max_text, sizeof max_text, "%ld", max);
    }
    snprintf(out, out_size, "count=%zu sum=%ld max=%s evens=%zu", n, sum, max_text, evens);
}

static bool parse_long(const char *text, long *value) {
    char *end;
    *value = strtol(text, &end, 10);
    return end != text && (*end == '\n' || *end == '\0');
}

int main(void) {
    long nums[MAX_NUMS];
    size_t n = 0;
    char line[64], out[128];
    while (n < MAX_NUMS && fgets(line, sizeof line, stdin)) {
        long v;
        if (parse_long(line, &v)) {
            nums[n++] = v;
        }
    }
    summary(nums, n, out, sizeof out);
    printf("%s\n", out);
    return 0;
}
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Teori.** Nilai penanda `-999999999` di starter adalah angka ajaib yang rusak untuk input yang lebih kecil seperti -2 000 000 000; memulai `max` dari elemen pertama tidak punya kasus tepi seperti itu. `const long *` menyatakan ringkasan hanya membaca, `size_t` cocok dengan ukuran array, dan `snprintf(out, out_size, …)` tidak bisa melewati batas `out`. `enum` menamai batas array, dan fungsi bantu kecil `parse_long` memberi nama pada validasinya.

**Praktik.** `evens += kondisi` menambahkan 1 atau 0; `-4 % 2` bernilai 0 di C, jadi bilangan genap negatif ikut terhitung.
<!-- /task -->

<!-- task -->
## Pesanan dengan designated initializer

Definisikan `typedef struct { char item[32]; int qty; bool express; char note[64]; } Order;` dan fungsi yang mengembalikan pesanan bawaan (item `unknown`, qty 1). Setiap baris masukan berisi pasangan `kunci=nilai` yang dipisah spasi (`item`, `qty`, `express`, `note`; nilainya tanpa spasi); kunci yang tidak ada mempertahankan nilai bawaan, kunci yang tidak dikenal dan angka yang salah diabaikan. Cetak `<qty>x <item>`, diikuti ` (express)` ketika express bernilai `true`, lalu ` - <note>` ketika ada note.

```c starter
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char item[32];
    int qty;
    bool express;
    char note[64];
} Order;

// tulis kodemu di sini

int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin)) {
        printf("%s", line);
    }
    return 0;
}
```

```c solution
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char item[32];
    int qty;
    bool express;
    char note[64];
} Order;

Order order_default(void) {
    return (Order){.item = "unknown", .qty = 1};
}

void apply(Order *o, const char *key, const char *value) {
    if (strcmp(key, "item") == 0) {
        snprintf(o->item, sizeof o->item, "%s", value);
    } else if (strcmp(key, "qty") == 0) {
        char *end;
        long q = strtol(value, &end, 10);
        if (end != value && *end == '\0') {
            o->qty = (int)q;
        }
    } else if (strcmp(key, "express") == 0) {
        o->express = strcmp(value, "true") == 0;
    } else if (strcmp(key, "note") == 0) {
        snprintf(o->note, sizeof o->note, "%s", value);
    }
}

int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin)) {
        Order o = order_default();
        for (char *pair = strtok(line, " \n"); pair; pair = strtok(NULL, " \n")) {
            char *eq = strchr(pair, '=');
            if (eq == NULL) {
                continue;
            }
            *eq = '\0';
            apply(&o, pair, eq + 1);
        }
        printf("%dx %s%s", o.qty, o.item, o.express ? " (express)" : "");
        if (o.note[0] != '\0') {
            printf(" - %s", o.note);
        }
        printf("\n");
    }
    return 0;
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Teori.** Compound literal dengan designated initializer, `(Order){.item = "unknown", .qty = 1}`, membangun nilai bawaan dalam satu ekspresi dan membuat field lainnya nol, sehingga `express` bernilai false dan `note` kosong. Setiap baris dimulai dari nilai bawaan yang baru, dan `apply` hanya mengubah yang disebut barisnya. Menulis ke array berukuran tetap selalu lewat `snprintf` dengan ukuran field-nya.

**Praktik.** Memecah setiap pasangan dengan menimpa `=` dengan `'\0'` mengubah satu token menjadi string kunci dan string nilai tanpa menyalin.
<!-- /task -->
