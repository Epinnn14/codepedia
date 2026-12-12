---
title: Catatan Tugas dalam C
level: intermediate
minutes: 20
summary: Program daftar tugas lengkap yang memakai sebagian besar isi dua puluh pelajaran, dengan peta dari setiap bagian kode kembali ke pelajarannya.
---

## Apa yang dilakukan program ini

Catatan Tugas adalah daftar tugas yang kamu kendalikan dengan perintah yang diketik. Program membaca satu perintah per baris, mencetak hasilnya, dan menyimpan tugas di memori. Program yang sama ada di setiap bahasa di situs ini, dengan perintah yang sama, sehingga kamu bisa membandingkan cara tiap bahasa memecahkan masalah yang sama.

Perintahnya berbahasa Inggris, seperti kebanyakan program sungguhan:

| Perintah | Fungsinya |
| --- | --- |
| `add Beli beras #rumah !high` | menambah tugas; kata yang diawali `#` adalah tag, `!high` atau `!low` mengatur prioritas |
| `list` atau `list #rumah` | menampilkan tugas, yang belum selesai lebih dulu, lalu menurut prioritas |
| `done 1`, `undo 1` | menandai tugas selesai atau belum selesai |
| `remove 1` | menghapus tugas |
| `find beras` | mencari di judul dan tag |
| `stats` | menghitung tugas menurut status dan tag |
| `export` | mencetak setiap tugas sebagai satu baris JSON |
| `help` | menampilkan daftar perintah |

Baris yang diawali `//` diabaikan, jadi kamu bisa menaruh catatan di input. Kesalahan seperti `done 9` atau perintah yang tidak dikenal mencetak baris `error:` dan program tetap berjalan.

## Cara program disusun

Program dipecah sehingga setiap bagian punya satu tugas:

