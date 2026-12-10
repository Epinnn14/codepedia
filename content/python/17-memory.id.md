---
title: Memori, referensi, dan mutabilitas
level: advanced
minutes: 30
summary: Cara nama merujuk ke objek, aliasing, tipe mutable dan immutable, is dibanding ==, salinan dangkal dan dalam, jebakan argumen bawaan mutable, dan cara Python membebaskan memori.
---

## Nama merujuk ke objek

Variabel Python tidak menyimpan nilai di dalam kotak. Variabel adalah **nama yang merujuk ke sebuah objek** di suatu tempat di memori. Penugasan `b = a` tidak menyalin apa pun: ia menempelkan nama kedua ke objek yang sama. Dua nama untuk satu objek disebut **alias**.

```python run
a = [1, 2, 3]
b = a                 # list yang sama, nama kedua
b.append(4)
print(a)              # berubah lewat b
print(a is b, id(a) == id(b))

b = [9]               # mengikat ulang b memindahkan namanya; a tidak tersentuh
print(a, b, a is b)
```
```output
[1, 2, 3, 4]
True True
[1, 2, 3, 4] [9] False
```

`id(x)` adalah angka yang unik untuk sebuah objek selama objek itu ada. `a is b` bertanya "objek yang sama?"; `a == b` bertanya "nilainya sama?".

## Mutable dan immutable

Objek **immutable** tidak bisa berubah setelah dibuat: `int`, `float`, `str`, `tuple`, `frozenset`, `bool`, `None`. Operasi pada objek itu membuat objek baru. Objek **mutable** berubah di tempat: `list`, `dict`, `set`, dan sebagian besar objek dari class buatanmu. Aliasing hanya mengejutkan pada objek mutable.

```python run
s = "kucing"
t = s
t += "ku"             # membuat string baru dan mengikat ulang t
print(s, t)

angka = [1, 2]
sama = angka
sama += [3]           # += pada list memperpanjang list YANG SAMA di tempat
print(angka, sama)

titik = (1, [2, 3])   # tuple tidak bisa berubah, tetapi list di dalamnya bisa
titik[1].append(4)
print(titik)
```
```output
kucing kucingku
[1, 2, 3] [1, 2, 3]
(1, [2, 3, 4])
```

Hanya nilai immutable (dan tuple berisi nilai immutable) yang bisa menjadi kunci dictionary atau anggota set, karena hash-nya tidak boleh berubah.

## Fungsi menerima referensi

Mengoper argumen mengikat nama parameter ke objek milik pemanggil. Fungsi yang **mengubah isi** list mengubah list milik pemanggil; fungsi yang **mengikat ulang** parameternya hanya memindahkan namanya sendiri.

```python run
def tambah_barang(keranjang, barang):
    keranjang.append(barang)      # mengubah list milik pemanggil

def ganti(keranjang):
    keranjang = ["baru"]          # hanya mengikat ulang nama lokal

belanja = ["susu"]
tambah_barang(belanja, "roti")
ganti(belanja)
print(belanja)
```
```output
['susu', 'roti']
```

## Salinan dangkal dan dalam

Untuk mendapat list yang mandiri, salin list itu. **Salinan dangkal** (`list(x)`, `x.copy()`, `x[:]`, `copy.copy(x)`) adalah wadah luar baru yang tetap merujuk ke objek dalam yang sama. **Salinan dalam** (`copy.deepcopy`) menyalin semuanya sampai ke dasar.

<!-- diagram: shallow-copy -->

```python run
import copy

grid = [[0, 0], [0, 0]]
dangkal = grid.copy()
dalam = copy.deepcopy(grid)

dangkal[0][0] = 1        # list dalam dipakai bersama dengan grid
dangkal.append([7, 7])   # list luar tidak
dalam[1][1] = 9

print("grid   ", grid)
print("dangkal", dangkal)
print("dalam  ", dalam)

baris = [0] * 3
salah = [baris] * 2      # dua referensi ke SATU baris
benar = [[0] * 3 for _ in range(2)]
salah[0][0] = 5
benar[0][0] = 5
print(salah, benar)
```
```output
grid    [[1, 0], [0, 0]]
dangkal [[1, 0], [0, 0], [7, 7]]
dalam   [[0, 0], [0, 9]]
[[5, 0, 0], [5, 0, 0]] [[5, 0, 0], [0, 0, 0]]
```

`[[0] * 3] * 2` adalah bug klasik: `*` di luar mengulang referensinya, bukan barisnya. Buat list bersarang dengan comprehension.

