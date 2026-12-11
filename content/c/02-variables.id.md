---
title: Variabel, nilai, dan tipe
level: beginner
minutes: 20
summary: Mendeklarasikan dan menginisialisasi variabel, int, double, char, dan bool, sizeof dan rentang integer, const dan #define, serta cara nilai dikonversi.
---

## Mendeklarasikan variabel

Variabel punya tipe, nama, dan idealnya nilai awal: `int count = 3;`. Tipe menentukan berapa byte yang dipakai variabel dan operasi apa yang masuk akal. Variabel lokal yang dideklarasikan tanpa nilai berisi sampah sampai kamu memberinya nilai, jadi selalu inisialisasi.

- `int`: bilangan bulat, di sini sekitar -2,1 sampai 2,1 miliar.
- `double`: bilangan desimal dengan sekitar 15 digit bermakna.
- `char`: satu byte, dipakai untuk karakter seperti `'A'`.
- `bool` (dari `<stdbool.h>`): `true` atau `false`, yang sebenarnya hanya 1 dan 0.

```c run
#include <stdbool.h>
#include <stdio.h>

int main(void) {
    int count = 3;
    count = count + 1;
    double price = 12500.50;
    char grade = 'A';
    bool paid = true;
    printf("%d %.2f %c %d\n", count, price, grade, paid);
    printf("%c is stored as %d\n", grade, grade);
    int a = 7, b = 2; // two variables in one declaration
    printf("%d %d\n", a, b);
    return 0;
}
```
```output
4 12500.50 A 1
A is stored as 65
7 2
```

`char` adalah integer kecil: `'A'` bernilai 65 dalam ASCII, jadi mencetaknya dengan `%d` menampilkan angkanya. `bool` tercetak sebagai `1` karena `printf` tidak punya format khusus untuknya.

## Ukuran dan rentang

`sizeof` memberi ukuran sebuah tipe atau variabel dalam byte. `<stdint.h>` menyediakan tipe berukuran tetap seperti `int32_t` dan `int64_t` ketika ukuran persisnya penting, dan `<limits.h>` menyimpan batas-batas seperti `INT_MAX`.

```c run
#include <limits.h>
#include <stdint.h>
#include <stdio.h>

int main(void) {
    printf("char %zu, int %zu, long %zu, long long %zu, double %zu\n", sizeof(char), sizeof(int),
           sizeof(long), sizeof(long long), sizeof(double));
    printf("int from %d to %d\n", INT_MIN, INT_MAX);
    int64_t population = 8100000000; // too big for int
    uint8_t level = 255;             // unsigned: 0 to 255
    printf("%lld %u\n", (long long)population, level);
    return 0;
}
```
```output
char 1, int 4, long 4, long long 8, double 8
int from -2147483648 to 2147483647
8100000000 255
```

`%zu` mencetak `size_t`, tipe unsigned yang dikembalikan `sizeof`. Di desktop 64-bit, `long` biasanya 8 byte; di sini 4 byte, dan justru karena itulah kode yang portabel memakai `int64_t` ketika butuh 64 bit.

## Konstanta

`const int MAX = 100;` membuat variabel hanya-baca: memberinya nilai baru adalah error kompilasi. Kode lama memakai preprocessor sebagai gantinya: `#define TAX_RATE 0.11` mengganti teks `TAX_RATE` sebelum kompilasi. Utamakan `const` (punya tipe dan cakupan) dan simpan `#define` untuk hal seperti ukuran array di kode lama.

```c run
#include <stdio.h>

#define TAX_RATE 0.11
const int MAX_USERS = 100;

int main(void) {
    const double price = 20000;
    printf("%.0f %d\n", price * (1 + TAX_RATE), MAX_USERS);

    // conversions
    int whole = 7 / 2;         // integer division: 3
    double exact = 7 / 2.0;    // one double operand: 3.5
    int truncated = (int)9.99; // a cast drops the fraction: 9
    double ratio = (double)1 / 3;
    printf("%d %.1f %d %.4f\n", whole, exact, truncated, ratio);
    return 0;
}
```
```output
22200 100
3 3.5 9 0.3333
```

## Konversi

C mengonversi antar tipe angka **diam-diam**: ketika `int` bertemu `double`, `int` lebih dulu menjadi `double`; memberikan `double` ke `int` membuang pecahannya. **Cast** seperti `(double)1` membuat konversinya eksplisit. Bug klasiknya adalah `1 / 3`, yang bernilai `0` karena kedua operannya bilangan bulat.

<!-- quiz -->
1. Apa isi variabel lokal `int x;` yang belum diinisialisasi?
   - [ ] 0
   - [x] Sampah: apa pun yang ada di memori
   - [ ] Error kompilasi
   > Selalu beri variabel nilai awal.
2. Apa yang dikembalikan `sizeof(int)` di sini?
   - [ ] 2
   - [x] 4
   - [ ] 8
   > Pakai int64_t ketika butuh 8 byte.
3. Berapa `7 / 2` di C?
   - [ ] 3.5
   - [x] 3
   - [ ] 4
   > Kedua operan int, jadi pecahannya dibuang.
4. Mengapa lebih memilih `const` daripada `#define` untuk konstanta?
   - [x] const punya tipe dan cakupan
   - [ ] #define lebih lambat
   - [ ] Tidak ada bedanya
   > #define hanya penggantian teks.
<!-- /quiz -->
