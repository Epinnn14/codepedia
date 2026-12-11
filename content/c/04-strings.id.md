---
title: String dan teks
level: beginner
minutes: 25
summary: String sebagai array char yang diakhiri byte nol, literal string, strlen, strcmp, strcpy dan snprintf, mencari dengan strchr dan strstr, serta mengubah besar kecil huruf.
---

## String adalah array char

C tidak punya tipe string. String adalah deretan `char` yang diakhiri byte nol `'\0'` sebagai penanda akhir. `char name[] = "Sari";` membuat array berukuran 5 byte: empat huruf ditambah penutupnya. Fungsi-fungsi di `<string.h>` menelusuri byte sampai menemukan nol itu.

```c run
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[] = "Sari";
    printf("%s has %zu letters, array size %zu\n", name, strlen(name), sizeof name);
    for (size_t i = 0; name[i] != '\0'; i++) {
        printf("[%c]", name[i]);
    }
    printf("\n");
    name[0] = 'M'; // arrays can be changed
    printf("%s\n", name);

    const char *greeting = "hello"; // a pointer to a read-only literal
    printf("%s %c %zu\n", greeting, greeting[1], strlen(greeting));
    return 0;
}
```
```output
Sari has 4 letters, array size 5
[S][a][r][i]
Mari
hello e 5
```

`sizeof name` menghitung penutupnya, `strlen` tidak. Literal string seperti `"hello"` berada di memori hanya-baca, jadi tunjuk dengan `const char *`; mengubahnya adalah undefined behaviour.

## Membandingkan dan menyalin

`==` pada dua string membandingkan **alamat**-nya, bukan isinya. Pakai `strcmp(a, b)`, yang mengembalikan 0 jika sama, angka negatif jika `a` berada lebih dulu, dan positif jika sebaliknya. Untuk menyalin atau menyusun string ke dalam array, `snprintf(buf, sizeof buf, …)` adalah pilihan yang aman: tidak pernah menulis melewati buffer dan selalu menambahkan penutup. `strcpy` dan `strcat` tidak memeriksa ukuran.

```c run
#include <stdio.h>
#include <string.h>

int main(void) {
    char a[] = "apple";
    char b[] = "apple";
    printf("same address? %d  same text? %d\n", a == b, strcmp(a, b) == 0);
    printf("%d %d\n", strcmp("apple", "banana") < 0, strcmp("pear", "Pear") > 0);

    char label[12];
    int n = snprintf(label, sizeof label, "%s-%03d", "order", 7);
    printf("%s (%d chars)\n", label, n);
    n = snprintf(label, sizeof label, "%s", "a very long name");
    printf("%s (wanted %d chars)\n", label, n);

    char full[32] = "Budi";
    strncat(full, " Santoso", sizeof full - strlen(full) - 1);
    printf("%s\n", full);
    return 0;
}
```
```output
same address? 0  same text? 1
1 1
order-007 (9 chars)
a very long (wanted 16 chars)
Budi Santoso
```

Ketika teksnya tidak muat, `snprintf` memotongnya dan mengembalikan berapa karakter yang **ingin** ditulisnya, sehingga `n >= sizeof label` memberi tahu bahwa hasilnya terpotong. Huruf kecil berada setelah huruf kapital dalam ASCII, itulah sebabnya `"pear"` lebih besar daripada `"Pear"`.

## Mencari dan mengubah besar kecil huruf

`strchr(s, c)` mencari karakter `c` pertama dan `strstr(s, sub)` mencari substring; keduanya mengembalikan pointer ke dalam `s`, atau `NULL` jika tidak ditemukan. Mengurangkan `s` dari pointer itu memberi indeksnya. `<ctype.h>` punya `toupper`, `tolower`, `isdigit`, `isalpha`, dan `isspace` untuk karakter tunggal.

```c run
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    const char *email = "sari.dewi@example.com";
    const char *at = strchr(email, '@');
    if (at != NULL) {
        printf("user: %.*s, domain: %s, @ at index %td\n", (int)(at - email), email, at + 1,
               at - email);
    }
    printf("%s\n", strstr(email, "dewi") ? "contains dewi" : "no dewi");

    char shout[] = "Halo, Dunia 2026";
    int digits = 0;
    for (char *p = shout; *p; p++) {
        *p = (char)toupper((unsigned char)*p);
        if (isdigit((unsigned char)*p)) {
            digits++;
        }
    }
    printf("%s, %d digits\n", shout, digits);
    return 0;
}
```
```output
user: sari.dewi, domain: example.com, @ at index 9
contains dewi
HALO, DUNIA 2026, 4 digits
```

`%.*s` hanya mencetak N karakter pertama, dengan N dikirim sebagai argumen. Cast ke `unsigned char` sebelum `toupper` dan `isdigit` menghindari undefined behaviour untuk byte di atas 127. Fungsi-fungsi ini bekerja per byte, jadi huruf beraksen dalam UTF-8 (yang memakai dua byte atau lebih) butuh pustaka Unicode.

<!-- quiz -->
1. Bagaimana C tahu di mana string berakhir?
   - [ ] Ia menyimpan panjangnya
   - [x] Byte nol `'\0'` menandai akhirnya
   - [ ] Di spasi pertama
   > strlen menghitung byte sampai nol itu.
2. Apa yang dibandingkan `a == b` untuk dua array char?
   - [ ] Isinya
   - [x] Alamatnya
   - [ ] Panjangnya
   > Pakai strcmp untuk isi.
3. Mengapa lebih memilih `snprintf` daripada `strcpy`?
   - [x] Ia tidak pernah menulis melewati ukuran buffer yang kamu berikan
   - [ ] Lebih pendek diketik
   - [ ] strcpy dihapus di C17
   > Buffer overflow adalah bug keamanan klasik.
4. Apa yang dikembalikan `strchr(s, '@')` ketika tidak ada @?
   - [ ] -1
   - [x] `NULL`
   - [ ] 0
   > Selalu periksa sebelum memakai pointer-nya.
<!-- /quiz -->
