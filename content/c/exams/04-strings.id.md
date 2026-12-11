---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Berapa byte yang dipakai `char s[] = "abc";`?
   - [ ] 3
   - [x] 4
   - [ ] 8
   > Tiga huruf ditambah nol penutup.
2. Apa yang dikembalikan `strcmp(a, b)` ketika string-nya sama?
   - [ ] 1
   - [x] 0
   - [ ] true
   > Uji dengan `strcmp(a, b) == 0`.
3. Mengapa cast ke `unsigned char` sebelum memanggil `toupper`?
   - [x] Nilai char negatif adalah undefined behaviour untuk fungsi ctype
   - [ ] Agar menjadi kapital
   - [ ] Tidak ada alasan
   > Byte di atas 127 bisa menjadi char negatif.
<!-- /quiz -->

<!-- task -->
## Inisial dan huruf kapital

Baca nama lengkap (huruf ASCII, kata dipisahkan satu spasi atau lebih, paling banyak 100 karakter). Cetak nama dalam title case (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.

```c starter
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    char line[128];
    if (fgets(line, sizeof line, stdin) == NULL) {
        return 1;
    }
    // tulis kodemu di sini
    printf("%s", line);
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    char line[128], titled[128] = "", initials[64] = "";
    if (fgets(line, sizeof line, stdin) == NULL) {
        return 1;
    }
    size_t t = 0, k = 0;
    int in_word = 0;
    for (size_t i = 0; line[i] != '\0'; i++) {
        unsigned char c = (unsigned char)line[i];
        if (isspace(c)) {
            in_word = 0;
            continue;
        }
        if (!in_word) {
            if (t > 0) {
                titled[t++] = ' ';
            }
            titled[t++] = (char)toupper(c);
            initials[k++] = (char)toupper(c);
            initials[k++] = '.';
            in_word = 1;
        } else {
            titled[t++] = (char)tolower(c);
        }
    }
    titled[t] = '\0';
    initials[k] = '\0';
    printf("%s\n%s\n", titled, initials);
    return 0;
}
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Teori.** Flag `in_word` mencatat apakah karakter sebelumnya bagian dari kata, sehingga huruf pertama setelah deretan spasi apa pun terdeteksi. Membangun hasil di buffer terpisah dengan indeks `t` memungkinkan spasi berulang diringkas. `isspace` juga memperlakukan baris baru sebagai pemisah.

**Praktik.** Selalu tulis penutup `'\0'` di akhir string yang kamu bangun secara manual.
<!-- /task -->

<!-- task -->
## Cek palindrom

Setiap baris adalah sebuah frasa (ASCII, paling banyak 200 karakter). Abaikan semua kecuali huruf dan angka, dan abaikan besar kecil huruf. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.

```c starter
#include <ctype.h>
#include <stdio.h>

int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        // tulis kodemu di sini
        printf("%s", line);
    }
    return 0;
}
```

```c solution
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>

int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        char clean[256];
        size_t n = 0;
        for (size_t i = 0; line[i] != '\0'; i++) {
            unsigned char c = (unsigned char)line[i];
            if (isalnum(c)) {
                clean[n++] = (char)tolower(c);
            }
        }
        bool same = true;
        for (size_t i = 0; i < n / 2; i++) {
            if (clean[i] != clean[n - 1 - i]) {
                same = false;
                break;
            }
        }
        printf("%s\n", same ? "yes" : "no");
    }
    return 0;
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Teori.** Pertama salin hanya huruf dan angka, dalam huruf kecil, ke `clean`; lalu bandingkan dari kedua ujung menuju tengah, yang hanya butuh `n / 2` perbandingan tanpa salinan terbalik. `isalnum` dan `tolower` menerima karakter sebagai `unsigned char`.

**Praktik.** `break` berhenti pada ketidakcocokan pertama.
<!-- /task -->
