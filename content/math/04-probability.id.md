---
title: Peluang
minutes: 30
summary: Hasil dan kejadian, peluang dengan menghitung, kejadian independen dan peluang bersyarat, nilai harapan, serta memeriksa jawaban dengan pecahan eksak dan dengan simulasi.
---

## Peluang dengan menghitung

Jika semua hasil sama mungkinnya, peluang sebuah kejadian adalah banyaknya hasil di dalam kejadian itu dibagi banyaknya semua hasil: P(A) = |A| / |Ω|. Dengan dua dadu ada 36 hasil yang sama mungkinnya; berapa peluang jumlahnya 7?

```python run
from fractions import Fraction
from itertools import product

outcomes = list(product(range(1, 7), repeat=2))
sevens = [o for o in outcomes if sum(o) == 7]
print(len(outcomes), len(sevens), Fraction(len(sevens), len(outcomes)))
```
```output
36 6 1/6
```

`Fraction` menjaga jawaban tetap eksak, jadi 6/36 tampil sebagai 1/6, bukan 0.16666666666666666.

## Aturan turunannya

- 0 ≤ P(A) ≤ 1, dan peluang semua hasil bersama-sama adalah 1.
- P(bukan A) = 1 − P(A): sering jadi jalan termudah. Peluang **minimal satu** angka enam dalam empat lemparan adalah 1 − (5/6)⁴.
- P(A atau B) = P(A) + P(B) − P(A dan B), inklusi-eksklusi yang sama seperti pada himpunan.

```python run
from fractions import Fraction

no_six = Fraction(5, 6) ** 4
print(1 - no_six, float(1 - no_six))
```
```output
671/1296 0.5177469135802469
```

## Kejadian independen dan peluang bersyarat

Dua kejadian **independen** jika yang satu tidak mengubah peluang yang lain: P(A dan B) = P(A) × P(B). Lemparan koin itu independen; mengambil kartu tanpa mengembalikannya tidak.

**Peluang bersyarat** P(A | B) adalah peluang A ketika kamu sudah tahu B terjadi: P(A | B) = P(A dan B) / P(B). Jika diketahui dadu menunjukkan minimal satu angka 6, berapa peluang jumlahnya 7?

```python run
from fractions import Fraction
from itertools import product

outcomes = list(product(range(1, 7), repeat=2))
some_six = [o for o in outcomes if 6 in o]
seven_and_six = [o for o in some_six if sum(o) == 7]
print(Fraction(len(seven_and_six), len(some_six)))
```
```output
2/11
```

Mengetahui B menyempitkan hasil menjadi yang ada di B saja; peluang lalu dihitung di dalam dunia yang lebih kecil itu.

## Nilai harapan

**Nilai harapan** adalah rata-rata hasil jika sesuatu diulang berkali-kali: setiap nilai dikali peluangnya, lalu dijumlahkan. Sebuah permainan berbiaya 5 000 untuk ikut; kamu menang 20 000 dengan peluang 1/6. Apakah layak?

```python run
from fractions import Fraction

win = Fraction(1, 6)
expected = win * 20_000 + (1 - win) * 0 - 5_000
print(expected, float(expected))
```
```output
-5000/3 -1666.6666666666667
```

Nilai harapan negatif berarti rata-rata kamu rugi, seberuntung apa pun satu putaran terasa.

## Memeriksa dengan simulasi

Ketika matematikanya sulit, simulasikan: ulangi percobaan berkali-kali dengan angka acak lalu hitung. **Seed** yang tetap membuat hasilnya bisa diulang. Masalah ulang tahun: dalam kelompok 23 orang, seberapa mungkin ada dua yang berulang tahun sama?

```python run
import random

random.seed(7)
trials = 20_000
shared = sum(len(set(random.randrange(365) for _ in range(23))) < 23 for _ in range(trials))
print(round(shared / trials, 3))

exact = 1.0
for k in range(23):
    exact *= (365 - k) / 365
print(round(1 - exact, 3))
```
```output
0.511
0.507
```

Sedikit di atas 50%, jauh lebih besar dari tebakan kebanyakan orang, karena 23 orang membentuk 253 pasangan. Simulasi dan jawaban eksak cocok sampai sekitar dua desimal, dan begitulah cara memeriksa salah satunya.

<!-- quiz -->
1. Berapa peluang mendapat jumlah 2 dengan dua dadu?
   - [x] 1/36
   - [ ] 2/36
   - [ ] 1/12
   > Hanya (1, 1) yang menghasilkan 2, dari 36 hasil yang sama mungkinnya.
2. Apa cara termudah menghitung peluang minimal satu gambar dalam 5 lemparan koin?
   - [ ] Jumlahkan peluang setiap lemparan
   - [x] 1 dikurangi peluang tidak ada gambar sama sekali: 1 − (1/2)⁵
   - [ ] Kalikan 1/2 dengan 5
   > "Minimal satu" adalah kebalikan dari "tidak ada", yang mudah dihitung.
3. Kejadian A dan B independen, P(A) = 0.5 dan P(B) = 0.2. Berapa P(A dan B)?
   - [ ] 0.7
   - [x] 0.1
   - [ ] 0.3
   > Untuk kejadian independen, kalikan.
4. Kenapa memakai seed tetap dalam simulasi?
   - [ ] Agar angkanya lebih acak
   - [x] Hasil run selalu sama, jadi bisa diulang dan diperiksa
   - [ ] Agar simulasinya lebih cepat
   > Keacakan yang bisa diulang memungkinkan kamu membandingkan dan men-debug.
<!-- /quiz -->
