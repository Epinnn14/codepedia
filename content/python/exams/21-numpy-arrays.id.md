---
title: Ujian: Array NumPy
---

<!-- quiz -->
1. Apa hasil `np.arange(2, 10, 3)`?
   - [x] `[2 5 8]`
   - [ ] `[2 5 8 11]`
   - [ ] `[2 3 4 5 6 7 8 9]`
   > Seperti `range`, `arange` mulai dari 2, melangkah 3, dan berhenti sebelum 10.
2. Sebuah array ber-shape `(4, 5)`. Berapa banyak elemennya?
   - [ ] 9
   - [x] 20
   - [ ] 45
   > 4 baris dengan 5 kolom: 4 × 5 = 20, sama dengan `a.size`.
3. Setelah `b = a[1:3]` lalu `b[0] = 0`, apa yang terjadi pada `a`?
   - [ ] Tidak ada, `b` adalah salinan
   - [x] `a[1]` menjadi 0, karena slice adalah view
   - [ ] Error
   > Slice NumPy berbagi memori dengan aslinya. Pakai `.copy()` untuk array yang terpisah.
4. Ekspresi mana yang menyisakan bilangan genap dari array bilangan bulat `a`?
   - [x] `a[a % 2 == 0]`
   - [ ] `a[::2]`
   - [ ] `a.even()`
   > Perbandingan menghasilkan mask boolean, satu nilai per elemen; mengindeks dengannya menyisakan yang True. `a[::2]` mengambil setiap posisi kedua, apa pun nilainya.
<!-- /quiz -->

<!-- task -->
## Hari panas

Baris pertama berisi suhu harian dipisah spasi, baris kedua sebuah batas. Dengan mask boolean NumPy, cetak berapa hari yang **di atas** batas sebagai `hot days: N`, lalu suhu-suhu panas itu sesuai urutan aslinya dipisah spasi, atau `none` jika tidak ada.

```python starter
import numpy as np

temps = np.array(input().split(), dtype=int)
limit = int(input())
# tulis kodemu di sini
```

```python solution
import numpy as np

temps = np.array(input().split(), dtype=int)
limit = int(input())
hot = temps[temps > limit]
print(f"hot days: {hot.size}")
print(" ".join(map(str, hot)) if hot.size else "none")
```

```tests
in:
31 24 33 28 35 22
30
out:
hot days: 3
31 33 35
---
in:
20 21 22
25
out:
hot days: 0
none
---
in:
30 30 31
30
out:
hot days: 1
31
---
in:
40
39
out:
hot days: 1
40
```

<!-- explain -->
**Teori.** `temps > limit` membandingkan semua elemen sekaligus dan menghasilkan array berisi True dan False. Mengindeks dengan mask itu menyisakan tepat elemen yang True, sesuai urutan aslinya.

**Praktik.** "Di atas" berarti `>`, jadi hari yang sama dengan batas tidak termasuk panas. `hot.size` menghitung elemen yang tersisa, dan hasil kosong perlu cabang sendiri untuk `none`.
<!-- /task -->

<!-- task -->
## Cari nilai terbesar di grid

Baris pertama berisi dua angka, banyak baris dan kolom. Lalu datang baris-baris bilangan bulat sebanyak itu. Cetak `shape R C`, lalu kolom kedua (indeks kolom 1) dipisah spasi, lalu `max V at row I col J` untuk nilai terbesar (yang pertama dalam urutan baca jika muncul lebih dari sekali).

```python starter
import numpy as np

r, c = map(int, input().split())
grid = np.array([input().split() for _ in range(r)], dtype=int)
# tulis kodemu di sini
```

```python solution
import numpy as np

r, c = map(int, input().split())
grid = np.array([input().split() for _ in range(r)], dtype=int)
print("shape", *grid.shape)
print(" ".join(map(str, grid[:, 1])))
i, j = np.unravel_index(grid.argmax(), grid.shape)
print(f"max {grid[i, j]} at row {i} col {j}")
```

```tests
in:
2 3
80 92 75
68 85 90
out:
shape 2 3
92 85
max 92 at row 0 col 1
---
in:
3 2
1 2
3 4
5 6
out:
shape 3 2
2 4 6
max 6 at row 2 col 1
---
in:
2 2
7 7
1 7
out:
shape 2 2
7 7
max 7 at row 0 col 0
```

<!-- explain -->
**Teori.** List berisi baris-baris menjadi array 2-D dengan `shape` (baris, kolom). `grid[:, 1]` mengambil kolom 1 dari setiap baris. `argmax` mengembalikan posisi di array yang diratakan, dan `np.unravel_index` mengubahnya kembali menjadi (baris, kolom).

**Praktik.** `argmax` mengembalikan nilai terbesar pertama dalam urutan baca, tepat seperti aturan yang diminta. `print("shape", *grid.shape)` membongkar tuple sehingga angkanya tercetak dengan spasi.
<!-- /task -->
