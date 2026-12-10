---
title: Class, struct, dan objek
level: intermediate
minutes: 35
summary: Membuat class dengan atribut dan method, __init__ dan self, objek yang mudah dibaca dengan __repr__, dataclass, pewarisan dengan super(), property, dan method khusus.
---

## Class adalah cetak biru

**Class** menggambarkan suatu jenis benda: data yang dimilikinya (*atribut*) dan apa yang bisa dilakukannya (*method*). Setiap **objek** (atau *instance*) yang dibuat dari class punya salinan datanya sendiri. Kamu sudah memakai objek dari awal: setiap string adalah instance `str` dengan method seperti `upper()`.

<!-- diagram: class-instances -->

```python run
class Rekening:
    def __init__(self, pemilik, saldo=0):
        self.pemilik = pemilik
        self.saldo = saldo

    def setor(self, jumlah):
        self.saldo += jumlah

    def keterangan(self):
        return f"{self.pemilik}: {self.saldo:,}"

a = Rekening("Nina", 50_000)
b = Rekening("Omar")
a.setor(25_000)
print(a.keterangan())
print(b.keterangan())
```
```output
Nina: 75,000
Omar: 0
```

`__init__` berjalan saat objek dibuat dan menyiapkan atributnya. `self` adalah objek tempat method itu dipanggil: `a.setor(25_000)` sama dengan `Rekening.setor(a, 25_000)`. Python mengisi `self` untukmu, tetapi kamu harus menuliskannya sebagai parameter pertama.

## Objek yang mudah dibaca

Mencetak objek menampilkan sesuatu seperti `<__main__.Rekening object at 0x…>` kecuali class-nya menentukan cara menampilkan dirinya. `__repr__` memberi tampilan untuk developer (dipakai di list dan REPL), `__str__` tampilan untuk pengguna (dipakai `print`).

```python run
class Titik:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Titik({self.x}, {self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"

p = Titik(3, 4)
print(p)
print([p, Titik(0, 0)])
```
```output
(3, 4)
[Titik(3, 4), Titik(0, 0)]
```

## Dataclass

Banyak class sebagian besar hanya menyimpan data. Dekorator `@dataclass` menuliskan `__init__`, `__repr__`, dan `__eq__` untukmu dari field yang diberi anotasi. Inilah yang paling mirip dengan *struct* di Python.

```python run
from dataclasses import dataclass, field

@dataclass
class Tugas:
    judul: str
    prioritas: int = 3
    label: list[str] = field(default_factory=list)
    selesai: bool = False

t = Tugas("Tulis laporan", 1, ["kerja"])
print(t)
print(t == Tugas("Tulis laporan", 1, ["kerja"]))
t.selesai = True
print(t.selesai)
```
```output
Tugas(judul='Tulis laporan', prioritas=1, label=['kerja'], selesai=False)
True
True
```

