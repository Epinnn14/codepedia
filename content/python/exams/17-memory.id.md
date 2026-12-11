---
title: Ujian: Memori, referensi, dan mutabilitas
---

<!-- quiz -->
1. Setelah `b = a` dengan `a` sebuah list, apa yang diubah `b.append(1)`?
   - [ ] Hanya `b`
   - [x] Satu list yang dirujuk kedua nama
   - [ ] Tidak ada
   > Penugasan tidak pernah menyalin; kedua nama adalah alias untuk satu list.
2. Apa yang dipakai bersama antara `copy.copy` (salinan dangkal) dari list berisi list dengan aslinya?
   - [ ] Tidak ada
   - [x] List-list di dalamnya
   - [ ] Hanya item pertama
   > Hanya list luarnya yang baru. Pakai `copy.deepcopy` agar benar-benar mandiri.
3. Mengapa `def add(item, items=[])` adalah bug?
   - [x] List bawaan dibuat sekali dan dipakai bersama oleh setiap panggilan
   - [ ] Nilai bawaan tidak boleh list
   - [ ] Bukan bug
   > Nilai bawaan dievaluasi saat `def` dijalankan. Pakai `None` dan buat list-nya di dalam fungsi.
4. Kapan sebuah objek dibebaskan di CPython?
   - [ ] Saat `del` dipanggil pada nama mana pun
   - [x] Saat tidak ada lagi referensi kepadanya (atau siklusnya dikumpulkan)
   - [ ] Hanya saat program selesai
   > Penghitungan referensi langsung membebaskan objek ketika hitungannya mencapai nol; pengumpul siklus menangani kelompok yang saling merujuk.
<!-- /quiz -->

<!-- task -->
## Perbaiki nilai bawaan yang dipakai bersama

`add_tag` pada kode awal memakai argumen bawaan yang mutable, sehingga tag bocor dari satu panggilan ke panggilan berikutnya. Perbaiki fungsinya (pertahankan nama dan parameternya) agar setiap panggilan tanpa `tags` dimulai dengan list baru. Setiap baris input berisi tag dipisah spasi; program mencetak list yang dibuat untuk setiap baris.

```python starter
import sys


def add_tags(new, tags=[]):
    # tulis kodemu di sini
    for t in new:
        tags.append(t)
    return tags


for line in sys.stdin:
    print(add_tags(line.split()))
```

```python solution
import sys


def add_tags(new, tags=None):
    if tags is None:
        tags = []
    for t in new:
        tags.append(t)
    return tags


for line in sys.stdin:
    print(add_tags(line.split()))
```

```tests
in:
a b
c
out:
['a', 'b']
['c']
---
in:
x
y
z
out:
['x']
['y']
['z']
---
in:
one two three
out:
['one', 'two', 'three']
```

<!-- explain -->
**Teori.** Nilai bawaan dievaluasi sekali, ketika `def` dijalankan, lalu disimpan bersama fungsinya. Karena itu nilai bawaan yang mutable (list) adalah satu objek bersama yang terus ditambahi oleh setiap panggilan.

**Praktik.** Perbaikan standarnya adalah `tags=None` ditambah `if tags is None: tags = []` di dalam fungsi, yang membuat list baru di setiap panggilan. Bandingkan dengan `is None`, bukan `== None` atau `not tags`: list kosong yang sengaja dioper tetap harus dipakai.
<!-- /task -->

<!-- task -->
## Salinan yang mandiri

Baris pertama berisi `baris kolom`. Buat grid berisi nol dengan ukuran itu, buat salinan **dalam** dan salinan **dangkal**, lalu set `deep[0][0] = 1`, `shallow[0][0] = 2`, dan tambahkan baris baru berisi angka 9 ke `shallow`. Cetak grid asli, salinan dalam, dan salinan dangkal, masing-masing satu baris, memakai `print`.

```python starter
import copy

rows, cols = map(int, input().split())
# tulis kodemu di sini
```

```python solution
import copy

rows, cols = map(int, input().split())
grid = [[0] * cols for _ in range(rows)]
deep = copy.deepcopy(grid)
shallow = copy.copy(grid)
deep[0][0] = 1
shallow[0][0] = 2
shallow.append([9] * cols)
print(grid)
print(deep)
print(shallow)
```

```tests
in:
2 2
out:
[[2, 0], [0, 0]]
[[1, 0], [0, 0]]
[[2, 0], [0, 0], [9, 9]]
---
in:
1 3
out:
[[2, 0, 0]]
[[1, 0, 0]]
[[2, 0, 0], [9, 9, 9]]
---
in:
3 1
out:
[[2], [0], [0]]
[[1], [0], [0]]
[[2], [0], [0], [9]]
```

<!-- explain -->
**Teori.** Salinan dangkal membuat list luar baru yang item-itemnya adalah list dalam yang **sama**, sehingga `shallow[0][0] = 2` juga mengubah `grid`. Menambah baris ke `shallow` hanya mengubah list luar yang baru. Salinan dalam menduplikasi setiap tingkat, sehingga `deep` benar-benar mandiri.

**Praktik.** Bangun grid dengan comprehension (`[[0] * cols for _ in range(rows)]`). `[[0] * cols] * rows` akan menaruh objek baris yang **sama** di setiap posisi, dan perubahan pada satu baris akan muncul di semuanya.
<!-- /task -->
