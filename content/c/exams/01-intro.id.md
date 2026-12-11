---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Apa yang harus dikembalikan `main` ketika program C berhasil?
   - [x] `0`
   - [ ] `1`
   - [ ] Tidak ada
   > Bukan nol menandakan kegagalan bagi sistem operasi.
2. Apa yang dicetak `printf("%d\n", 5)`?
   - [ ] `%d`
   - [x] `5` dan baris baru
   - [ ] `5\n` apa adanya
   > %d diganti dengan argumen int.
3. Apakah membaca melewati akhir array ditangkap oleh C?
   - [ ] Ya, selalu
   - [x] Tidak, itu undefined behaviour
   - [ ] Hanya saat kompilasi
   > Pakai assert dan batas yang cermat.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama (hanya huruf dan spasi, paling banyak 50 karakter) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to C.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.

```c starter
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[64];
    if (fgets(name, sizeof name, stdin) == NULL) {
        return 1;
    }
    name[strcspn(name, "\n")] = '\0';
    // tulis kodemu di sini
    printf("%s\n", name);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[64];
    if (fgets(name, sizeof name, stdin) == NULL) {
        return 1;
    }
    name[strcspn(name, "\n")] = '\0';
    printf("Hello, %s!\n", name);
    printf("Welcome to C.\n");
    printf("%s has %zu characters.\n", name, strlen(name));
    return 0;
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to C.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to C.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to C.
Al has 2 characters.
```

<!-- explain -->
**Teori.** `fgets` membaca satu baris beserta karakter baris barunya; `strcspn(name, "\n")` menemukan posisi baris baru itu (atau akhir string) dan menulis `'\0'` di sana memotongnya. `strlen` menghitung byte sampai penutup dan mengembalikan `size_t`, yang dicetak dengan `%zu`.

**Praktik.** Tanpa membuang baris barunya, `Hello, Sari` akan diikuti pindah baris sebelum `!`.
<!-- /task -->

<!-- task -->
## Nama dalam kotak

Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.

```c starter
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[64];
    if (fgets(name, sizeof name, stdin) == NULL) {
        return 1;
    }
    name[strcspn(name, "\n")] = '\0';
    // tulis kodemu di sini
    printf("| %s |\n", name);
    return 0;
}
```

```c solution
#include <stdio.h>
#include <string.h>

void edge(size_t width) {
    putchar('+');
    for (size_t i = 0; i < width; i++) {
        putchar('-');
    }
    printf("+\n");
}

int main(void) {
    char name[64];
    if (fgets(name, sizeof name, stdin) == NULL) {
        return 1;
    }
    name[strcspn(name, "\n")] = '\0';
    size_t width = strlen(name) + 2;
    edge(width);
    printf("| %s |\n", name);
    edge(width);
    return 0;
}
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Teori.** C tidak punya fungsi pengulang string, jadi loop dengan `putchar` mencetak tanda strip. Lebarnya adalah panjang nama ditambah dua spasi di sekelilingnya.

**Praktik.** Menaruh garis tepi di sebuah fungsi membuat garis atas dan bawah tidak mungkin berbeda.
<!-- /task -->
