---
title: Interface dan generic
level: intermediate
minutes: 30
summary: Duck typing, abstract base class yang memaksa method harus ada, Protocol yang diperiksa type checker, serta fungsi dan class generic yang bekerja untuk tipe apa pun.
---

## Duck typing

Banyak bahasa butuh *interface* yang eksplisit: daftar method yang dijanjikan sebuah tipe. Jawaban bawaan Python adalah **duck typing**: "jika berjalan seperti bebek dan bersuara seperti bebek, ia adalah bebek". Sebuah fungsi cukup memanggil method yang ia butuhkan, dan objek apa pun yang memilikinya bisa dipakai.

```python run
class Bebek:
    def suara(self):
        return "kwek"

class Robot:
    def suara(self):
        return "bip"

def bunyikan(benda):
    print(benda.suara())

bunyikan(Bebek())
bunyikan(Robot())
bunyikan(42)
```
```output
kwek
bip
Traceback (most recent call last):
  File "main.py", line 14, in <module>
    bunyikan(42)
    ~~~~~~~~^^^^
  File "main.py", line 10, in bunyikan
    print(benda.suara())
          ^^^^^^^^^^^
AttributeError: 'int' object has no attribute 'suara'
```

Duck typing itu fleksibel, tetapi method yang hilang baru ketahuan saat barisnya dijalankan. Dua alat di bawah ini menangkapnya lebih awal.

## Abstract base class

**Abstract base class** (ABC) menyatakan method yang *wajib* diimplementasikan oleh subclass. Python menolak membuat objek dari class yang masih punya method abstrak, jadi kesalahannya terlihat saat objek dibuat, bukan jauh di dalam pemanggilan berikutnya.

```python run
from abc import ABC, abstractmethod
import math

class Bentuk(ABC):
    @abstractmethod
    def luas(self) -> float: ...

    def keterangan(self):
        return f"{type(self).__name__} dengan luas {self.luas():.2f}"

class Lingkaran(Bentuk):
    def __init__(self, r):
        self.r = r
    def luas(self):
        return math.pi * self.r ** 2

class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

print(Lingkaran(1).keterangan())
Persegi(2)
```
```output
Lingkaran dengan luas 3.14
Traceback (most recent call last):
  File "main.py", line 22, in <module>
    Persegi(2)
    ~~~~~~~^^^
TypeError: Can't instantiate abstract class Persegi without an implementation for abstract method 'luas'
```

Pustaka standar memakai ABC di mana-mana: `collections.abc.Iterable`, `Mapping`, dan `Sequence` menggambarkan apa yang bisa dilakukan list, dict, dan container buatanmu sendiri.

## Protocol: interface tanpa pewarisan

`typing.Protocol` menggambarkan method yang harus dimiliki sebuah tipe, tetapi class **tidak** perlu mewarisinya: class apa pun dengan method yang cocok sudah memenuhi. Inilah duck typing yang bisa diverifikasi oleh type checker seperti *mypy* atau editormu sebelum program berjalan. Saat berjalan, Python mengabaikannya.

```python run
from typing import Protocol

class Penyapa(Protocol):
    def sapa(self, nama: str) -> str: ...

class Inggris:
    def sapa(self, nama: str) -> str:
        return f"Hello, {nama}"

class Indonesia:
    def sapa(self, nama: str) -> str:
        return f"Halo, {nama}"

def sambut(p: Penyapa, orang: list[str]) -> None:
    for o in orang:
        print(p.sapa(o))

sambut(Inggris(), ["Ana"])
sambut(Indonesia(), ["Budi", "Citra"])
```
```output
Hello, Ana
Halo, Budi
Halo, Citra
```

Pakai Protocol ketika kamu ingin menggambarkan bentuk yang sudah dimiliki class-class yang ada (bahkan yang bukan buatanmu); pakai ABC ketika kamu juga ingin berbagi kode dan memaksa subclass mengisi kekosongan.

## Fungsi generic

Fungsi **generic** bekerja untuk banyak tipe sambil tetap mengingat tipe yang mana. Sejak Python 3.12 kamu menulis parameter tipe di dalam kurung siku setelah nama fungsi. Di sini `T` berarti: apa pun tipe isi list-nya, `pertama` mengembalikan tipe yang sama.

```python run
def pertama[T](isi: list[T]) -> T | None:
    return isi[0] if isi else None

def terbesar[T: (int, float)](a: T, b: T) -> T:
    return a if a >= b else b

print(pertama([10, 20, 30]))
print(pertama(["x", "y"]))
print(pertama([]))
print(terbesar(3, 7), terbesar(2.5, 1.5))
```
```output
10
x
None
7 2.5
```

`T: (int, float)` *membatasi* `T` pada tipe-tipe itu. Type checker lalu tahu bahwa `pertama(["x"])` bertipe `str`, sehingga bisa memperingatkan jika nanti kamu memanggil method angka padanya.

## Class generic

Container adalah contoh klasik class generic. `Tumpukan[int]` dan `Tumpukan[str]` memakai satu implementasi yang sama, dan type checker menjaga agar isinya tidak tercampur.

```python run
class Tumpukan[T]:
    def __init__(self) -> None:
        self._isi: list[T] = []

    def dorong(self, item: T) -> None:
        self._isi.append(item)

    def ambil(self) -> T:
        return self._isi.pop()

    def __len__(self) -> int:
        return len(self._isi)

t = Tumpukan[str]()
t.dorong("a")
t.dorong("b")
print(t.ambil(), len(t))
```
```output
b 1
```

Ingat bahwa Python tidak memaksakan tipe-tipe ini saat program berjalan: `t.dorong(42)` tetap berjalan. Jalankan *mypy* (atau andalkan editormu) untuk mendapat pemeriksaannya; di versi Python lama, ide yang sama ditulis dengan `TypeVar` dan `Generic[T]`.

<!-- quiz -->
1. Apa itu duck typing?
   - [ ] Memeriksa tipe sebelum program berjalan
   - [x] Menerima objek apa pun yang punya method yang kamu panggil, apa pun class-nya
   - [ ] Mengubah objek ke tipe yang sama
   > Python tidak menanyakan class sebuah objek, hanya apakah method-nya ada ketika dipanggil.
2. Kapan Python mengeluh soal method abstrak yang belum ada?
   - [x] Saat kamu mencoba membuat instance dari class yang belum lengkap
   - [ ] Saat modul di-import
   - [ ] Hanya ketika method yang hilang itu dipanggil
   > `abc` memeriksa saat pembuatan instance, lebih awal dan lebih jelas daripada `AttributeError` nanti.
3. Bagaimana sebuah class memenuhi `Protocol`?
   - [ ] Harus mewarisi Protocol itu
   - [x] Cukup punya method dengan nama dan tanda tangan yang cocok
   - [ ] Harus didaftarkan dengan `Protocol.register`
   > Protocol bersifat *struktural*: yang penting bentuknya, bukan silsilahnya.
4. Apa yang dilakukan Python saat berjalan dengan `def f[T](x: T) -> T`?
   - [ ] Menolak argumen yang tipenya salah
   - [x] Menjalankan fungsinya seperti biasa; parameter tipe itu untuk type checker dan pembaca
   - [ ] Membuat satu salinan `f` yang terkompilasi untuk tiap tipe
   > Petunjuk tipe, termasuk generic, tidak dipaksakan saat kode berjalan.
<!-- /quiz -->
