---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Untuk apa C dibuat, main dan printf, #include, mengompilasi sebelum menjalankan, membaca error compiler, dan mengapa undefined behaviour penting.
---

## Apa itu C

C adalah bahasa kecil yang dikompilasi, lahir tahun 1972, dan masih menjalankan sebagian besar perangkat lunak dunia di lapisan bawahnya: kernel sistem operasi (Linux, Windows, macOS), database (SQLite, PostgreSQL), runtime bahasa (CPython, PHP, Ruby), perangkat embedded, dan driver. C memberimu kendali langsung atas memori dan sangat sedikit bantuan: tanpa class, tanpa exception, tanpa garbage collector, tanpa pemeriksaan batas array. Belajar C memperlihatkan apa yang dikerjakan bahasa tingkat tinggi untukmu.

Di halaman ini programmu dikompilasi oleh compiler `clang` sungguhan yang dibangun untuk WebAssembly lalu dijalankan di browsermu. Di sini `int` berukuran 32 bit, dan pointer serta `long` juga 32 bit, seperti di mesin 32-bit.

<!-- diagram: how-code-runs -->

## Program pertamamu

Setiap program C dimulai di `int main(void)`. `#include <stdio.h>` membawa deklarasi untuk input dan output standar, termasuk `printf`. `printf` mencetak teks berformat: `%d` diganti dengan sebuah `int`, `%s` dengan string, dan `\n` mengakhiri baris. Mengembalikan `0` dari `main` memberi tahu sistem operasi bahwa program berhasil.

```c run
#include <stdio.h>

int main(void) {
    printf("hello what can we build now?\n");
    int year = 2026;
    printf("%d lessons in %d\n", 20, year);
    printf("no newline, ");
    printf("then one\n");
    puts("puts adds the newline itself");
    return 0;
}
```
```output
hello what can we build now?
20 lessons in 2026
no newline, then one
puts adds the newline itself
```

Pernyataan diakhiri `;` dan blok dibungkus `{ }`. Lupa `\n` membuat kursor tetap di baris yang sama, itulah sebabnya `printf` ketiga dan keempat mencetak satu baris bersama.

## Komentar

Komentar `//` berlaku sampai akhir baris; komentar `/* … */` bisa membentang beberapa baris. Komentar dibuang sebelum kompilasi, jadi tidak memakan biaya saat program berjalan.

## Error dan warning kompilasi

C dikompilasi menjadi kode mesin sebelum dijalankan. Compiler memeriksa sintaks dan tipe; ketika menolak, ia mencetak file, baris, dan kolom, lalu masalahnya. Dengan `-Wall` ia juga mencetak **warning** untuk kode yang bisa dikompilasi tetapi kemungkinan besar salah: perlakukan warning seperti error. (Halaman ini hanya menampilkan error, jadi warning yang disebut di pelajaran ini muncul ketika kamu mengompilasi di komputermu sendiri.)

```c run
#include <stdio.h>

/* Adds 11% tax to a price in rupiah. */
int with_tax(int price) {
    return price + price * 11 / 100;
}

int main(void) {
    printf("start\n");
    int total = with_tax(12500) // the semicolon is missing
        printf("%d\n", total);
    return 0;
}
```
```output
main.c:10:32: error: expected ';' at end of declaration
   10 |     int total = with_tax(12500) // the semicolon is missing
      |                                ^
      |                                ;
1 error generated.
```

Baca pesannya dari atas: `main.c:10:32` berarti file, baris, kolom, dan `expected ';'` menyatakan apa yang diharapkan compiler; baris bertanda caret bahkan menunjukkan tempat titik koma seharusnya berada. Perhatikan bahwa `start` tidak tercetak: tidak ada yang berjalan sampai seluruh program berhasil dikompilasi.

## Undefined behaviour

Sebagian kesalahan sama sekali tidak tertangkap. Membaca melewati akhir array, memakai variabel sebelum diberi nilai, atau membuat integer bertanda overflow adalah **undefined behaviour**: standar C tidak mengatakan apa pun tentang apa yang terjadi, jadi program bisa mencetak sampah, crash, atau tampak berjalan baik. Itulah sebabnya programmer C mengandalkan warning, `assert`, dan kebiasaan yang cermat. `assert` menghentikan program dengan pesan ketika kondisinya salah.

```c run
#include <assert.h>
#include <stdio.h>

int main(void) {
    int scores[3] = {90, 75, 60};
    int count = 3;
    printf("first %d, last %d\n", scores[0], scores[count - 1]);
    int index = 3;
    assert(index < count); // stops here instead of reading past the end
    printf("never printed %d\n", scores[index]);
    return 0;
}
```
```output
first 90, last 60
Assertion failed: index < count (/project/main.c: main: 9)
```

Pesan assertion masuk ke standard error dan menyebut kondisinya, file, fungsi, serta barisnya. Tanpa `assert`, `scores[3]` akan membaca memori apa pun yang kebetulan berada setelah array.

<!-- quiz -->
1. Di mana program C dimulai?
   - [x] Di `int main(void)`
   - [ ] Di baris pertama
   - [ ] Di `#include`
   > main mengembalikan status berupa int.
2. Apa yang disediakan `#include <stdio.h>`?
   - [x] Deklarasi printf, scanf, dan I/O lainnya
   - [ ] Garbage collector
   - [ ] Tidak ada
   > Header mendeklarasikan apa yang ditawarkan pustaka.
3. Apa arti undefined behaviour?
   - [ ] Program selalu crash
   - [x] Standar tidak menyatakan apa yang terjadi, jadi apa pun bisa terjadi
   - [ ] Error kompilasi
   > Ia bahkan bisa tampak berjalan baik.
4. Mengapa `start` tidak tercetak ketika program punya error sintaks di bagian lain?
   - [x] Seluruh program harus terkompilasi sebelum apa pun berjalan
   - [ ] printf rusak
   - [ ] Output tertahan selamanya
   > C dikompilasi lebih dulu.
<!-- /quiz -->