1. **`Task`** adalah struct biasa: array berukuran tetap untuk judul dan tag, indeks ke `PRIORITIES`, dan flag `done`. `print_line` dan `print_json` menampilkannya.
2. **`TaskList`** menyimpan sampai 100 tugas dalam array, dengan `list_add`, `list_index`, dan `list_sorted`. Fungsi-fungsi ini tidak pernah mencetak: mengembalikan pesan error (atau `NULL`) dan mengirim hasil keluar lewat pointer.
3. **`run()`** mengubah satu perintah menjadi output dengan rantai `if`/`else if` berdasarkan `strcmp`. Hanya di sinilah nama-nama perintah dikenal.
4. **`main()`** membaca baris dengan `fgets`, memangkasnya, memecahnya menjadi kata dengan `strtok`, mencetak setiap perintah setelah `>`, dan mengubah pesan yang dikembalikan menjadi baris `error:`.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa C ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `list_add(list, words, n, &added)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di C:** Semuanya berukuran tetap (`MAX_TASKS`, `MAX_TAGS`, `TEXT_SIZE`), jadi fungsi ini juga menolak saat daftarnya penuh. `snprintf` menambahkan kata judul tanpa menulis melewati buffer, `Task t = {.priority = 1}` dimulai dari nol, dan error dikembalikan sebagai pesan `const char *` atau `NULL`.

### 2. Mencari tugas lewat id-nya: `list_index(list, text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di C:** `strtol(text, &end, 10)` mengubah angkanya dan `end` menunjukkan di mana ia berhenti, jadi `*end != '\0'` menangkap karakter tambahan. Setelah itu sebuah loop mencari di array; `-1` berarti "tidak ada tugas".

### 3. Menampilkan tugas sebagai satu baris: `print_line(const Task *t)`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di C:** C tidak punya tipe string untuk disusun, jadi barisnya langsung dicetak dengan `printf("%3d %s %s %s", ...)` dan sebuah loop untuk tag-nya.

### 4. Urutan tampilan: `list_sorted(list, out) and by_display_order`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di C:** `qsort` mengurutkan array pointer dengan fungsi pembanding yang mengembalikan nilai negatif, nol, atau positif, memeriksa `done`, lalu indeks prioritas, lalu id.

### 5. Mencari: `find in run()`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di C:** Judulnya disalin dan diubah menjadi huruf kecil, lalu `strstr` mencari kata di dalamnya, dan `has_tag` membandingkan setiap tag dengan `strcmp`.

### 6. Statistik: `stats in run()`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di C:** `(100 * done + total / 2) / total` membulatkan dengan bilangan bulat. Karena pustaka standar tidak punya map, jumlah tag disimpan di array `{tag, count}` yang dicari secara linear, lalu diurutkan dengan `qsort` dan `by_count_then_name`.

### 7. Ekspor sebagai JSON: `print_json and print_quoted`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di C:** JSON dicetak bagian demi bagian; `print_quoted` menelusuri karakternya dan mencetak `\` sebelum setiap `"` atau `\`.

### 8. Menjalankan satu perintah: `run(list, command, args, n, buf, size)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di C:** Rangkaian pemeriksaan `strcmp`, karena C tidak bisa melakukan `switch` pada string. `remove` menutup celah di array dengan `memmove`.

### 9. Loop utama: `main(void)`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di C:** `fgets` membaca ke dalam buffer berukuran tetap, `line[strcspn(line, "\r\n")] = '\0'` memotong akhir barisnya, dan `strtok` memecah kata-katanya di tempat.

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `printf`, komentar blok di bagian atas | [Pengenalan dan program pertama](#/c/intro) |
| `enum` berisi batas dan tabel `PRIORITIES`, `MARKS`, serta `HELP` | [Variabel, nilai, dan tipe](#/c/variables) |
| persentase yang dibulatkan `(100 * done + total / 2) / total`, `\|\|` di `find` | [Operator dan ekspresi](#/c/operators) |
| `snprintf` untuk menyusun judul dan pesan, `strcmp`, `strstr`, `tolower` | [String dan teks](#/c/strings) |
| `fgets` sampai `NULL` di `main()` | [Input dan output](#/c/input-output) |
| rantai `else if` di `run()`, ternary di `print_line` | [Kondisi dan keputusan](#/c/conditionals) |
| loop `for` atas kata, tag, dan tugas | [Loop dan perulangan](#/c/loops) |
| fungsi bantu `static` kecil seperti `lower` dan `has_tag` | [Fungsi](#/c/functions) |
| array tugas berukuran tetap, `memmove` untuk menghapus satu | [List, array, dan tuple](#/c/collections) |
| catatan `TagCount` yang dihitung dengan pencarian linear | [Map, dictionary, dan set](#/c/maps-sets) |
| struct `Task` dan `TaskList` serta designated initializer | [Class, struct, dan objek](#/c/oop) |
| `qsort` dengan fungsi pembanding `by_display_order` dan `by_count_then_name` | [Interface dan generic](#/c/interfaces) |
| fungsi yang mengembalikan pesan error atau `NULL`, out-parameter seperti `Task **added` | [Error dan exception](#/c/errors) |
| `#include` untuk `<stdio.h>`, `<string.h>`, `<ctype.h>`, dan kawan-kawan; `static` menjaga fungsi bantu tetap privat | [Modul dan paket](#/c/modules) |
| JSON yang ditulis tangan dengan escaping di `print_quoted` | [File dan format data](#/c/files) |
| `list_sorted` mengisi array pointer yang lalu disaring oleh `list`, `find`, dan `export` | [Pemrograman fungsional](#/c/functional) |
| array `Task *` menunjuk ke dalam list tanpa menyalin tugas | [Memori, referensi, dan penyalinan](#/c/memory) |
| satu thread: setiap perintah selesai sebelum berikutnya | [Konkurensi dan async](#/c/concurrency) |
| fungsi `TaskList` tidak pernah mencetak, sehingga mudah diuji | [Testing dan debugging](#/c/testing) |
| tabel `const`, `size_t`, `snprintf` dengan ukuran buffer di mana-mana | [Idiom dan gaya](#/c/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran: `#` yang diikuti sesuatu adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu ditambahkan ke judul dengan `snprintf`, yang tidak pernah melewati batas judul yang berukuran tetap.

```c run
#include <stdio.h>
#include <string.h>

static const char *const PRIORITAS[] = {"high", "normal", "low"};

void pisah_add(char **kata, int n) {
    char judul[128] = "";
    const char *prioritas = "normal";
    printf("tag:");
    for (int i = 0; i < n; i++) {
        const char *k = kata[i];
        int dikenal = 0;
        for (int p = 0; p < 3; p++) {
            dikenal |= k[0] == '!' && strcmp(k + 1, PRIORITAS[p]) == 0;
        }
        if (k[0] == '#' && k[1] != '\0') {
            printf(" %s", k + 1);
        } else if (dikenal) {
            prioritas = k + 1;
        } else {
            size_t terpakai = strlen(judul);
            snprintf(judul + terpakai, sizeof judul - terpakai, "%s%s", terpakai ? " " : "", k);
        }
    }
    printf(" | judul: \"%s\" | prioritas: %s\n", judul, prioritas);
}

int main(void) {
    char *a[] = {"Beli", "beras", "#rumah", "!high"};
    char *b[] = {"Bayar", "100!", "tagihan", "#"};
    pisah_add(a, 4);
    pisah_add(b, 4);
    return 0;
}
```
```output
tag: rumah | judul: "Beli beras" | prioritas: high
tag: | judul: "Bayar 100! tagihan #" | prioritas: normal
```

Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. `snprintf(judul + terpakai, sizeof judul - terpakai, …)` menambahkan di akhir saat ini dan memberikan sisa ruang yang ada.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `qsort` menerima fungsi pembanding yang memutuskan urutan dua tugas: setiap aturan baru berpengaruh ketika aturan sebelumnya seri.

```c run
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int id, selesai, prioritas; /* prioritas: 0 high, 1 normal, 2 low */
} T;

int urutan_tampil(const void *a, const void *b) {
    const T *x = a, *y = b;
    if (x->selesai != y->selesai) return x->selesai - y->selesai;
    if (x->prioritas != y->prioritas) return x->prioritas - y->prioritas;
    return x->id - y->id;
}

int main(void) {
    T tugas[] = {{1, 1, 0}, {2, 0, 1}, {4, 0, 2}, {5, 0, 0}};
    qsort(tugas, 4, sizeof tugas[0], urutan_tampil);
    for (int i = 0; i < 4; i++) {
        printf("%d ", tugas[i].id);
    }
    printf("\n");
    return 0;
}
```
```output
5 2 4 1 
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `list_index`, dan susun judul barunya dengan `snprintf` seperti yang dilakukan `list_add`.
2. Ganti array tetap berisi 100 tugas dengan array heap yang bertambah lewat `realloc` (pelajaran 9), lalu bebaskan di akhir.
3. Simpan tugas ke `tasks.txt` setelah setiap perubahan, satu tugas per baris, lalu muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).
4. Pindahkan daftar tugas ke `tasks.h` dan `tasks.c`, jaga fungsi bantu tetap `static`, lalu tulis file tes dengan macro `CHECK` untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
