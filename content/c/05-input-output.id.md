---
title: Input dan output
level: beginner
minutes: 25
summary: Format dan lebar printf, membaca dengan scanf dan memeriksa hasilnya, membaca baris dengan fgets, mem-parse dengan sscanf dan strtol, membaca sampai input habis, serta stderr.
---

## Output berformat

`printf` menerima string format dan nilai-nilai yang akan disisipkan. Konversi yang paling sering dipakai: `%d` int, `%ld` long, `%lld` long long, `%u` unsigned, `%zu` size_t, `%f` double, `%c` char, `%s` string, `%x` heksadesimal, `%%` tanda persen biasa. Di antara `%` dan hurufnya kamu bisa menaruh flag, lebar, dan presisi: `%-8s` rata kiri dalam 8 kolom, `%6.2f` rata kanan dengan 2 desimal, `%05d` mengisi dengan nol. Konversi yang salah untuk tipenya adalah undefined behaviour, dan compiler memperingatkannya.

```c run
#include <stdio.h>

int main(void) {
    const char *items[] = {"tea", "fried rice", "cake"};
    int qty[] = {2, 1, 3};
    double price[] = {5000, 25000, 18000.5};
    printf("%-12s%4s%12s\n", "item", "qty", "total");
    for (int i = 0; i < 3; i++) {
        printf("%-12s%4d%12.2f\n", items[i], qty[i], qty[i] * price[i]);
    }
    printf("%05d|%x|%o|%e|%5.1f%%\n", 42, 255, 8, 1234.5, 12.345);
    fprintf(stderr, "this line goes to stderr\n");
    return 0;
}
```
```output
item         qty       total
tea            2    10000.00
fried rice     1    25000.00
cake           3    54001.50
00042|ff|10|1.234500e+03| 12.3%
this line goes to stderr
```

`fprintf(stderr, …)` menulis ke aliran error, yang tetap terpisah dari output sebenarnya: di sini muncul setelah tabel. Pakai untuk peringatan dan diagnostik.

## Membaca dengan scanf

`scanf` membaca nilai dengan bahasa format yang sama: `scanf("%d", &n)` menyimpan sebuah int ke `n`. `&` mengirim **alamat** variabelnya agar `scanf` bisa mengubahnya (pelajaran 17 menjelaskan alamat). `scanf` mengembalikan berapa nilai yang berhasil dibacanya, dan nilai kembalian itu adalah satu-satunya cara mengetahui apakah inputnya sah: selalu periksa. `%s` membaca satu kata; beri lebar (`%19s`) agar tidak melewati batas array.

```c run stdin="Sari 24\n1.5 2.25\n3\n"
#include <stdio.h>

int main(void) {
    char name[20];
    int age;
    if (scanf("%19s %d", name, &age) != 2) {
        printf("expected a name and an age\n");
        return 1;
    }
    printf("%s will be %d next year\n", name, age + 1);

    double value, sum = 0;
    int count = 0;
    while (scanf("%lf", &value) == 1) { // stops at end of input or at a non-number
        sum += value;
        count++;
    }
    printf("%d numbers, sum %.2f\n", count, sum);
    return 0;
}
```
```output
Sari will be 25 next year
3 numbers, sum 6.75
```

`%lf` membaca `double` (di `printf`, `%f` sudah berarti double). Nama array seperti `name` sudah berupa alamat, jadi tidak butuh `&`. `scanf` melewati spasi dan baris baru di antara angka, yang praktis, tetapi setelah nilai yang salah ia berhenti dan membiarkan sisanya tidak terbaca.

## Membaca baris utuh

Untuk input per baris, baca setiap baris dengan `fgets(buf, sizeof buf, stdin)`, yang menyimpan karakter baris baru dan mengembalikan `NULL` di akhir input, lalu parse barisnya. `strcspn(buf, "\n")` menemukan baris barunya sehingga bisa dipotong. `strtol` mengubah teks menjadi angka dan memberi tahu di mana ia berhenti, sehingga kamu bisa menolak `12abc`.

```c run stdin="21\n12abc\n\n-4\n"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char line[100];
    int number = 0;
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0'; // remove the newline
        number++;
        char *end;
        long value = strtol(line, &end, 10);
        if (line[0] == '\0') {
            printf("%d: empty\n", number);
        } else if (*end != '\0') {
            printf("%d: \"%s\" is not a number\n", number, line);
        } else {
            printf("%d: %ld doubled is %ld\n", number, value, value * 2);
        }
    }
    return 0;
}
```
```output
1: 21 doubled is 42
2: "12abc" is not a number
3: empty
4: -4 doubled is -8
```

Setelah `strtol`, `end` menunjuk ke karakter pertama yang tidak bisa dipakainya: untuk angka yang bersih itu adalah penutupnya. Pola ini (baca satu baris, lalu parse) menangani input yang salah dengan baik, hal yang tidak bisa dilakukan `scanf` sendirian.

<!-- quiz -->
1. Apa yang dikembalikan `scanf`?
   - [ ] Nilai yang dibacanya
   - [x] Berapa nilai yang berhasil disimpannya
   - [ ] Tidak ada
   > Bandingkan dengan jumlah yang kamu harapkan.
2. Mengapa `scanf("%d", &n)` butuh `&`?
   - [x] Untuk mengirim alamat n agar scanf bisa menyimpan ke dalamnya
   - [ ] Itu aturan gaya
   - [ ] Untuk mencetak n
   > C mengirim argumen berdasarkan nilai.
3. Format mana yang membaca double dengan scanf?
   - [ ] `%f`
   - [x] `%lf`
   - [ ] `%d`
   > %f untuk float di scanf.
4. Apa yang dikembalikan `fgets` di akhir input?
   - [ ] String kosong
   - [x] `NULL`
   - [ ] -1
   > Ulangi selama hasilnya bukan NULL.
<!-- /quiz -->
