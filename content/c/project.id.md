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