## Argumen bawaan yang mutable

Nilai bawaan dievaluasi **sekali**, saat `def` dijalankan, bukan di setiap panggilan. Karena itu nilai bawaan yang mutable dipakai bersama oleh setiap panggilan yang tidak mengoper argumen tersebut.

```python run
def tambah_tag(tag, daftar=[]):     # satu list, dibuat sekali
    daftar.append(tag)
    return daftar

print(tambah_tag("a"))
print(tambah_tag("b"))              # kejutan: masih list yang sama

def tambah_tag_benar(tag, daftar=None):
    if daftar is None:
        daftar = []                  # list baru untuk tiap panggilan
    daftar.append(tag)
    return daftar

print(tambah_tag_benar("a"), tambah_tag_benar("b"))
```
```output
['a']
['a', 'b']
['a'] ['b']
```

Pakai `None` sebagai nilai bawaan dan buat objeknya di dalam fungsi.

## is dibanding ==

Pakai `==` untuk membandingkan nilai. Pakai `is` hanya untuk identitas, yang dalam praktik berarti `x is None` (hanya ada satu `None`). Bilangan bulat kecil dan string pendek kadang di-cache, sehingga `is` seolah berhasil pada nilai itu lalu gagal pada nilai lain.

```python run
a = [1, 2]
b = [1, 2]
print(a == b, a is b)

x = 10 ** 3
y = int("1000")
print(x == y, x is y)

nilai = None
print(nilai is None)
```
```output
True False
True False
True
```

## Cara memori dibebaskan

Python menghitung referensi ke setiap objek. Ketika hitungannya turun ke nol (nama terakhir dihapus atau diikat ulang, atau wadah yang memegangnya dibebaskan), memori objek itu langsung dilepas. **Pengumpul siklus** terpisah menemukan kelompok objek yang hanya saling merujuk. Kamu hampir tidak pernah membebaskan memori sendiri; `del nama` menghapus nama, belum tentu objeknya.

```python run
import sys

class Simpul:
    def __init__(self, nama):
        self.nama = nama
    def __del__(self):
        print(f"membebaskan {self.nama}")

a = Simpul("A")
b = a
print("referensi ke A:", sys.getrefcount(a) - 1)   # dikurangi argumen itu sendiri
del a
print("nama a dihapus; b masih memegangnya")
b = None
print("setelah b = None")
print(sys.getsizeof([]), sys.getsizeof([1, 2, 3]), "byte untuk objek list")
```
```output
referensi ke A: 2
nama a dihapus; b masih memegangnya
membebaskan A
setelah b = None
28 44 byte untuk objek list
```

`sys.getsizeof` hanya mengukur wadahnya sendiri, bukan objek yang dirujuknya, dan angka pastinya berbeda antarversi Python dan antarplatform. Python di halaman ini adalah build 32-bit, sehingga ukurannya lebih kecil daripada di komputer 64-bit pada umumnya (di sana 56 dan 88 byte).

<!-- quiz -->
1. Setelah `b = a` dengan `a` sebuah list, apa yang dilakukan `b.append(1)`?
   - [ ] Hanya mengubah `b`, karena `b` adalah salinan
   - [x] Mengubah satu list yang dirujuk kedua nama itu
   - [ ] Memunculkan error karena list tidak bisa dipakai bersama
   > Penugasan tidak pernah menyalin; ia mengikat nama lain ke objek yang sama.
2. Apa yang disalin `grid.copy()` untuk list berisi list?
   - [x] Hanya list luarnya; list di dalamnya dipakai bersama
   - [ ] Setiap list, sampai ke dasar
   - [ ] Tidak ada; ia mengembalikan objek yang sama
   > Itu salinan dangkal. Pakai `copy.deepcopy` agar benar-benar mandiri.
3. Mengapa `def f(isi=[])` adalah jebakan?
   - [ ] List tidak boleh menjadi nilai bawaan
   - [ ] List dibuat ulang dan dikosongkan di setiap panggilan
   - [x] List bawaan dibuat sekali dan dipakai bersama oleh setiap panggilan
   > Nilai bawaan dievaluasi saat `def` dijalankan. Pakai `None` dan buat list-nya di dalam.
4. Kapan sebaiknya memakai `is` alih-alih `==`?
   - [ ] Untuk membandingkan angka lebih cepat
   - [x] Untuk memeriksa identitas, biasanya `x is None`
   - [ ] Untuk membandingkan string
   > `==` membandingkan nilai; `is` bertanya apakah dua nama merujuk ke objek yang sama.
<!-- /quiz -->
