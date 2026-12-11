---
title: Ujian: Alat fungsional
---

<!-- quiz -->
1. Apa yang dikembalikan `map(f, items)` di Python 3?
   - [ ] List
   - [x] Iterator malas
   - [ ] Tuple
   > `map` dan `filter` menghitung nilai sesuai permintaan; bungkus dengan `list(...)` untuk melihat semuanya.
2. Apa yang terjadi saat melakukan loop dua kali atas generator yang sama?
   - [ ] Loop kedua melihat nilainya lagi
   - [x] Loop kedua tidak melihat apa pun
   - [ ] Error
   > Generator habis setelah satu kali jalan; panggil lagi fungsi generatornya untuk mendapat yang baru.
3. Apa yang diingat sebuah closure?
   - [ ] Tidak ada
   - [x] Variabel dari panggilan fungsi yang membuatnya
   - [ ] Semua variabel global saat itu
   > Fungsi di dalam tetap bisa mengakses variabel panggilan yang membungkusnya, bahkan setelah panggilan itu selesai.
4. `@timer` di atas `def work():` adalah singkatan dari…
   - [x] `work = timer(work)`
   - [ ] `timer = work(timer)`
   - [ ] `work.timer = True`
   > Decorator menerima fungsinya dan nilai kembaliannya menggantikan fungsi itu.
<!-- /quiz -->

<!-- task -->
## Mengurutkan orang

Setiap baris input berisi nama dan umur (`nama umur`). Cetak orang-orangnya diurutkan menurut umur dari tertua ke termuda, dan menurut nama A sampai Z jika umurnya sama, sebagai `nama (umur)`. Lalu cetak nama semua yang berumur di bawah 18, dipisah koma dan spasi, memakai `filter` dan `map` (cetak `-` jika tidak ada).

```python starter
import sys

people = [(name, int(age)) for name, age in (line.split() for line in sys.stdin if line.strip())]
# tulis kodemu di sini
```

```python solution
import sys

people = [(name, int(age)) for name, age in (line.split() for line in sys.stdin if line.strip())]
for name, age in sorted(people, key=lambda p: (-p[1], p[0])):
    print(f"{name} ({age})")
young = list(map(lambda p: p[0], filter(lambda p: p[1] < 18, people)))
print(", ".join(young) if young else "-")
```

```tests
in:
Rina 17
Andi 30
Budi 30
Cici 9
out:
Andi (30)
Budi (30)
Rina (17)
Cici (9)
Rina, Cici
---
in:
Sam 40
out:
Sam (40)
-
---
in:
b 1
a 1
out:
a (1)
b (1)
b, a
```

<!-- explain -->
**Teori.** Fungsi `key` mengubah setiap item menjadi nilai yang dibandingkan; kunci tuple `(-umur, nama)` mengurutkan umur menurun, lalu nama menaik. `filter` menyimpan item yang lolos uji dan `map` mengubah masing-masing; keduanya malas sampai `list` atau `join` memakainya.

**Praktik.** Daftar di bawah 18 tahun mengikuti urutan **input**, karena yang difilter adalah `people`, bukan list yang sudah diurutkan. List comprehension (`[n for n, a in people if a < 18]`) adalah gaya Python yang lebih umum; `map`/`filter` dengan `lambda` dipakai di sini karena soal memintanya.
<!-- /task -->

<!-- task -->
## Generator Fibonacci

Tulis generator `fib()` yang menghasilkan bilangan Fibonacci 0, 1, 1, 2, 3, 5, … tanpa akhir. Baca `n` lalu cetak `n` bilangan pertama dalam satu baris (pakai `itertools.islice`), lalu jumlah bilangan genap di antaranya.

```python starter
from itertools import islice


def fib():
    # tulis kodemu di sini
    yield 0


n = int(input())
first = list(islice(fib(), n))
print(" ".join(map(str, first)))
print(sum(x for x in first if x % 2 == 0))
```

```python solution
from itertools import islice


def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


n = int(input())
first = list(islice(fib(), n))
print(" ".join(map(str, first)))
print(sum(x for x in first if x % 2 == 0))
```

```tests
in:
7
out:
0 1 1 2 3 5 8
10
---
in:
1
out:
0
0
---
in:
12
out:
0 1 1 2 3 5 8 13 21 34 55 89
44
---
in:
0
out:

0
```

<!-- explain -->
**Teori.** `yield` menjeda fungsi dan memberikan satu nilai; permintaan berikutnya melanjutkan tepat setelahnya. Generator tak terbatas aman karena tidak ada yang dihitung sampai diminta, dan `islice` meminta tepat `n` nilai.

**Praktik.** Penugasan tuple `a, b = b, a + b` memperbarui kedua angka sekaligus; menulis `a = b` lalu `b = a + b` memakai `a` yang baru dan memberi deret yang salah. Mengubah potongannya menjadi list membuatnya bisa dipakai dua kali (dicetak dan dijumlahkan).
<!-- /task -->
