---
title: Ujian: Modul dan package
---

<!-- quiz -->
1. Apa beda `import math` dan `from math import sqrt`?
   - [ ] Tidak ada sama sekali
   - [x] Yang pertama memberi nama modul (`math.sqrt`), yang kedua langsung nama fungsinya (`sqrt`)
   - [ ] Yang kedua memuat kode lebih cepat
   > Keduanya memuat seluruh modul sekali; bedanya hanya nama mana yang muncul di filemu.
2. Apa isi `__name__` di modul yang di-import?
   - [ ] `"__main__"`
   - [x] Nama modulnya, seperti `"shapes"`
   - [ ] `None`
   > Hanya file yang dijalankan langsung yang mendapat `"__main__"`.
3. Modul mana yang menyediakan `Counter`, `defaultdict`, dan `deque`?
   - [ ] `itertools`
   - [x] `collections`
   - [ ] `functools`
   > `collections` berisi wadah-wadah khusus.
4. Dari mana package pihak ketiga biasanya berasal?
   - [x] PyPI, dipasang dengan `pip`
   - [ ] Selalu bagian dari Python
   - [ ] `import` mengunduhnya otomatis
   > Pasang ke virtual environment dengan `python -m pip install nama`.
<!-- /quiz -->

<!-- task -->
## Statistik

Baca bilangan bulat dalam satu baris. Dengan modul `statistics`, cetak rata-rata dengan dua desimal, median, dan modus (yang terkecil jika beberapa sama seringnya), masing-masing di barisnya sendiri.

```python starter
import statistics

nums = [int(x) for x in input().split()]
# tulis kodemu di sini
```

```python solution
import statistics

nums = [int(x) for x in input().split()]
print(f"{statistics.mean(nums):.2f}")
print(statistics.median(nums))
print(min(statistics.multimode(nums)))
```

```tests
in:
1 2 2 3 9
out:
3.40
2
2
---
in:
4 1 3 2
out:
2.50
2.5
1
---
in:
5
out:
5.00
5
5
---
in:
7 7 3 3 5
out:
5.00
5
3
```

<!-- explain -->
**Teori.** Pustaka standar sudah menyelesaikan masalah umum: `statistics.mean`, `median`, dan `multimode` sudah teruji dan menangani kasus tepian. `import statistics` menjaga nama modul tetap terlihat, sehingga pembaca tahu asal setiap fungsi.

**Praktik.** Median dari jumlah data genap adalah rata-rata dua nilai tengah, yang bisa berupa float (`2.5`). `statistics.mode` mengembalikan modus pertama yang ditemuinya, jadi saat seri pakai `multimode` lalu pilih dengan `min`.
<!-- /task -->

<!-- task -->
## Nama hari

Baca tanggal dengan bentuk `YYYY-MM-DD`, satu per baris, sampai input habis. Untuk masing-masing, cetak nama hari dalam bahasa Inggris dan urutan hari dalam tahun, seperti `Monday 229`. Pakai modul `datetime`.

```python starter
import sys
from datetime import date

for line in sys.stdin:
    # tulis kodemu di sini
    pass
```

```python solution
import sys
from datetime import date

for line in sys.stdin:
    d = date.fromisoformat(line.strip())
    print(d.strftime("%A"), d.timetuple().tm_yday)
```

```tests
in:
2026-08-17
out:
Monday 229
---
in:
2024-12-31
out:
Tuesday 366
---
in:
2000-01-01
2023-03-01
out:
Saturday 1
Wednesday 60
```

<!-- explain -->
**Teori.** `datetime.date` memahami kalender, termasuk tahun kabisat: `date.fromisoformat` mengurai `YYYY-MM-DD`, `strftime("%A")` memberi nama hari, dan `timetuple().tm_yday` urutan hari dalam tahun.

**Praktik.** Menghitung hari secara manual (rumus Zeller) mudah salah; modulnya sudah teruji. Buang karakter baris baru sebelum mengurai, karena `fromisoformat` tidak menerima spasi di akhir.
<!-- /task -->
