---
title: Proyek mini: struk belanja
---

Program kecil yang lengkap, memakai isi bab-bab Pemula: membaca input, teks, bilangan bulat, percabangan, loop, dan fungsi. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Struk belanja

Baca daftar belanja lalu cetak struknya.

**Input.** Baris pertama adalah nama toko. Setiap baris sesudahnya adalah satu barang dengan format `nama jumlah harga`, misalnya `rice 2 12500`. Baris kosong diabaikan.

**Aturan.**

- Cetak nama toko dalam huruf kapital lebih dulu.
- Sebuah baris sah jika berisi tepat tiga kata, jumlah dan harganya hanya berisi angka, dan jumlahnya minimal 1. Cetak baris lainnya sebagai `skipped: <barisnya>` dan jangan ikutkan dalam perhitungan apa pun.
- Untuk baris yang sah, cetak `<nama> x<jumlah> @ <harga> = <jumlah kali harga>`.
- Setelah baris terakhir, cetak satu baris berisi sepuluh tanda hubung, `----------`, lalu `items <banyak baris sah>, units <total jumlah>`, `subtotal <total semua baris>`, `discount <d>`, `total <subtotal dikurangi d>`, dan `biggest <nama> <total>` untuk baris dengan total terbesar (yang pertama jika ada yang sama), atau `biggest -` jika tidak ada baris yang sah.
- Diskonnya 10% dari subtotal, dibulatkan ke bawah, jika subtotal minimal 100000, dan 0 jika tidak.

Pakai dua fungsi pembantu, satu untuk memeriksa dan memecah baris dan satu untuk menghitung diskon (namanya mengikuti gaya bahasamu), supaya loop utamanya tetap pendek.

```text
Warung Sari          WARUNG SARI
rice 2 12500         rice x2 @ 12500 = 25000
tea two 5000         skipped: tea two 5000
egg 10 2000          egg x10 @ 2000 = 20000
                     ----------
                     items 2, units 12
                     subtotal 45000
                     discount 0
                     total 45000
                     biggest rice 25000
```

```c starter
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>

/* Fills item, qty and price and returns true when the line is a valid item. */
static bool parse_line(const char *line, char *item, long *qty, long *price) {
    // tulis kodemu di sini
    return false;
}

static long discount(long subtotal) {
    // tulis kodemu di sini
    return 0;
}

int main(void) {
    char line[256];
    if (fgets(line, sizeof line, stdin) == NULL) {
        return 0;
    }
    line[strcspn(line, "\r\n")] = '\0';
    for (char *c = line; *c; c++) {
        *c = (char)toupper((unsigned char)*c);
    }
    printf("%s\n", line);
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\r\n")] = '\0';
        // tulis kodemu di sini
    }
    printf("----------\n");
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static bool all_digits(const char *s) {
    if (*s == '\0') {
        return false;
    }
    for (; *s; s++) {
        if (!isdigit((unsigned char)*s)) {
            return false;
        }
    }
    return true;
}

/* Fills item, qty and price and returns true when the line is a valid item. */
static bool parse_line(const char *line, char *item, long *qty, long *price) {
    char a[64], b[64], c[64], extra[2];
    if (sscanf(line, "%63s %63s %63s %1s", a, b, c, extra) != 3) {
        return false;
    }
    if (!all_digits(b) || !all_digits(c)) {
        return false;
    }
    *qty = atol(b);
    *price = atol(c);
    if (*qty < 1) {
        return false;
    }
    strcpy(item, a);
    return true;
}

static long discount(long subtotal) {
    return subtotal >= 100000 ? subtotal / 10 : 0;
}

/* trims spaces at both ends, in place */
static char *trim(char *s) {
    while (isspace((unsigned char)*s)) {
        s++;
    }
    char *end = s + strlen(s);
    while (end > s && isspace((unsigned char)end[-1])) {
        *--end = '\0';
    }
    return s;
}

int main(void) {
    char buf[256];
    if (fgets(buf, sizeof buf, stdin) == NULL) {
        return 0;
    }
    char *store = trim(buf);
    for (char *c = store; *c; c++) {
        *c = (char)toupper((unsigned char)*c);
    }
    printf("%s\n", store);
    long items = 0, units = 0, subtotal = 0, biggest_total = -1;
    char biggest_item[64] = "";
    while (fgets(buf, sizeof buf, stdin) != NULL) {
        char *line = trim(buf);
        if (*line == '\0') {
            continue;
        }
        char item[64];
        long qty, price;
        if (!parse_line(line, item, &qty, &price)) {
            printf("skipped: %s\n", line);
            continue;
        }
        long total = qty * price;
        printf("%s x%ld @ %ld = %ld\n", item, qty, price, total);
        items++;
        units += qty;
        subtotal += total;
        if (total > biggest_total) {
            biggest_total = total;
            strcpy(biggest_item, item);
        }
    }
    long off = discount(subtotal);
    printf("----------\n");
    printf("items %ld, units %ld\n", items, units);
    printf("subtotal %ld\n", subtotal);
    printf("discount %ld\n", off);
    printf("total %ld\n", subtotal - off);
    if (items == 0) {
        printf("biggest -\n");
    } else {
        printf("biggest %s %ld\n", biggest_item, biggest_total);
    }
    return 0;
}
```

```tests
in:
Warung Sari
rice 2 12500
tea two 5000
egg 10 2000
out:
WARUNG SARI
rice x2 @ 12500 = 25000
skipped: tea two 5000
egg x10 @ 2000 = 20000
----------
items 2, units 12
subtotal 45000
discount 0
total 45000
biggest rice 25000
---
in:
Toko Budi
laptop 1 95000
mouse 2 5000
out:
TOKO BUDI
laptop x1 @ 95000 = 95000
mouse x2 @ 5000 = 10000
----------
items 2, units 3
subtotal 105000
discount 10500
total 94500
biggest laptop 95000
---
in:
kios
pen 0 3000
book 2
cup -1 500
out:
KIOS
skipped: pen 0 3000
skipped: book 2
skipped: cup -1 500
----------
items 0, units 0
subtotal 0
discount 0
total 0
biggest -
---
in:
Pasar Pagi
a 1 50000

b 2 25000
out:
PASAR PAGI
a x1 @ 50000 = 50000
b x2 @ 25000 = 50000
----------
items 2, units 3
subtotal 100000
discount 10000
total 90000
biggest a 50000
```

<!-- explain -->
**Teori.** Program ini membaca input dalam satu putaran. Semua yang dibutuhkan ringkasan (berapa baris, berapa unit, subtotal, baris terbesar) disimpan di variabel yang dideklarasikan sebelum loop dan diperbarui sekali untuk setiap baris yang sah, jadi tidak ada yang perlu disimpan atau dibaca dua kali. Memeriksa baris di fungsi tersendiri menjaga aturannya di satu tempat: loop utama hanya bertanya "apakah baris ini sah?" lalu mencetaknya atau melewatinya. Diskon adalah fungsi murni dari subtotal, sehingga mudah diuji sendiri: 99999 menghasilkan 0, 100000 menghasilkan 10000.

**Praktik.** Pecah baris berdasarkan spasi dan periksa banyaknya kata sebelum melihat isinya, lalu pastikan jumlah dan harga hanya berisi angka sebelum diubah menjadi bilangan, supaya `two` atau `-1` tidak pernah sampai ke konversi. Untuk baris terbesar, bandingkan dengan `>`, bukan `>=`: dengan begitu baris berikutnya yang totalnya sama tidak menggantikan baris pertama. Cetak ringkasan hanya setelah loop selesai.
<!-- /task -->
