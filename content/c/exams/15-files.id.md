---
title: Ujian: File dan format data
---

<!-- quiz -->
1. Mode mana yang menambahkan ke akhir file tanpa menghapusnya?
   - [ ] `"w"`
   - [x] `"a"`
   - [ ] `"r"`
   > "w" mengosongkan file lebih dulu.
2. Mengapa memanggil `fclose`?
   - [x] Ia mengirim data yang tertahan di buffer dan melepas file
   - [ ] Untuk menghapus file
   - [ ] Itu opsional
   > Tulisan yang belum terkirim bisa hilang.
3. Apa yang diberikan `fseek(f, 0, SEEK_END)` dan `ftell(f)` bersama-sama?
   - [x] Ukuran file dalam byte
   - [ ] Jumlah baris
   - [ ] Nama file
   > ftell melaporkan posisi saat ini.
<!-- /quiz -->

<!-- task -->
## Simpan dan muat ulang catatan

Tulis setiap baris masukan yang tidak kosong (setelah membuang spasi di kedua ujung) ke `notes.txt` sebagai `<n>. <teks>`, satu per baris. Lalu buka file itu lagi dalam mode append dan tambahkan `(<jumlah> notes)`. Terakhir baca file itu kembali lalu cetak apa adanya. Panjang baris paling banyak 200 karakter.

```c starter
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *f = fopen("notes.txt", "w");
    if (f == NULL) {
        return 1;
    }
    // tulis kodemu di sini
    fclose(f);
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <string.h>

char *trim(char *s) {
    while (isspace((unsigned char)*s)) {
        s++;
    }
    size_t n = strlen(s);
    while (n > 0 && isspace((unsigned char)s[n - 1])) {
        s[--n] = '\0';
    }
    return s;
}

int main(void) {
    FILE *f = fopen("notes.txt", "w");
    if (f == NULL) {
        return 1;
    }
    char line[256];
    int count = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        char *text = trim(line);
        if (*text != '\0') {
            fprintf(f, "%d. %s\n", ++count, text);
        }
    }
    fclose(f);

    f = fopen("notes.txt", "a");
    fprintf(f, "(%d notes)\n", count);
    fclose(f);

    f = fopen("notes.txt", "r");
    while (fgets(line, sizeof line, f) != NULL) {
        fputs(line, stdout);
    }
    fclose(f);
    return 0;
}
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Teori.** Mode `"w"` membuat atau mengosongkan file, jadi menjalankan program dua kali memberi hasil yang sama; `"a"` membukanya untuk menambahkan di akhir. `fclose` mengirim isi buffer, itulah sebabnya file ditutup sebelum dibuka lagi untuk dibaca. `fputs` menyalin setiap baris, beserta baris barunya, ke standard output.

**Praktik.** `trim` mengembalikan pointer ke dalam buffer yang sama: memajukan awalnya dan menulis `'\0'` di atas spasi di belakang.
<!-- /task -->

<!-- task -->
## Ringkasan CSV

Masukannya adalah teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali dengan `fgets`, lewati header-nya. Baris yang tidak bisa di-parse sebagai `kota,angka` (kota paling banyak 31 karakter, tanpa field tambahan) dihitung sebagai buruk. Cetak `<kota> avg <a>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`. Paling banyak ada 50 kota.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    FILE *out = fopen("temps.csv", "w");
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        fputs(line, out);
    }
    fclose(out);
    // tulis kodemu di sini
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char city[32];
    double sum;
    int count;
} CityTemp;

int by_city(const void *a, const void *b) {
    return strcmp(((const CityTemp *)a)->city, ((const CityTemp *)b)->city);
}

int main(void) {
    FILE *out = fopen("temps.csv", "w");
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        fputs(line, out);
    }
    fclose(out);

    CityTemp cities[50];
    size_t n = 0;
    int bad = 0, first = 1;
    FILE *in = fopen("temps.csv", "r");
    while (fgets(line, sizeof line, in) != NULL) {
        if (first) {
            first = 0;
            continue;
        }
        char city[32], rest[8];
        double t;
        if (sscanf(line, "%31[^,],%lf %7s", city, &t, rest) != 2) {
            bad++;
            continue;
        }
        size_t i = 0;
        while (i < n && strcmp(cities[i].city, city) != 0) {
            i++;
        }
        if (i == n) {
            snprintf(cities[n].city, sizeof cities[n].city, "%s", city);
            cities[n].sum = 0;
            cities[n].count = 0;
            n++;
        }
        cities[i].sum += t;
        cities[i].count++;
    }
    fclose(in);
    qsort(cities, n, sizeof cities[0], by_city);
    for (size_t i = 0; i < n; i++) {
        printf("%s avg %.1f\n", cities[i].city, cities[i].sum / cities[i].count);
    }
    printf("bad lines: %d\n", bad);
    return 0;
}
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Teori.** `%31[^,]` membaca kota sampai koma, `%lf` suhunya, dan `%7s` ketiga yang harus **gagal** menangkap field tambahan: `sscanf` mengembalikan 2 hanya untuk baris yang bersih (baris baru di akhir adalah whitespace dan tidak dihitung). Array kecil berisi catatan (jumlah, banyaknya) memberi rata-rata, dan `qsort` dengan `strcmp` mengurutkan kota.

**Praktik.** Melewati header dengan flag `first` menjaga loop tetap sederhana.
<!-- /task -->
