---
title: Fungsi
level: beginner
minutes: 30
summary: Membuat fungsi dengan def, parameter dan nilai kembali, argumen bawaan dan argumen bernama, *args dan **kwargs, cakupan lokal, docstring, dan rekursi di call stack.
---

## Mengapa fungsi

Fungsi memberi nama pada sepotong pekerjaan, sehingga kamu bisa memakainya berkali-kali, mengujinya sendiri, dan membaca program di tingkat yang lebih tinggi. Kamu sudah memakai fungsi bawaan: `print`, `len`, `int`. Sekarang kamu membuat fungsimu sendiri dengan `def`.

```python run
def sapa(nama):
    print(f"Halo, {nama}!")

sapa("Ayu")
sapa("Bayu")
```
```output
Halo, Ayu!
Halo, Bayu!
```

`nama` adalah *parameter*: nama lokal yang menerima *argumen* yang diberikan di setiap pemanggilan. Badan fungsi hanya berjalan ketika fungsi dipanggil, bukan ketika didefinisikan.

## Mengembalikan nilai

`return` mengirim nilai kembali ke pemanggil dan mengakhiri fungsi. Fungsi yang tidak pernah mencapai `return` mengembalikan `None`. Mengembalikan nilai, alih-alih mencetaknya, membiarkan pemanggil memutuskan mau diapakan nilai itu.

```python run
def luas(lebar, tinggi):
    return lebar * tinggi

def teriak(teks):
    print(teks.upper())

ruang = luas(3, 4) + luas(2, 2)
print(ruang)
hasil = teriak("hai")
print(hasil)
```
```output
16
HAI
None
```

Fungsi bisa mengembalikan beberapa nilai sebagai tuple, yang dibongkar oleh pemanggil:

```python run
def min_maks(angka):
    return min(angka), max(angka)

terendah, tertinggi = min_maks([7, 2, 9, 4])
print(terendah, tertinggi)
```
```output
2 9
```

## Argumen bawaan dan argumen bernama

Parameter dengan nilai bawaan boleh tidak diisi. Argumen juga bisa diberikan dengan namanya, dalam urutan apa pun, sehingga pemanggilan dengan banyak opsi mudah dibaca.

```python run
def harga(jumlah, pajak=0.11, diskon=0):
    return round(jumlah * (1 + pajak) - diskon)

print(harga(100_000))
print(harga(100_000, diskon=5_000))
print(harga(jumlah=50_000, pajak=0))
```
```output
111000
106000
50000
```

Nilai bawaan dibuat **sekali**, saat fungsi didefinisikan. Jangan pernah memakai nilai yang bisa berubah seperti `[]` sebagai bawaan: ia akan dipakai bersama oleh semua pemanggilan. Pakai `None` lalu buat list-nya di dalam.

```python run
def tambah_salah(barang, keranjang=[]):
    keranjang.append(barang)
    return keranjang

def tambah_benar(barang, keranjang=None):
    if keranjang is None:
        keranjang = []
    keranjang.append(barang)
    return keranjang

print(tambah_salah("a"), tambah_salah("b"))
print(tambah_benar("a"), tambah_benar("b"))
```
```output
['a', 'b'] ['a', 'b']
['a'] ['b']
```

## Argumen sebanyak apa pun

`*args` mengumpulkan argumen posisi tambahan ke dalam tuple, dan `**kwargs` mengumpulkan argumen bernama tambahan ke dalam dictionary. Namanya hanya kebiasaan; tanda bintangnyalah yang bekerja.

```python run
def total(*angka):
    return sum(angka)

def tag(nama, **atribut):
    bagian = " ".join(f'{k}="{v}"' for k, v in atribut.items())
    return f"<{nama} {bagian}>"

print(total(1, 2, 3), total())
print(tag("img", src="kucing.png", alt="Seekor kucing"))
deret = [4, 5, 6]
print(total(*deret))     # * menyebar list menjadi argumen
```
```output
6 0
<img src="kucing.png" alt="Seekor kucing">
15
```

