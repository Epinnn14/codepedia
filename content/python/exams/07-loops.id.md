---
title: Ujian: Perulangan
---

<!-- quiz -->
1. Apa yang dihasilkan `range(2, 10, 3)`?
   - [x] 2, 5, 8
   - [ ] 2, 5, 8, 11
   - [ ] 3, 6, 9
   > Mulai dari 2, langkah 3, berhenti sebelum 10.
2. Apa yang dilakukan `break` di dalam loop bersarang?
   - [ ] Keluar dari semua loop
   - [x] Keluar hanya dari loop paling dalam
   - [ ] Melompat ke iterasi berikutnya
   > `break` keluar dari loop tempat ia berada langsung. `continue` melompat ke iterasi berikutnya.
3. Kapan `else` dari loop `for` dijalankan?
   - [ ] Ketika isi loop memunculkan error
   - [x] Ketika loop selesai tanpa `break`
   - [ ] Tidak pernah
   > `else` pada loop dipakai untuk kasus "sudah mencari semuanya dan tidak ketemu", yaitu ketika tidak ada `break`.
4. Mengapa `while n != 0: n -= 2` bisa berjalan selamanya?
   - [x] Jika `n` awalnya ganjil, ia melompati 0
   - [ ] `-=` tidak boleh dipakai dalam loop
   - [ ] Tidak bisa: `while` berhenti setelah 1000 putaran
   > Mulai dari 5: 3, 1, -1, … tidak pernah sama dengan 0. Utamakan kondisi seperti `n > 0`.
<!-- /quiz -->

<!-- task -->
## Jumlah digit

Baca bilangan bulat tidak negatif lalu cetak jumlah digitnya. Pakai loop dengan `% 10` dan `// 10`, bukan konversi string (keduanya lolos tes, tetapi cara aritmetika adalah inti soal ini).

```text
input: 9045     output: 18
```

```python starter
n = int(input())
total = 0
# tulis kodemu di sini
print(total)
```

```python solution
n = int(input())
total = 0
while n > 0:
    total += n % 10
    n //= 10
print(total)
```

```tests
in:
9045
out:
18
---
in:
0
out:
0
---
in:
7
out:
7
---
in:
99999
out:
45
---
in:
1000000
out:
1
```

<!-- explain -->
**Teori.** `n % 10` adalah digit terakhir dan `n // 10` membuangnya. Mengulang selama `n > 0` mengunjungi setiap digit dari kanan ke kiri. Loop `while` cocok karena jumlah putarannya bergantung pada data.

**Praktik.** Pakai `n > 0`, bukan `n != 0`, sebagai kondisi; ini juga aman untuk input negatif. Untuk 0 loop tidak berjalan dan jumlahnya tetap 0, dan itu benar.
<!-- /task -->

<!-- task -->
## FizzBuzz

Baca `n` lalu cetak angka dari 1 sampai `n`, satu per baris, tetapi cetak `Fizz` untuk kelipatan 3, `Buzz` untuk kelipatan 5, dan `FizzBuzz` untuk kelipatan keduanya.

```python starter
n = int(input())
# tulis kodemu di sini
```

```python solution
n = int(input())
for i in range(1, n + 1):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

```tests
in:
5
out:
1
2
Fizz
4
Buzz
---
in:
15
out:
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1
out:
1
---
in:
0
out:

```

<!-- explain -->
**Teori.** `range(1, n + 1)` menghitung dari 1 sampai n, karena nilai berhentinya tidak ikut. Habis dibagi 3 dan 5 berarti habis dibagi 15.

**Praktik.** Periksa kasus gabungan lebih dulu; jika `% 3` lebih dulu, 15 akan mencetak `Fizz`. Untuk `n = 0` range-nya kosong dan tidak ada yang dicetak.
<!-- /task -->

<!-- task -->
## Tabel perkalian

Baca `n` (1 sampai 12) lalu cetak tabel perkalian `n × n`. Setiap angka memakai 4 karakter, rata kanan, tanpa spasi tambahan sebelum kolom pertama.

```text
input: 3     output:    1   2   3
                        2   4   6
                        3   6   9
```

```python starter
n = int(input())
# tulis kodemu di sini
```

```python solution
n = int(input())
for row in range(1, n + 1):
    print("".join(f"{row * col:4}" for col in range(1, n + 1)))
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Teori.** Loop bersarang mengunjungi setiap pasangan (baris, kolom): loop dalam berjalan sampai habis untuk setiap putaran loop luar. `f"{x:4}"` mengisi angka sampai lebar 4, rata kanan.

**Praktik.** Susun setiap baris sebagai satu string (dengan `join`) lalu cetak sekali. Mencetak dengan `end=""` di loop dalam juga bisa, tetapi kamu harus ingat `print()` setelahnya untuk mengakhiri baris.
<!-- /task -->
