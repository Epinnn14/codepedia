---
title: Ujian: Interface dan generic
---

<!-- quiz -->
1. Apa itu "duck typing"?
   - [ ] Memeriksa `type(x)` sebelum setiap panggilan
   - [x] Memakai objek apa pun yang punya method yang dibutuhkan, apa pun class-nya
   - [ ] Cara menyalin objek
   > Jika punya `area()`, ia bisa dipakai sebagai bentuk. Python memeriksa method saat dipanggil, bukan class-nya.
2. Apa yang terjadi saat membuat objek dari ABC dengan `@abstractmethod` yang belum diimplementasi?
   - [ ] Berhasil, method-nya mengembalikan `None`
   - [x] `TypeError`: tidak bisa dibuat objeknya
   - [ ] Hanya peringatan
   > Abstract base class menolak membuat objek sampai setiap method abstrak diimplementasi.
3. Apa yang diberikan `typing.Protocol`?
   - [ ] Pemeriksaan saat program berjalan di setiap panggilan
   - [x] Tipe struktural yang diperiksa alat seperti mypy, tanpa perlu pewarisan
   - [ ] Panggilan method lebih cepat
   > Protocol menjelaskan bentuk yang harus dimiliki objek; pemeriksa statis memastikannya, sementara Python sendiri tetap duck-typed.
4. Pada `def first[T](items: list[T]) -> T`, apa itu `T`?
   - [x] Variabel tipe: hasilnya bertipe sama dengan item-itemnya
   - [ ] Class bernama T
   - [ ] Parameter saat program berjalan
   > Generic (sintaks Python 3.12) menghubungkan tipe untuk pemeriksa; tidak berpengaruh saat program berjalan.
<!-- /quiz -->

<!-- task -->
## Bentuk menurut luas

Setiap baris input menjelaskan sebuah bentuk: `circle r`, `square s`, atau `rect w h` (angka bisa berdesimal). Lengkapi class-nya sehingga masing-masing punya `area()` dan `name()`, lalu cetak setiap bentuk sebagai `nama: luas` dengan dua desimal, dari luas terbesar ke terkecil. Pakai `math.pi`.

```python starter
import math
import sys
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def name(self) -> str: ...


# tulis kodemu di sini


def parse(line: str) -> Shape:
    kind, *nums = line.split()
    values = [float(x) for x in nums]
    return {"circle": Circle, "square": Square, "rect": Rect}[kind](*values)


shapes = [parse(line) for line in sys.stdin if line.strip()]
for s in sorted(shapes, key=lambda s: s.area(), reverse=True):
    print(f"{s.name()}: {s.area():.2f}")
```

```python solution
import math
import sys
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def name(self) -> str: ...


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def name(self):
        return "circle"


class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s ** 2

    def name(self):
        return "square"


class Rect(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

    def name(self):
        return "rect"


def parse(line: str) -> Shape:
    kind, *nums = line.split()
    values = [float(x) for x in nums]
    return {"circle": Circle, "square": Square, "rect": Rect}[kind](*values)


shapes = [parse(line) for line in sys.stdin if line.strip()]
for s in sorted(shapes, key=lambda s: s.area(), reverse=True):
    print(f"{s.name()}: {s.area():.2f}")
```

```tests
in:
circle 1
square 2
rect 2 3
out:
rect: 6.00
square: 4.00
circle: 3.14
---
in:
square 1.5
out:
square: 2.25
---
in:
rect 10 0.5
circle 2
out:
circle: 12.57
rect: 5.00
```

<!-- explain -->
**Teori.** Abstract base class `Shape` adalah kontrak: setiap subclass wajib menyediakan `area()` dan `name()`, jika tidak pembuatan objeknya gagal. Loop pengurutan hanya memanggil kedua method itu, sehingga bekerja untuk bentuk apa pun, termasuk yang ditambahkan nanti.

**Praktik.** Setiap class menyimpan yang dibutuhkannya dan mengimplementasikan kedua method. Fungsi `parse` memetakan kata ke class dengan dictionary, lebih rapi daripada rangkaian `if` yang panjang dan langsung gagal (`KeyError`) pada bentuk yang tidak dikenal.
<!-- /task -->

<!-- task -->
## Maksimum generik

Tulis fungsi generik `largest[T](items: list[T], key) -> T` yang mengembalikan item dengan `key(item)` terbesar, mempertahankan yang **pertama** jika seri, tanpa memakai `max`. Baca kata-kata dalam satu baris lalu cetak kata terpanjang (yang pertama jika seri), lalu baca angka di baris berikutnya dan cetak angka dengan nilai mutlak terbesar (yang pertama jika seri).

```python starter
from typing import Callable


def largest[T](items: list[T], key: Callable[[T], float]) -> T:
    # tulis kodemu di sini
    return items[0]


words = input().split()
numbers = [int(x) for x in input().split()]
print(largest(words, len))
print(largest(numbers, abs))
```

```python solution
from typing import Callable


def largest[T](items: list[T], key: Callable[[T], float]) -> T:
    best = items[0]
    for item in items[1:]:
        if key(item) > key(best):
            best = item
    return best


words = input().split()
numbers = [int(x) for x in input().split()]
print(largest(words, len))
print(largest(numbers, abs))
```

```tests
in:
kiwi banana fig cherry
3 -7 5
out:
banana
-7
---
in:
a bb cc
-4 4
out:
bb
-4
---
in:
solo
0
out:
solo
0
```

<!-- explain -->
**Teori.** Parameter tipe `T` berarti "hasilnya bertipe sama dengan item-itemnya", sehingga pemeriksa tahu `largest(words, len)` adalah `str`. Mengoper `key` sebagai fungsi membuat satu algoritma bekerja untuk perbandingan apa pun.

**Praktik.** Pakai `>` yang ketat agar item berikutnya dengan kunci sama tidak menggantikan yang pertama; `>=` justru mengembalikan nilai seri yang terakhir. Mulai dari `items[0]` lalu loop atas sisanya.
<!-- /task -->