## Cakupan: tempat nama tinggal

Nama yang dibuat di dalam fungsi bersifat **lokal**: hanya ada selama pemanggilan itu berjalan, dan tidak bentrok dengan nama di luar. Fungsi bisa *membaca* nama dari modul di sekitarnya, tetapi memberi nilai pada sebuah nama di dalam fungsi membuatnya lokal kecuali kamu menyatakannya `global`, yang jarang merupakan ide bagus; kembalikan nilai saja.

```python run
kali = 2          # nama global

def gandakan(x):
    hasil = x * kali   # membaca kali yang global
    return hasil

print(gandakan(21))
print(hasil)
```
```output
42
Traceback (most recent call last):
  File "main.py", line 8, in <module>
    print(hasil)
          ^^^^^
NameError: name 'hasil' is not defined. Did you mean: 'hash'?
```

## Docstring dan petunjuk tipe

String tepat setelah `def` adalah *docstring* fungsi: `help()` dan editor menampilkannya. Petunjuk tipe mendokumentasikan apa yang masuk dan keluar.

```python run
def imt(berat_kg: float, tinggi_m: float) -> float:
    """Indeks massa tubuh: berat dibagi kuadrat tinggi."""
    return berat_kg / tinggi_m ** 2

print(f"{imt(60, 1.65):.1f}")
print(imt.__doc__)
```
```output
22.0
Indeks massa tubuh: berat dibagi kuadrat tinggi.
```

## Rekursi dan call stack

<!-- diagram: call-stack -->

Setiap pemanggilan mendapat *frame* sendiri di **call stack**, berisi parameter dan nama lokalnya. Ketika fungsi selesai, frame-nya dibuang dan eksekusi berlanjut di pemanggil. Fungsi yang memanggil dirinya sendiri disebut *rekursif*; ia butuh *kasus dasar* yang menghentikan pemanggilan.

```python run
def faktorial(n):
    if n <= 1:            # kasus dasar
        return 1
    return n * faktorial(n - 1)

print(faktorial(5))
print(len(str(faktorial(100))), "digit pada 100!")
```
```output
120
158 digit pada 100!
```

`faktorial(5)` menunggu `faktorial(4)`, yang menunggu `faktorial(3)`, terus sampai kasus dasar; lalu hasilnya dikalikan sambil kembali ke atas. Python membatasi kedalamannya (sekitar 1000 frame secara bawaan), jadi untuk urutan yang panjang loop biasanya lebih baik.

<!-- quiz -->
1. Apa yang dikembalikan fungsi yang tidak punya pernyataan `return`?
   - [ ] `0`
   - [x] `None`
   - [ ] Muncul error
   > Mencapai akhir badan fungsi otomatis mengembalikan `None`.
2. Apa yang salah dengan `def tambah(barang, daftar=[])`?
   - [ ] Parameter terakhir tidak boleh punya nilai bawaan
   - [x] List yang sama dipakai bersama oleh setiap pemanggilan yang memakai nilai bawaan
   - [ ] List tidak boleh menjadi parameter
   > Nilai bawaan dibuat sekali, saat definisi. Pakai `None` lalu buat list baru di dalam fungsi.
3. Di dalam `def f(*args):`, apa isi `args` untuk pemanggilan `f(1, 2)`?
   - [ ] List `[1, 2]`
   - [x] Tuple `(1, 2)`
   - [ ] Dua variabel terpisah
   > `*args` mengemas argumen posisi tambahan ke dalam tuple.
4. Apa yang membuat fungsi rekursif berhenti?
   - [ ] Python menghentikannya setelah sepuluh pemanggilan
   - [x] Kasus dasar yang kembali tanpa memanggil dirinya lagi
   - [ ] Pernyataan `break`
   > Tanpa kasus dasar, frame terus menumpuk sampai Python memunculkan `RecursionError`.
<!-- /quiz -->
