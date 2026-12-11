---
title: Ujian: Kondisi dan keputusan
---

<!-- quiz -->
1. Kondisi mana yang benar di C?
   - [ ] `if (0)`
   - [x] `if (-1)`
   - [ ] `if (NULL)`
   > Nilai bukan nol apa pun dianggap benar.
2. Apa akibat `break` yang hilang di switch?
   - [x] Fall-through ke case berikutnya
   - [ ] Error kompilasi
   - [ ] Tidak ada
   > Beri komentar pada fall-through yang disengaja.
3. Bagaimana membandingkan dua string di dalam if?
   - [ ] `a == b`
   - [x] `strcmp(a, b) == 0`
   - [ ] `switch`
   > == membandingkan alamat.
<!-- /quiz -->

<!-- task -->
## Nilai huruf

Setiap baris berisi sebuah skor. Cetak `<baris> <huruf>` dengan 85 sampai 100 `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Skor di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`.

```c starter
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char line[64];
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        // tulis kodemu di sini
        printf("%s\n", line);
    }
    return 0;
}
```

```c solution
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

const char *letter(const char *text) {
    char *end;
    long score = strtol(text, &end, 10);
    if (end == text || *end != '\0' || score < 0 || score > 100) {
        return "invalid";
    }
    if (score >= 85) {
        return "A";
    } else if (score >= 70) {
        return "B";
    } else if (score >= 55) {
        return "C";
    }
    return "D";
}

int main(void) {
    char line[64];
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';
        printf("%s %s\n", line, letter(line));
    }
    return 0;
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Teori.** Validasi dulu lalu kembali lebih awal; setelah itu rantai `else if` dari nilai tertinggi ke bawah hanya butuh batas bawah di setiap pengujian, karena skor yang lebih tinggi sudah diambil cabang sebelumnya.

**Praktik.** Uji kedua sisi setiap batas (84 dan 85, 54 dan 55): kesalahan selisih satu bersembunyi di sana.
<!-- /task -->

<!-- task -->
## Perintah kalkulator

Setiap baris berisi `a op b` dengan bilangan bulat dan karakter operator `+ - * / %`. Pakai `switch` pada operatornya untuk mencetak hasil. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.

```c starter
#include <stdio.h>

int main(void) {
    long a, b;
    char op;
    while (scanf("%ld %c %ld", &a, &op, &b) == 3) {
        // tulis kodemu di sini
        printf("%ld %c %ld\n", a, op, b);
    }
    return 0;
}
```

```c solution
#include <stdio.h>

int main(void) {
    long a, b;
    char op;
    while (scanf("%ld %c %ld", &a, &op, &b) == 3) {
        switch (op) {
            case '+': printf("%ld\n", a + b); break;
            case '-': printf("%ld\n", a - b); break;
            case '*': printf("%ld\n", a * b); break;
            case '/':
            case '%':
                if (b == 0) {
                    printf("error: division by zero\n");
                } else {
                    printf("%ld\n", op == '/' ? a / b : a % b);
                }
                break;
            default: printf("error: unknown operator %c\n", op);
        }
    }
    return 0;
}
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Teori.** `switch` pada `char` langsung melompat ke case yang cocok. Mengelompokkan `'/'` dan `'%'` membuat keduanya berbagi pemeriksaan nol, pemakaian fall-through yang disengaja. Pembagian memotong ke arah nol, jadi -9 / 2 adalah -4 dan -9 % 2 adalah -1.

**Praktik.** `%c` di scanf dengan spasi di depannya (`" %c"`, di sini disediakan oleh spasi setelah `%ld`) melewati spasi sebelum membaca operatornya.
<!-- /task -->
