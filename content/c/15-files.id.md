---
title: File dan format data
level: intermediate
minutes: 25
summary: Membuka file dengan fopen dan mode-modenya, menulis dengan fprintf dan fputs, membaca baris dengan fgets, memeriksa error, file biner dengan fwrite dan fread, serta mem-parse baris CSV.
---

## Membuka, menulis, dan membaca

`fopen(path, mode)` mengembalikan `FILE *`, atau `NULL` dengan `errno` terisi ketika gagal. Mode: `"r"` baca, `"w"` tulis (membuat atau mengosongkan file), `"a"` tambah di akhir, dan akhiran `b` untuk biner di sistem yang memedulikannya. Fungsi yang kamu pakai di konsol juga bekerja pada file: `fprintf`, `fputs`, `fgets`, `fscanf`. Selalu `fclose` file-nya, yang juga mengirim isi buffer yang belum tertulis.

```c run
#include <errno.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *f = fopen("notes.txt", "w");
    if (f == NULL) {
        perror("notes.txt");
        return 1;
    }
    fprintf(f, "buy rice\n");
    fputs("call Budi\n", f);
    fclose(f);

    f = fopen("notes.txt", "a");
    fprintf(f, "pay %s bill\n", "electricity");
    fclose(f);

    f = fopen("notes.txt", "r");
    char line[100];
    int n = 0;
    while (fgets(line, sizeof line, f) != NULL) {
        printf("%d: %s", ++n, line);
    }
    fclose(f);

    if (fopen("missing.txt", "r") == NULL) {
        printf("missing.txt: %s\n", strerror(errno));
    }
    remove("notes.txt");
    return 0;
}
```
```output
1: buy rice
2: call Budi
3: pay electricity bill
missing.txt: No such file or directory
```

`fgets` menyimpan karakter baris baru, itulah sebabnya `printf("%s", line)` tidak butuh `\n`. `remove` menghapus file dan mengembalikan 0 jika berhasil.

## File biner

File teks menyimpan angka sebagai digit. File biner menyimpan byte mentah dari nilai dengan `fwrite(ptr, size, count, f)` dan membacanya kembali dengan `fread`; keduanya mengembalikan berapa item yang benar-benar dipindahkan. File biner ringkas dan cepat tetapi bergantung pada urutan byte dan ukuran tipe di mesin itu, jadi pakai untuk cache, bukan untuk bertukar data.

```c run
#include <stdio.h>

typedef struct {
    int id;
    double price;
} Item;

int main(void) {
    Item items[3] = {{1, 5000}, {2, 18000.5}, {3, 12500}};
    FILE *f = fopen("items.bin", "wb");
    size_t written = fwrite(items, sizeof items[0], 3, f);
    fclose(f);

    Item loaded[10];
    f = fopen("items.bin", "rb");
    size_t count = fread(loaded, sizeof loaded[0], 10, f);
    fseek(f, 0, SEEK_END);
    long bytes = ftell(f);
    fclose(f);

    printf("wrote %zu, read %zu items, file has %ld bytes\n", written, count, bytes);
    for (size_t i = 0; i < count; i++) {
        printf("#%d %.1f\n", loaded[i].id, loaded[i].price);
    }
    remove("items.bin");
    return 0;
}
```
```output
wrote 3, read 3 items, file has 48 bytes
#1 5000.0
#2 18000.5
#3 12500.0
```

`fread` meminta 10 item dan mengembalikan 3, jumlah yang benar-benar ada di file. `fseek` dan `ftell` berpindah ke sebuah posisi dan melaporkannya, di sini akhir file, yang memberi ukurannya.

## Mem-parse CSV

Untuk data sederhana yang dipisah koma, baca setiap baris dengan `fgets`, lalu pecah. `strtok` memang menggoda tetapi melewati field kosong dan mengubah state global; `strchr` atau `sscanf` dengan scan set seperti `%31[^,]` (baca sampai 31 karakter yang bukan koma) lebih bisa ditebak. CSV sungguhan dengan field bertanda kutip butuh parser yang layak.

```c run
#include <stdio.h>

int main(void) {
    FILE *f = fopen("sales.csv", "w");
    fputs("item,qty,price\ntea,2,5000\ncake,1,18000\nbroken line\nrice,3,12000\n", f);
    fclose(f);

    f = fopen("sales.csv", "r");
    char line[128], item[32];
    int qty, line_no = 0;
    long price, total = 0;
    while (fgets(line, sizeof line, f)) {
        line_no++;
        if (line_no == 1) {
            continue; // header
        }
        if (sscanf(line, "%31[^,],%d,%ld", item, &qty, &price) != 3) {
            printf("line %d skipped\n", line_no);
            continue;
        }
        printf("%-5s %2d x %6ld\n", item, qty, price);
        total += qty * price;
    }
    fclose(f);
    remove("sales.csv");
    printf("total %ld\n", total);
    return 0;
}
```
```output
tea    2 x   5000
cake   1 x  18000
line 4 skipped
rice   3 x  12000
total 64000
```

<!-- quiz -->
1. Apa yang dikembalikan `fopen` ketika file tidak bisa dibuka?
   - [ ] FILE kosong
   - [x] `NULL`, dengan errno terisi
   - [ ] -1
   > Periksa sebelum memakai file-nya.
2. Apa yang dilakukan mode `"w"` pada file yang sudah ada?
   - [ ] Menambahkan di akhir
   - [x] Mengosongkannya dulu
   - [ ] Gagal
   > Pakai "a" untuk mempertahankan isinya.
3. Apa yang dikembalikan `fread(buf, size, 10, f)` ketika hanya tersisa 3 item?
   - [ ] 10
   - [x] 3
   - [ ] -1
   > Ia melaporkan apa yang benar-benar dibacanya.
4. Apa yang dibaca `%31[^,]` di sscanf?
   - [x] Sampai 31 karakter yang bukan koma
   - [ ] 31 koma
   - [ ] Sebuah angka
   > Scan set dengan batas lebar.
<!-- /quiz -->
