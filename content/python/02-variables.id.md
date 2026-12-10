---
title: Variabel, nilai, dan tipe
level: beginner
minutes: 20
summary: Nama yang menunjuk ke nilai, tipe bawaan (int, float, str, bool, None), konversi antar tipe, dan cara Python memeriksa tipe saat program berjalan.
---

## Variabel adalah nama untuk sebuah nilai

`=` memberi nama pada sebuah nilai. Setelah `jumlah = 3`, nama `jumlah` merujuk ke nilai `3` sampai kamu memberinya nilai lain. Tidak ada deklarasi terpisah dan tidak perlu menulis tipe: penugasan pertama sekaligus membuat namanya.

```python run
jumlah = 3
harga = 4.50
kota = "Bandung"
print(jumlah, harga, kota)

jumlah = jumlah + 1   # baca nilai lama, tambah satu, simpan hasilnya
print(jumlah)
```
```output
3 4.5 Bandung
4
```

Baca `jumlah = jumlah + 1` dari kanan ke kiri: Python menghitung `jumlah + 1` dengan nilai saat ini, lalu membuat `jumlah` merujuk ke hasilnya. `=` berarti "memberi nilai", bukan "sama dengan"; untuk membandingkan dipakai `==` (pelajaran berikutnya).

## Nama menunjuk ke objek

<!-- diagram: names-objects -->

Di Python setiap nilai adalah *objek* yang tinggal di suatu tempat di memori, dan variabel adalah label yang ditempelkan padanya. Dua nama bisa menunjuk ke objek yang sama; memberi nilai baru memindahkan labelnya, bukan mengubah objeknya. Model ini penting nanti saat kamu bekerja dengan list (lihat [Memori, referensi, dan mutabilitas](#/python/memory)).

## Tipe-tipe dasar

| Tipe | Contoh nilai | Dipakai untuk |
|---|---|---|
| `int` | `0`, `-7`, `10_000_000` | bilangan bulat sebesar apa pun |
| `float` | `3.14`, `-0.5`, `1e6` | bilangan dengan bagian pecahan |
| `str` | `"halo"`, `''` | teks |
| `bool` | `True`, `False` | ya atau tidak |
| `NoneType` | `None` | "tidak ada nilai" |

`type()` memberi tahu tipe sebuah nilai. Int di Python tidak pernah *overflow*: ia bisa sebesar yang muat di memori. Garis bawah pada angka hanya untuk memudahkan membaca.

```python run
print(type(42), type(3.0), type("42"), type(True), type(None))
print(2 ** 100)
print(10_000_000 + 1)
```
```output
<class 'int'> <class 'float'> <class 'str'> <class 'bool'> <class 'NoneType'>
1267650600228229401496703205376
10000001
```

## Tipe dinamis

Python bertipe **dinamis**: sebuah nama tidak punya tipe tetap, yang punya tipe adalah *nilainya*. Nama yang sama boleh berisi int sekarang dan string nanti. Python memeriksa tipe saat program berjalan, ketika sebuah operasi benar-benar terjadi, dan memunculkan `TypeError` kalau tipenya tidak cocok.

```python run
x = 10
print(x, type(x))
x = "sepuluh"
print(x, type(x))
print("total: " + 5)
```
```output
10 <class 'int'>
sepuluh <class 'str'>
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    print("total: " + 5)
          ~~~~~~~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

Python tidak menebak bahwa kamu ingin `"total: 5"`. Python juga bertipe **kuat**: ia menolak mencampur string dan angka diam-diam, berbeda dengan JavaScript.

## Konversi antar tipe

Panggil tipenya seperti fungsi untuk mengonversi: `int()`, `float()`, `str()`, `bool()`. Beginilah cara mengubah teks yang diketik pengguna menjadi angka.

```python run
teks_umur = "17"
umur = int(teks_umur)
print(umur + 1)
print(float("2.5") * 2)
print(str(99) + " botol")
print(int(7.9))          # int() membuang pecahannya, tidak membulatkan
print(round(7.9))
print(bool(0), bool(""), bool("tidak"), bool(3))
```
```output
18
5.0
99 botol
7
8
False False True True
```

`bool()` memperlihatkan konsep *truthiness* Python: `0`, `0.0`, string kosong, koleksi kosong, dan `None` bernilai salah; hampir semua yang lain bernilai benar. Mengonversi teks yang bukan angka gagal dengan `ValueError`, yang akan kamu pelajari cara menangkapnya di [Error dan exception](#/python/errors).

## Aturan dan gaya penamaan

- Nama memakai huruf, angka, dan `_`, dan tidak boleh diawali angka: `total2` boleh, `2total` tidak.
- Nama membedakan huruf besar dan kecil: `Skor` dan `skor` adalah variabel berbeda.
- Panduan gaya Python (PEP 8) memakai `snake_case` untuk variabel dan fungsi, `HURUF_BESAR` untuk konstanta, dan `CapWords` untuk class.
- Pilih nama yang menjelaskan arti nilainya: `sisa_detik` lebih baik daripada `s`.

Python tidak punya kata kunci `const`. Nama berhuruf besar adalah janji kepada programmer lain bahwa nilainya tidak akan diubah:

```python run
MAKS_PEMAIN = 4
pemain, ronde = 3, 10          # beberapa nama sekaligus
pemain, ronde = ronde, pemain  # tukar nilai tanpa variabel sementara
print(pemain, ronde, MAKS_PEMAIN)
```
```output
10 3 4
```

## Petunjuk tipe (type hints)

Kamu boleh memberi anotasi tipe yang dimaksud pada sebuah variabel. Python sendiri mengabaikannya saat berjalan, tetapi editor dan pemeriksa seperti *mypy* memakainya untuk menemukan kesalahan sebelum program dijalankan.

```python run
nama: str = "Ana"
skor: int = 90
rasio: float = skor / 100
print(nama, skor, rasio)
```
```output
Ana 90 0.9
```

<!-- quiz -->
1. Setelah `a = 5` lalu `a = a * 2`, berapa nilai `a`?
   - [ ] `5`
   - [x] `10`
   - [ ] Error, karena `a` muncul di kedua sisi
   > Sisi kanan dihitung lebih dulu dengan nilai lama (5 × 2), lalu nama `a` diarahkan ke hasilnya.
2. Apa yang dilakukan `int("3.7")`?
   - [ ] Mengembalikan `3`
   - [ ] Mengembalikan `4`
   - [x] Memunculkan `ValueError`
   > `int()` hanya membaca teks yang berbentuk bilangan bulat. Pakai `int(float("3.7"))` untuk mendapat `3`, atau `round(float("3.7"))` untuk mendapat `4`.
3. Nilai mana yang *falsy* di Python?
   - [ ] `"False"`
   - [x] `[]`
   - [ ] `-1`
   > Koleksi kosong, nol, `""`, dan `None` bernilai falsy. `"False"` adalah string yang tidak kosong, jadi bernilai truthy.
4. Apa arti "bertipe dinamis"?
   - [x] Tipe melekat pada nilai dan diperiksa saat program berjalan
   - [ ] Python otomatis mengonversi tipe kapan pun dibutuhkan
   - [ ] Variabel harus dideklarasikan dengan tipe sebelum dipakai
   > Sebuah nama bisa merujuk ke nilai bertipe berbeda dari waktu ke waktu. Python tetap menolak operasi yang tidak valid saat berjalan, hanya saja tidak memeriksanya sebelum dijalankan.
<!-- /quiz -->
