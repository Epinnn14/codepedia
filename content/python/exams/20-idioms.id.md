---
title: Ujian: Idiom Pythonic
---

<!-- quiz -->
1. Mana cara Pythonic untuk loop dengan indeks?
   - [ ] `for i in range(len(items)):`
   - [x] `for i, item in enumerate(items):`
   - [ ] `i = 0` dan `while`
   > `enumerate` memberi indeks dan item sekaligus.
2. Apa yang dilakukan `zip(a, b)` ketika `a` lebih panjang dari `b`?
   - [ ] Memunculkan error
   - [x] Berhenti di yang lebih pendek
   - [ ] Mengisi dengan `None`
   > Berikan `strict=True` jika panjangnya harus sama, atau pakai `itertools.zip_longest` untuk mengisi.
3. Apa itu guard clause?
   - [x] `return` atau `raise` lebih awal untuk kasus khusus, agar jalur utama tidak bersarang
   - [ ] `try` di sekitar seluruh fungsi
   - [ ] Variabel privat
   > Menangani kasus khusus lebih dulu membuat logika utama tetap rata dan mudah dibaca.
4. Apa yang dilakukan `defaults | settings` pada dua dict?
   - [ ] Hanya menyimpan kunci yang sama
   - [x] Menggabungkannya; nilai dari sisi kanan menang
   - [ ] Memunculkan `TypeError`
   > Gabungan dict (Python 3.9+) membuat dict baru.
<!-- /quiz -->

<!-- task -->
## Tulis ulang dengan gaya Pythonic

Baris pertama berisi nama, baris kedua skor yang bersesuaian (bilangan bulat), keduanya dipisah spasi. Cetak setiap nama dengan peringkat dan skornya sebagai `1. Ana 95`, dari skor tertinggi ke terendah (A sampai Z jika seri). Lalu cetak `best: <nama>` dan `passed: <n>` (skor 60 ke atas). Pakai `zip`, `enumerate`, `sorted` dengan `key`, dan ekspresi generator; tanpa hitung-hitungan indeks.

```python starter
names = input().split()
scores = [int(x) for x in input().split()]
# tulis kodemu di sini
```

```python solution
names = input().split()
scores = [int(x) for x in input().split()]
ranked = sorted(zip(names, scores, strict=True), key=lambda p: (-p[1], p[0]))
for rank, (name, score) in enumerate(ranked, start=1):
    print(f"{rank}. {name} {score}")
print(f"best: {ranked[0][0]}")
print(f"passed: {sum(1 for s in scores if s >= 60)}")
```

```tests
in:
Ana Budi Cici
95 58 95
out:
1. Ana 95
2. Cici 95
3. Budi 58
best: Ana
passed: 2
---
in:
Solo
60
out:
1. Solo 60
best: Solo
passed: 1
---
in:
d c b a
10 20 30 40
out:
1. a 40
2. b 30
3. c 20
4. d 10
best: a
passed: 0
```

<!-- explain -->
**Teori.** `zip` memasangkan item dari dua urutan, `enumerate(..., start=1)` memberi nomor, dan unpacking tuple di kepala `for` menamai setiap bagian. `sum(1 for ...)` menghitung item yang lolos uji tanpa membuat list.

**Praktik.** `strict=True` mengubah input yang tidak cocok menjadi error alih-alih diam-diam membuang nama. Mengurutkan pasangannya bersama menjaga setiap skor tetap dengan namanya; mengurutkan kedua list secara terpisah akan merusak pasangannya.
<!-- /task -->

<!-- task -->
## Mengelompokkan dengan dict comprehension

Baca kata sampai input habis (berapa pun per baris). Kelompokkan menurut huruf pertamanya (huruf kecil) lalu cetak satu baris per huruf sesuai urutan abjad, sebagai `huruf: kata-kata`, dengan kata diurutkan tanpa duplikat, dipisah koma dan spasi. Pakai `defaultdict(set)` atau dict comprehension; operator walrus boleh dipakai.

```python starter
import sys
from collections import defaultdict

words = sys.stdin.read().lower().split()
# tulis kodemu di sini
```

```python solution
import sys
from collections import defaultdict

words = sys.stdin.read().lower().split()
groups: defaultdict[str, set[str]] = defaultdict(set)
for w in words:
    groups[w[0]].add(w)
for letter in sorted(groups):
    print(f"{letter}: {', '.join(sorted(groups[letter]))}")
```

```tests
in:
apple Avocado banana
cherry apple
out:
a: apple, avocado
b: banana
c: cherry
---
in:
zeta
out:
z: zeta
---
in:
b a b a
out:
a: a
b: b
```

<!-- explain -->
**Teori.** `defaultdict(set)` membuat set kosong saat sebuah kunci pertama kali dipakai, sehingga pengelompokan tidak butuh pemeriksaan `if key in d`. Set membuang duplikat; mengurutkannya mengubahnya menjadi list berurutan untuk dicetak.

**Praktik.** Ubah teks ke huruf kecil sekali saja, sebelum dipecah, agar `Avocado` dan `apple` masuk kelompok yang sama. Loop atas `sorted(groups)` untuk mencetak huruf secara berurutan; dictionary menyimpan urutan penambahan, yang di sini bukan urutan abjad.
<!-- /task -->
