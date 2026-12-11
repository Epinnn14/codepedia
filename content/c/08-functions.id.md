---
title: Fungsi
level: beginner
minutes: 25
summary: Mendeklarasikan dan mendefinisikan fungsi, prototipe, parameter yang dikirim berdasarkan nilai, mengembalikan hasil lewat pointer, variabel lokal static, rekursi, dan call stack.
---

## Mendefinisikan fungsi

Fungsi punya tipe kembalian, nama, parameter bertipe, dan badan: `int add(int a, int b) { return a + b; }`. `void` berarti tidak mengembalikan apa pun; `(void)` di daftar parameter berarti tidak menerima apa pun. Fungsi harus dideklarasikan sebelum dipanggil, jadi definisikan di atas `main` atau tulis **prototipe** (baris pertamanya diikuti `;`) di bagian atas. Header seperti `<stdio.h>` sebagian besar berisi prototipe.

<!-- diagram: call-stack -->

```c run
#include <stdio.h>

double with_tax(double price, double rate); // prototype
void print_line(const char *label, double value);

int main(void) {
    print_line("tea", with_tax(5000, 0.11));
    print_line("rice", with_tax(12500, 0.11));
    return 0;
}

double with_tax(double price, double rate) {
    return price * (1 + rate);
}

void print_line(const char *label, double value) {
    printf("%-6s %10.2f\n", label, value);
}
```
```output
tea       5550.00
rice     13875.00
```

## Pass by value

C menyalin setiap argumen ke parameter fungsi. Mengubah parameter berarti mengubah salinannya, bukan variabel milik pemanggil. Agar fungsi bisa mengubah sebuah variabel, kirim **alamat**-nya dengan `&` dan buat fungsi menerima pointer (`int *`); menulis lewat `*p` mengubah aslinya. Trik yang sama dipakai untuk mengembalikan lebih dari satu hasil.

```c run
#include <stdio.h>

void try_reset(int n) {
    n = 0; // changes the copy only
}

void reset(int *n) {
    *n = 0; // writes to the caller's variable
}

void min_max(const int *values, int count, int *lo, int *hi) {
    *lo = *hi = values[0];
    for (int i = 1; i < count; i++) {
        if (values[i] < *lo) {
            *lo = values[i];
        }
        if (values[i] > *hi) {
            *hi = values[i];
        }
    }
}

int main(void) {
    int score = 42;
    try_reset(score);
    printf("%d\n", score);
    reset(&score);
    printf("%d\n", score);

    int data[] = {7, 3, 9, 4};
    int lo, hi;
    min_max(data, 4, &lo, &hi);
    printf("min %d max %d\n", lo, hi);
    return 0;
}
```
```output
42
0
min 3 max 9
```

`const int *values` menjanjikan bahwa fungsi tidak akan mengubah array-nya, dan compiler menegakkannya.

## Lokal static dan rekursi

Variabel lokal bertanda `static` mempertahankan nilainya di antara pemanggilan (hidup sepanjang program tetapi hanya terlihat di dalam fungsi). Fungsi boleh memanggil dirinya sendiri: **rekursi** cocok untuk masalah yang berisi salinan lebih kecil dari dirinya. Setiap pemanggilan mendapat frame sendiri di call stack, sehingga rekursi yang sangat dalam kehabisan stack; utamakan loop ketika loop sama jelasnya.

```c run
#include <stdio.h>

int next_ticket(void) {
    static int counter = 0; // initialised once
    counter++;
    return counter;
}

long long factorial(int n) {
    if (n <= 1) {
        return 1; // base case stops the recursion
    }
    return n * factorial(n - 1);
}

int gcd(int a, int b) {
    return b == 0 ? a : gcd(b, a % b);
}

int main(void) {
    printf("%d %d %d\n", next_ticket(), next_ticket(), next_ticket());
    printf("%lld %lld\n", factorial(5), factorial(20));
    printf("%d\n", gcd(84, 36));
    return 0;
}
```
```output
1 2 3
120 2432902008176640000
12
```

C tidak menentukan urutan evaluasi argumen fungsi: clang (yang dipakai di sini) menjalankan tiga pemanggilan `next_ticket()` dari kiri ke kanan, sedangkan gcc biasanya mencetak `3 2 1`. Ketika pemanggilan punya efek samping, lakukan di pernyataan terpisah. `factorial(20)` butuh `long long`: nilainya sekitar 2,4 × 10¹⁸.

<!-- quiz -->
1. Apa itu prototipe fungsi?
   - [x] Deklarasi signature yang diakhiri `;`
   - [ ] Fungsi coretan
   - [ ] Macro
   > Ia memungkinkanmu memanggil fungsi yang didefinisikan belakangan.
2. Bisakah fungsi mengubah `int` milik pemanggil yang dikirim sebagai `f(x)`?
   - [ ] Ya
   - [x] Tidak, ia mendapat salinan; kirim `&x` sebagai gantinya
   - [ ] Hanya jika x global
   > C bersifat pass by value.
3. Apa yang dilakukan `static int counter = 0;` di dalam fungsi?
   - [ ] Mengatur ulang counter setiap pemanggilan
   - [x] Mempertahankan nilai counter di antara pemanggilan
   - [ ] Menjadikannya konstanta
   > Diinisialisasi sekali, hidup sepanjang program.
4. Apa yang menghentikan fungsi rekursif?
   - [x] Kasus dasar yang kembali tanpa rekursi
   - [ ] Compiler
   - [ ] Tidak ada
   > Tanpanya stack meluap.
<!-- /quiz -->
