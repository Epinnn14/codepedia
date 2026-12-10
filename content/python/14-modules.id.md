---
title: Modul dan package
level: intermediate
minutes: 25
summary: Memecah kode menjadi modul, bentuk-bentuk import, pustaka standar, penjaga __name__ == "__main__", package, dan memasang kode pihak ketiga dengan pip.
---

## Satu file adalah satu modul

Setiap file `.py` adalah sebuah **modul**: namespace berisi nama (fungsi, class, konstanta) yang bisa di-`import` oleh file lain. Modul membuat program yang terus tumbuh tetap mudah dibaca, membuat kode bisa dipakai ulang, dan mencegah nama bentrok, karena `bangun.luas` dan `ruang.luas` berada di namespace yang berbeda.

## Bentuk-bentuk import

```python run
import math                       # modulnya; pakai math.sqrt
from statistics import mean, median   # nama pilihan, dipakai tanpa awalan
import datetime as dt             # alias yang lebih pendek
from collections import Counter

print(math.sqrt(81), math.pi)
print(mean([3, 5, 10]), median([3, 5, 10]))
print(dt.date(2026, 8, 17).strftime("%A"))
print(Counter("mississippi").most_common(2))
```
```output
9.0 3.141592653589793
6 5
Monday
[('i', 4), ('s', 4)]
```

Utamakan `import modul` atau `from modul import nama`. Hindari `from modul import *`: semua nama publik tumpah ke filemu, sehingga pembaca tidak tahu asal sebuah nama, dan import berikutnya bisa diam-diam menimpa nama dari import sebelumnya.

## Menulis modul sendiri

Sebuah proyek biasanya punya beberapa file berdampingan:

```python
# bangun.py
PI = 3.14159

def luas_lingkaran(r):
    return PI * r * r

def luas_persegi(sisi):
    return sisi * sisi
```

```python
# main.py
import bangun
from bangun import luas_persegi

print(bangun.luas_lingkaran(2))
print(luas_persegi(3))
```

Halaman ini menjalankan satu file saja, jadi contoh di bawah menulis `bangun.py` terlebih dulu lalu meng-import-nya. Di komputermu sendiri kamu cukup membuat file itu di editor.

```python run
from pathlib import Path

Path("bangun.py").write_text('''
PI = 3.14159

def luas_lingkaran(r):
    return PI * r * r

def luas_persegi(sisi):
    return sisi * sisi

print("bangun.py sedang di-import")
''')

import bangun
from bangun import luas_persegi
import bangun   # sudah dimuat: filenya tidak dijalankan lagi

print(round(bangun.luas_lingkaran(2), 2))
print(luas_persegi(3))
print(bangun.__name__, "berada di", Path(bangun.__file__).name)
```
```output
bangun.py sedang di-import
12.57
9
bangun berada di bangun.py
```

Meng-import **menjalankan kode tingkat atas modul sekali saja**, lalu menyimpan modul itu di `sys.modules`. Import berikutnya memakai objek yang sudah tersimpan, itulah sebabnya pesannya hanya tercetak sekali.

## Penjaga `__main__`

Di dalam sebuah modul, `__name__` berisi nama modul itu. Di file yang kamu jalankan langsung, isinya `"__main__"`. Penjaga di bawah membuat satu file bisa berfungsi sebagai skrip sekaligus modul yang fungsinya di-import orang lain, tanpa menjalankan demonya saat di-import.

```python run
def ke_fahrenheit(c):
    return c * 9 / 5 + 32

def main():
    for c in (0, 37, 100):
        print(f"{c}°C = {ke_fahrenheit(c)}°F")

print("__name__ berisi", repr(__name__))
if __name__ == "__main__":
    main()
```
```output
__name__ berisi '__main__'
0°C = 32.0°F
37°C = 98.6°F
100°C = 212.0°F
```

## Package

**Package** adalah folder berisi modul. File bernama `__init__.py` menandainya dan dijalankan saat package di-import; file itu boleh kosong.

```text
toko/
    __init__.py
    keranjang.py
    pembayaran/
        __init__.py
        kartu.py
main.py
```

```python
from toko.keranjang import Keranjang      # import absolut, dari akar proyek
from toko.pembayaran import kartu

# di dalam toko/keranjang.py, import relatif ke modul saudaranya:
from .pembayaran.kartu import tagih
```

## Tempat Python mencari

`import x` mencari di folder skrip yang kamu jalankan, lalu pustaka standar, lalu package yang terpasang (daftarnya ada di `sys.path`). Dari sini muncul dua kesalahan klasik: menamai filemu sendiri `random.py` atau `math.py` menutupi modul aslinya, dan modul tidak bisa di-import dari folder yang tidak ada di path.

## Pustaka standar dan pip

Python datang dengan **pustaka standar** yang besar: `math`, `random`, `datetime`, `json`, `csv`, `pathlib`, `collections`, `itertools`, `re`, `unittest` dan banyak lagi. Cari di sana dulu sebelum menulis sesuatu sendiri.

Package pihak ketiga berasal dari Python Package Index (PyPI) dan dipasang dengan `pip`, sebaiknya di dalam **virtual environment** agar tiap proyek punya versinya sendiri:

```text
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install requests
python -m pip freeze > requirements.txt
```

Python versi browser di situs ini sudah berisi pustaka standar. Package Python murni bisa dimuat dengan `micropip`, tetapi itu di luar kebutuhan pelajaran ini.

<!-- quiz -->
1. Apa yang terjadi saat program menjalankan `import bangun` untuk kedua kalinya?
   - [ ] File dijalankan lagi dari atas
   - [x] Python memakai ulang modul yang sudah dimuat
   - [ ] Python memunculkan ImportError
   > Modul disimpan di `sys.modules`; kode tingkat atasnya hanya berjalan pada import pertama.
2. Di file yang kamu jalankan langsung, apa isi `__name__`?
   - [ ] Nama file tanpa `.py`
   - [x] `"__main__"`
   - [ ] `None`
   > Itulah sebabnya `if __name__ == "__main__":` hanya berjalan ketika file itu adalah programnya, bukan saat di-import.
3. Mengapa menamai filemu sendiri `random.py` menimbulkan masalah?
   - [ ] Nama file tidak boleh mengandung kata random
   - [ ] pip akan menghapusnya
   - [x] Filemu ditemukan lebih dulu dan menutupi modul standar `random`
   > Folder skrip itu sendiri berada paling depan di `sys.path`.
4. Untuk apa `__init__.py`?
   - [x] Menandai folder sebagai package dan dijalankan saat package di-import
   - [ ] Satu-satunya file yang boleh berisi class
   - [ ] Daftar package yang harus dipasang pip
   > Boleh kosong, atau menyiapkan nama-nama yang diekspor package.
<!-- /quiz -->
