---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Konversi mana yang mencetak `size_t`?
   - [ ] `%d`
   - [x] `%zu`
   - [ ] `%s`
   > Konversi yang salah adalah undefined behaviour.
2. Apa yang diberitahukan `strtol(s, &end, 10)` lewat `end`?
   - [x] Di mana parsing berhenti
   - [ ] Pesan error
   - [ ] Panjang s
   > Jika *end bukan penutup, ada teks tambahan.
3. Mengapa `%s` di scanf diberi lebar seperti `%19s`?
   - [x] Agar tidak menulis melewati array 20 byte
   - [ ] Untuk membaca 19 kata
   - [ ] Diwajibkan
   > Satu byte disisakan untuk penutup.
<!-- /quiz -->

<!-- task -->
## Tabel struk

Setiap baris masukan berisi `nama jumlah harga` (nama paling banyak 7 huruf). Cetak satu baris per item: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 diikuti total keseluruhan rata kanan dalam 8.

```c starter
#include <stdio.h>

int main(void) {
    char name[16];
    long qty, price, grand = 0;
    while (scanf("%15s %ld %ld", name, &qty, &price) == 3) {
        grand += qty * price;
        // tulis kodemu di sini
    }
    printf("%ld\n", grand);
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    char name[16];
    long qty, price, grand = 0;
    while (scanf("%15s %ld %ld", name, &qty, &price) == 3) {
        grand += qty * price;
        printf("%-8s%3ld %8ld\n", name, qty, qty * price);
    }
    printf("--------------------\n");
    printf("%-12s%8ld\n", "TOTAL", grand);
    return 0;
}
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Teori.** Dalam sebuah konversi, `-` meratakan kiri dan angkanya adalah lebar minimum; nilai yang lebih panjang tidak pernah dipotong. Kolom-kolomnya berjumlah: 8 + 3 + 1 + 8 = 20, sama dengan garis pemisah dan `12 + 8` di baris total.

**Praktik.** `scanf` mengembalikan 3 untuk setiap baris yang lengkap dan nilai lain di akhir input, yang mengakhiri loop.
<!-- /task -->

<!-- task -->
## Pemeriksa baris

Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` ketika bukan bilangan bulat yang bersih (spasi di sekelilingnya tidak diizinkan). Lalu cetak `sum <s>` dari angka-angka yang sah.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char line[128];
    int n = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        n++;
        // tulis kodemu di sini
        printf("%d: %s\n", n, line);
    }
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char line[128];
    int n = 0;
    long sum = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        n++;
        if (line[0] == '\0') {
            printf("%d: empty\n", n);
            continue;
        }
        char *end;
        long value = strtol(line, &end, 10);
        if (isspace((unsigned char)line[0]) || *end != '\0' || end == line) {
            printf("%d: bad \"%s\"\n", n, line);
        } else {
            printf("%d: ok %ld\n", n, value);
            sum += value;
        }
    }
    printf("sum %ld\n", sum);
    return 0;
}
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: ok 7
sum 7
```

<!-- explain -->
**Teori.** `strtol` melewati spasi di awal dengan sendirinya, jadi spasi di awal harus ditolak secara eksplisit dengan `isspace`. Setelah pemanggilan, `*end != '\0'` berarti ada teks di belakang (termasuk spasi di belakang) dan `end == line` berarti tidak ada digit sama sekali. Membaca seluruh baris lebih dulu mencegah satu baris buruk merusak sisanya.

**Praktik.** `+7` adalah bilangan bulat yang sah bagi `strtol`.
<!-- /task -->
