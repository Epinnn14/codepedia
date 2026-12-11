---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `17 // 5` dan `17 % 5`?
   - [x] 3 dan 2
   - [ ] 3.4 dan 2
   - [ ] 2 dan 3
   > `//` adalah pembagian bulat ke bawah (berapa kali utuh), `%` adalah sisanya: 17 = 3 × 5 + 2.
2. Apa hasil `0.1 + 0.2 == 0.3`?
   - [ ] `True`
   - [x] `False`
   - [ ] Error
   > Float biner tidak bisa menyimpan 0.1 dengan tepat, jadi jumlahnya 0.30000000000000004. Bandingkan float dengan `math.isclose`.
3. Berapa `2 + 3 * 4 ** 2`?
   - [ ] 400
   - [x] 50
   - [ ] 98
   > `**` paling kuat (16), lalu `*` (48), lalu `+` (50).
4. Mengapa `x != 0 and 10 / x > 1` aman ketika `x` bernilai 0?
   - [x] `and` berhenti di bagian pertama yang salah, jadi pembagian tidak pernah dijalankan
   - [ ] Python mengabaikan pembagian nol di dalam `and`
   - [ ] Tidak aman
   > Ini evaluasi short-circuit: ketika sisi kiri `and` salah, hasilnya sudah pasti.
<!-- /quiz -->

<!-- task -->
## Menit ke jam

Baca jumlah menit (bilangan bulat, 0 atau lebih) lalu cetak jumlah jam dan sisa menitnya, dipisah satu spasi.

```text
input: 135     output: 2 15
```

```python starter
minutes = int(input())
# tulis kodemu di sini
```

```python solution
minutes = int(input())
print(minutes // 60, minutes % 60)
```

```tests
in:
135
out:
2 15
---
in:
59
out:
0 59
---
in:
60
out:
1 0
---
in:
0
out:
0 0
---
in:
1441
out:
24 1
```

<!-- explain -->
**Teori.** `//` dan `%` selalu berpasangan: `a == (a // b) * b + a % b`. Di sini `//` menghitung jam utuh dan `%` memberi sisa menitnya.

**Praktik.** `minutes / 60` menghasilkan float seperti `2.25`, bukan yang diminta. `divmod(minutes, 60)` mengembalikan keduanya sekaligus: `h, m = divmod(minutes, 60)`.
<!-- /task -->

<!-- task -->
## Tahun kabisat

Baca sebuah tahun lalu cetak `True` jika tahun kabisat, selain itu `False`. Tahun kabisat habis dibagi 4, kecuali tahun yang habis dibagi 100, yang hanya kabisat jika juga habis dibagi 400.

```python starter
year = int(input())
# tulis kodemu di sini
```

```python solution
year = int(input())
print(year % 4 == 0 and (year % 100 != 0 or year % 400 == 0))
```

```tests
in:
2024
out:
True
---
in:
1900
out:
False
---
in:
2000
out:
True
---
in:
2023
out:
False
---
in:
2100
out:
False
```

<!-- explain -->
**Teori.** `n % k == 0` berarti "n habis dibagi k". Perbandingan menghasilkan `True` atau `False`, dan `and`/`or` menggabungkannya; mencetak boolean menampilkan `True` atau `False`.

**Praktik.** Tulis aturannya persis seperti kalimatnya lalu uji tahun yang menjebak: 1900 (habis dibagi 100, tidak habis dibagi 400) bukan kabisat, 2000 kabisat. Tanpa kurung, `and` lebih kuat daripada `or` dan artinya berubah.
<!-- /task -->