`field(default_factory=list)` memberi setiap tugas list barunya sendiri; `= []` biasa akan ditolak karena alasan yang kamu lihat di [Fungsi](#/python/functions). Pakai `@dataclass(frozen=True)` untuk objek yang tidak boleh berubah setelah dibuat.

## Pewarisan

Sebuah class bisa **mewarisi** class lain: ia mendapat semua method induknya dan bisa menambah atau mengganti sebagian. `super()` memanggil versi method milik induk.

```python run
class Hewan:
    def __init__(self, nama):
        self.nama = nama

    def bersuara(self):
        return "..."

    def kenalkan(self):
        return f"{self.nama} bilang {self.bersuara()}"

class Kucing(Hewan):
    def bersuara(self):
        return "meong"

class Anjing(Hewan):
    def __init__(self, nama, trik):
        super().__init__(nama)
        self.trik = trik

    def bersuara(self):
        return "guk"

for peliharaan in [Kucing("Mochi"), Anjing("Bruno", "berguling"), Hewan("Umum")]:
    print(peliharaan.kenalkan())
print(isinstance(Kucing("x"), Hewan))
```
```output
Mochi bilang meong
Bruno bilang guk
Umum bilang ...
True
```

`kenalkan` ditulis sekali di `Hewan`, tetapi setiap objek menjawab dengan `bersuara` miliknya sendiri: itulah **polimorfisme**. Utamakan hierarki yang dangkal; jika sebuah class hanya *memakai* class lain, simpan sebagai atribut alih-alih mewarisinya (*komposisi*).

## Enkapsulasi dan property

Python tidak punya kata kunci `private`. Garis bawah di depan (`_saldo`) adalah kebiasaan yang berarti "internal, jangan disentuh dari luar". **Property** membuat sebuah method terlihat seperti atribut, sehingga kamu bisa memvalidasi atau menghitung nilai tanpa mengubah cara memakainya.

```python run
class Termometer:
    def __init__(self, celsius):
        self.celsius = celsius        # lewat setter di bawah

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, nilai):
        if nilai < -273.15:
            raise ValueError("di bawah nol mutlak")
        self._celsius = nilai

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

t = Termometer(30)
print(t.fahrenheit)
t.celsius = 100
print(t.fahrenheit)
t.celsius = -300
```
```output
86.0
212.0
Traceback (most recent call last):
  File "main.py", line 23, in <module>
    t.celsius = -300
    ^^^^^^^^^
  File "main.py", line 12, in celsius
    raise ValueError("di bawah nol mutlak")
ValueError: di bawah nol mutlak
```

## Method khusus

Method dengan garis bawah ganda (method *dunder*) membuat objekmu bisa bekerja dengan operator dan fungsi bawaan Python: `__len__` untuk `len()`, `__eq__` untuk `==`, `__lt__` untuk `<` dan pengurutan, `__add__` untuk `+`, `__iter__` untuk loop `for`.

```python run
class Uang:
    def __init__(self, sen):
        self.sen = sen

    def __add__(self, lain):
        return Uang(self.sen + lain.sen)

    def __lt__(self, lain):
        return self.sen < lain.sen

    def __repr__(self):
        return f"Rp{self.sen / 100:,.2f}"

dompet = [Uang(150_000), Uang(2_500), Uang(99_950)]
print(sorted(dompet))
print(dompet[0] + dompet[1])
```
```output
[Rp25.00, Rp999.50, Rp1,500.00]
Rp1,525.00
```

<!-- quiz -->
1. Apa itu `self` di dalam method?
   - [ ] Class itu sendiri
   - [x] Objek tempat method itu dipanggil
   - [ ] Kata kunci yang tidak boleh diganti namanya
   > `obj.method(x)` menjadi `Class.method(obj, x)`; parameter pertama menerima `obj`. Nama `self` adalah kebiasaan yang kuat, bukan kata kunci.
2. Apa yang dibuatkan `@dataclass` untukmu?
   - [ ] Tabel database
   - [x] `__init__`, `__repr__`, dan `__eq__` dari field yang diberi anotasi
   - [ ] Atribut privat yang tidak bisa dibaca
   > Dataclass menghilangkan kode berulang pada class penyimpan data.
3. Di `class Anjing(Hewan)`, apa yang dilakukan `super().__init__(nama)`?
   - [x] Menjalankan `Hewan.__init__` agar penyiapan milik induk juga terjadi
   - [ ] Membuat objek Hewan kedua
   - [ ] Membuat `Anjing` mewarisi `Hewan`
   > Pewarisan berasal dari `class Anjing(Hewan)`. `super()` menjangkau versi method induk yang kamu timpa.
4. Method mana yang membuat `sorted()` bisa bekerja pada objekmu sendiri?
   - [ ] `__sort__`
   - [ ] `__str__`
   - [x] `__lt__`
   > Pengurutan membandingkan item dengan `<`, yang memanggil `__lt__`. Cara lain: berikan `key=` pada `sorted`.
<!-- /quiz -->
