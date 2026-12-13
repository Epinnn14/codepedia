---
title: Ujian: Berhitung dengan NumPy
---

<!-- quiz -->
1. Untuk array `a` ber-shape `(3, 4)`, apa shape `a.mean(axis=1)`?
   - [x] `(3,)`
   - [ ] `(4,)`
   - [ ] `(3, 4)`
   > Axis yang disebut akan hilang: merata-ratakan 4 kolom menyisakan satu nilai per baris.
2. Pasangan shape mana yang bisa di-broadcast bersama?
   - [ ] `(4, 3)` dan `(4,)`
   - [x] `(4, 3)` dan `(3,)`
   - [ ] `(4, 3)` dan `(2, 3)`
   > Disejajarkan dari kanan, 3 cocok dengan 3 dan dimensi yang tidak ada dianggap 1. `(4,)` akan bertemu 3, dan 2 serta 4 berbeda.
3. Apa beda `A * B` dan `A @ B`?
   - [ ] Tidak ada
   - [x] `*` mengalikan per elemen, `@` adalah perkalian matriks
   - [ ] `@` lebih cepat
   > Perkalian matriks menggabungkan baris A dengan kolom B; `*` memasangkan elemen di posisi yang sama.
4. Mengapa menulis kode vektor daripada loop Python di atas array?
   - [x] Kode itu berjalan di kode terkompilasi dan terbaca seperti rumusnya
   - [ ] Loop tidak bisa dipakai untuk array
   - [ ] Kode itu memakai angka yang kurang presisi
   > Loop bekerja elemen demi elemen di Python; satu ekspresi array menyerahkan seluruh pekerjaan ke kode terkompilasi yang cepat.
<!-- /quiz -->

<!-- task -->
## Rata-rata per tes

Baris pertama berisi banyak siswa. Setiap baris berikutnya berisi tiga nilai tes satu siswa. Cetak rata-rata tiap tes (kolom), dibulatkan satu desimal, dipisah spasi. Lalu cetak `best student: I`, yaitu indeks (mulai 0) siswa dengan rata-rata tertinggi; yang pertama jika ada yang sama.

```python starter
import numpy as np

n = int(input())
scores = np.array([input().split() for _ in range(n)], dtype=float)
# tulis kodemu di sini
```

```python solution
import numpy as np

n = int(input())
scores = np.array([input().split() for _ in range(n)], dtype=float)
print(" ".join(f"{m:.1f}" for m in scores.mean(axis=0)))
print("best student:", scores.mean(axis=1).argmax())
```

```tests
in:
3
80 92 75
68 85 90
95 70 88
out:
81.0 82.3 84.3
best student: 2
---
in:
1
50 60 70
out:
50.0 60.0 70.0
best student: 0
---
in:
2
70 80 90
90 80 70
out:
80.0 80.0 80.0
best student: 0
```

<!-- explain -->
**Teori.** `axis=0` merata-ratakan ke bawah dan memberi satu nilai per tes; `axis=1` merata-ratakan ke samping dan memberi satu nilai per siswa. `argmax` memberi posisi nilai terbesar, dan yang pertama jika sama.

**Praktik.** Baca nilai sebagai float supaya rata-ratanya tepat, dan format masing-masing dengan `f"{m:.1f}"`, sehingga setiap rata-rata tampil dengan tepat satu desimal, termasuk `80.0`.
<!-- /task -->

<!-- task -->
## Skala ke 0 sampai 1

Baca angka-angka di satu baris. Skalakan sehingga yang terkecil menjadi 0 dan yang terbesar menjadi 1 (min-max scaling: `(x - min) / (max - min)`), dengan satu ekspresi untuk seluruh array, lalu cetak dibulatkan dua desimal, dipisah spasi. Jika semua angka sama, cetak 0.00 untuk masing-masing.

```python starter
import numpy as np

x = np.array(input().split(), dtype=float)
# tulis kodemu di sini
```

```python solution
import numpy as np

x = np.array(input().split(), dtype=float)
span = x.max() - x.min()
scaled = (x - x.min()) / span if span else np.zeros_like(x)
print(" ".join(f"{v:.2f}" for v in scaled))
```

```tests
in:
10 20 15 30
out:
0.00 0.50 0.25 1.00
---
in:
5 5 5
out:
0.00 0.00 0.00
---
in:
-2 0 2
out:
0.00 0.50 1.00
---
in:
3.5
out:
0.00
```

<!-- explain -->
**Teori.** Mengurangi array dengan satu angka akan mem-broadcast angka itu ke setiap elemen, begitu juga pembagian. Satu baris menskalakan seluruh array, persis cara fitur disiapkan untuk machine learning.

**Praktik.** Jika semua nilai sama, `max - min` bernilai 0 dan pembagian akan menghasilkan `nan`. Periksa rentangnya dulu dan kembalikan nol sebagai gantinya.
<!-- /task -->
