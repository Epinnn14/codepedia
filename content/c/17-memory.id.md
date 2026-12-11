---
title: Memori, referensi, dan penyalinan
level: advanced
minutes: 35
summary: Alamat dan pointer, stack dan heap, malloc dan free, aritmetika pointer, salinan dangkal versus dalam dari struct, dan bug memori klasik: kebocoran, dangling pointer, dan double free.
---

## Alamat dan pointer

Setiap variabel tinggal di sebuah alamat di memori. `&x` memberi alamat itu, dan variabel **pointer** menyimpannya: `int *p = &x;`. Membaca atau menulis `*p` (dereferensi) bekerja pada `x` itu sendiri. Pointer yang tidak menunjuk ke mana pun sebaiknya `NULL`. Pointer adalah cara C mengirim data besar tanpa menyalin, membiarkan fungsi mengubah argumennya, dan mengelola memori heap.

<!-- diagram: names-objects -->

```c run
#include <stdio.h>

int main(void) {
    int x = 10;
    int *p = &x;
    *p = 25; // changes x
    printf("x=%d *p=%d same address: %d\n", x, *p, p == &x);

    int a[4] = {10, 20, 30, 40};
    int *q = a; // an array name becomes a pointer to its first element
    printf("%d %d %d\n", *q, *(q + 2), q[3]);
    q++;
    printf("after q++: %d, moved %td element(s), %zu bytes\n", *q, q - a, (q - a) * sizeof *q);

    int *nothing = NULL;
    if (nothing == NULL) {
        printf("check for NULL before using a pointer\n");
    }
    return 0;
}
```
```output
x=25 *p=25 same address: 1
10 30 40
after q++: 20, moved 1 element(s), 4 bytes
check for NULL before using a pointer
```

**Aritmetika pointer** menghitung dalam elemen, bukan byte: `q + 2` melewati dua int. `q[3]` hanyalah singkatan `*(q + 3)`, itulah sebabnya array dan pointer terasa bisa saling menggantikan.

## Stack dan heap

Variabel lokal tinggal di **stack**: dibuat ketika fungsi dimulai dan hilang ketika fungsi kembali, jadi jangan pernah mengembalikan alamat variabel lokal. Memori dari `malloc` tinggal di **heap** sampai kamu `free`, sehingga bisa hidup lebih lama dari fungsi yang membuatnya. Setiap `malloc` butuh tepat satu `free`; melupakannya adalah **kebocoran**, membebaskan dua kali atau memakai memori setelah `free` adalah undefined behaviour.

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *repeat(const char *word, int times) {
    size_t len = strlen(word);
    char *out = malloc(len * times + 1); // heap: survives the return
    if (out == NULL) {
        return NULL;
    }
    out[0] = '\0';
    for (int i = 0; i < times; i++) {
        strcat(out, word);
    }
    return out;
}

/* WRONG: returns the address of a local that dies with the function
char *broken(void) {
    char buf[16] = "temporary";
    return buf;
}
*/

int main(void) {
    char *s = repeat("na", 4);
    printf("%s (%zu chars)\n", s, strlen(s));
    free(s);
    s = NULL; // the pointer would dangle otherwise

    int *counts = calloc(5, sizeof *counts); // like malloc, but zero-filled
    counts[2] = 7;
    for (int i = 0; i < 5; i++) {
        printf("%d ", counts[i]);
    }
    printf("\n");
    free(counts);
    return 0;
}
```
```output
nananana (8 chars)
0 0 7 0 0 
```

Mengatur pointer menjadi `NULL` tepat setelah `free` mengubah pemakaian tak sengaja di kemudian hari menjadi pemeriksaan `NULL` yang jelas, bukan pembacaan diam-diam atas memori yang sudah didaur ulang. Alat seperti Valgrind dan AddressSanitizer (`-fsanitize=address`) menemukan kebocoran dan use-after-free di desktop.

## Salinan dangkal dan dalam

Memberikan struct menyalin field-field-nya. Jika sebuah field berupa pointer, hanya **alamat**-nya yang tersalin, sehingga kedua struct kini berbagi buffer heap yang sama: **salinan dangkal**. Mengubah teks lewat salah satunya mengubahnya untuk keduanya, dan membebaskan keduanya adalah double free. **Salinan dalam** mengalokasikan buffer baru dan menyalin isinya.

<!-- diagram: shallow-copy -->

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int id;
    char *name; // owned heap string
} User;

char *dup_string(const char *s) {
    char *copy = malloc(strlen(s) + 1);
    if (copy) {
        strcpy(copy, s);
    }
    return copy;
}

User user_copy(const User *u) { // deep copy
    User c = *u;
    c.name = dup_string(u->name);
    return c;
}

int main(void) {
    User a = {1, dup_string("sari")};
    User shallow = a;          // shares a.name
    User deep = user_copy(&a); // owns its own buffer

    a.name[0] = 'S';
    printf("a=%s shallow=%s deep=%s\n", a.name, shallow.name, deep.name);
    printf("shallow shares the buffer: %d, deep does: %d\n", shallow.name == a.name,
           deep.name == a.name);

    free(a.name); // frees the shared buffer once
    free(deep.name);
    // free(shallow.name); would be a double free
    return 0;
}
```
```output
a=Sari shallow=Sari deep=sari
shallow shares the buffer: 1, deep does: 0
```

Tentukan siapa yang **memiliki** setiap buffer heap dan dokumentasikan: pemiliknya yang membebaskan, yang lain hanya meminjam. Satu aturan itu mencegah kebocoran, double free, dan dangling pointer, dan itulah yang diperiksa compiler Rust untukmu.

<!-- quiz -->
1. Apa yang dilakukan `*p = 5;` ketika `p = &x`?
   - [x] Mengatur x menjadi 5
   - [ ] Mengatur p menjadi 5
   - [ ] Tidak ada
   > Dereferensi menulis ke variabel yang ditunjuk.
2. Mengapa alamat array lokal tidak boleh dikembalikan?
   - [x] Variabel lokal hilang ketika fungsi kembali
   - [ ] Terlalu lambat
   - [ ] Array tidak bisa dikembalikan
   > Pakai malloc atau biarkan pemanggil mengirim buffer.
3. Apa arti `q + 2` untuk `int *q`?
   - [ ] Dua byte lebih jauh
   - [x] Dua int lebih jauh
   - [ ] Nilainya ditambah 2
   > Aritmetika pointer menghitung elemen.
4. Apa yang tersalin saat memberikan struct dengan field `char *`?
   - [ ] Seluruh string
   - [x] Hanya pointer-nya, jadi keduanya berbagi string
   - [ ] Tidak ada
   > Tulis fungsi salinan dalam ketika butuh kemandirian.
<!-- /quiz -->
