---
title: Kondisi dan keputusan
level: beginner
minutes: 20
summary: if, else if, dan else, nilai benar-salah dengan nol sebagai salah, operator ternary, switch dengan break dan fall-through, serta menjaga kondisi tetap mudah dibaca.
---

## if, else if, else

`if (kondisi) { … }` menjalankan bloknya ketika kondisinya bukan nol. Rangkai alternatif dengan `else if` dan akhiri dengan `else`. Cabang benar pertama yang menang, jadi urutkan pengujian dari yang paling spesifik ke yang paling umum. Selalu pakai kurung kurawal, bahkan untuk satu baris: ini mencegah bug klasik menambahkan baris kedua yang sebenarnya tidak berada di dalam `if`.

```c run
#include <stdio.h>

const char *grade(int score) {
    if (score < 0 || score > 100) {
        return "invalid";
    } else if (score >= 85) {
        return "A";
    } else if (score >= 70) {
        return "B";
    } else if (score >= 55) {
        return "C";
    } else {
        return "D";
    }
}

int main(void) {
    int scores[] = {92, 70, 69, 12, 101};
    for (int i = 0; i < 5; i++) {
        printf("%d -> %s\n", scores[i], grade(scores[i]));
    }
    int items = 0;
    if (!items) { // zero is false, so !0 is true
        printf("cart is empty\n");
    }
    return 0;
}
```
```output
92 -> A
70 -> B
69 -> C
12 -> D
101 -> invalid
cart is empty
```

## Operator ternary

`kondisi ? a : b` adalah ekspresi: menghasilkan `a` ketika kondisinya benar dan `b` jika tidak. Berguna untuk memilih kata atau nilai kecil; untuk apa pun yang punya efek samping, pakai `if` biasa.

```c run
#include <stdio.h>

int main(void) {
    for (int n = 0; n <= 2; n++) {
        printf("%d item%s\n", n, n == 1 ? "" : "s");
    }
    int a = 7, b = 12;
    int larger = a > b ? a : b;
    printf("larger %d, %s\n", larger, larger % 2 == 0 ? "even" : "odd");
    int weight = 2300; // grams
    int fee = weight <= 1000 ? 10000 : weight <= 5000 ? 18000 : 30000;
    printf("fee %d\n", fee);
    return 0;
}
```
```output
0 items
1 item
2 items
larger 12, even
fee 18000
```

Ternary bersarang seperti baris `fee` dibaca dari atas ke bawah, tetapi lebih dari dua tingkat sebaiknya ditulis sebagai `if`/`else if`.

## switch

`switch (nilai)` melompat ke `case` yang konstantanya cocok, atau ke `default`. Eksekusi lalu berlanjut **melewati case-case berikutnya** sampai bertemu `break`: lupa `break` adalah bug umum, tetapi menyusun beberapa case bersama secara sengaja membuat mereka berbagi kode. `switch` hanya bekerja untuk integer dan karakter, bukan string.

```c run
#include <stdio.h>

int main(void) {
    const char *commands = "aqx?d";
    for (int i = 0; commands[i] != '\0'; i++) {
        char c = commands[i];
        switch (c) {
            case 'a':
            case 'd': printf("%c: move\n", c); break;
            case 'q': printf("%c: quit\n", c); break;
            case 'x':
                printf("%c: delete, ", c);
                // no break: falls through on purpose
            case '?': printf("%c: show help\n", c); break;
            default: printf("%c: unknown\n", c);
        }
    }
    return 0;
}
```
```output
a: move
q: quit
x: delete, x: show help
?: show help
d: move
```

`'x'` mencetak teksnya sendiri lalu jatuh ke case `'?'`. Tandai fall-through yang disengaja dengan komentar agar pembaca (dan linter) tahu itu bukan kesalahan. Untuk bercabang berdasarkan string, pakai `if` dengan `strcmp`.

<!-- quiz -->
1. Nilai mana yang dianggap salah dalam kondisi C?
   - [ ] Hanya `false`
   - [x] Nol (dan NULL)
   - [ ] Bilangan negatif
   > Selain itu dianggap benar.
2. Apa yang terjadi pada case switch tanpa `break`?
   - [x] Eksekusi berlanjut ke case berikutnya
   - [ ] Error kompilasi
   - [ ] Switch selesai
   > Ini disebut fall-through.
3. Bisakah switch dipakai pada string?
   - [ ] Ya
   - [x] Tidak, hanya tipe integer seperti int dan char
   - [ ] Hanya dengan string const
   > Pakai if dengan strcmp.
4. Apa hasil `n == 1 ? "" : "s"` untuk n = 3?
   - [ ] `""`
   - [x] `"s"`
   - [ ] `1`
   > Kondisinya salah, jadi nilai kedua yang dipilih.
<!-- /quiz -->
