---
title: List, array, dan tuple
level: intermediate
minutes: 30
summary: List yang bisa bertambah dan berkurang, indeks dan slicing, pengurutan, list comprehension, tuple untuk rekaman tetap, dan berapa lama operasi umum berjalan.
---

## List

List menyimpan item secara berurutan. List bisa bertambah dan berkurang, dan itemnya boleh bertipe apa saja. List Python adalah *array dinamis*: item-itemnya bersebelahan di memori, sehingga membaca `item[i]` langsung didapat, sepanjang apa pun list-nya.

<!-- diagram: list-index -->

```python run
nilai = [72, 88, 95]
print(nilai, len(nilai))
print(nilai[0], nilai[-1])
nilai.append(64)            # tambah di akhir
nilai.insert(0, 100)        # tambah di posisi tertentu
print(nilai)
nilai[1] = 73               # list bisa diubah: ganti item di tempat
print(nilai)
```
```output
[72, 88, 95] 3
72 95
[100, 72, 88, 95, 64]
[100, 73, 88, 95, 64]
```

Indeks dan slicing bekerja persis seperti pada string (lihat [String dan teks](#/python/strings)), tetapi berbeda dengan string, list bisa diubah.

## Menghapus item

```python run
tugas = ["mencuci", "memasak", "belajar", "tidur", "memasak"]
tugas.remove("memasak")      # item pertama yang sama dengan "memasak"
print(tugas)
terakhir = tugas.pop()       # hapus dan kembalikan item terakhir
pertama = tugas.pop(0)       # hapus dan kembalikan item di indeks 0
print(terakhir, pertama, tugas)
del tugas[0]
print(tugas, "belajar" in tugas)
```
```output
['mencuci', 'belajar', 'tidur', 'memasak']
memasak mencuci ['belajar', 'tidur']
['tidur'] False
```

## Mengurutkan dan fungsi bantu lain

`sorted()` mengembalikan list baru yang terurut; method `.sort()` mengurutkan list di tempat dan mengembalikan `None`. Keduanya menerima `key=` (diurutkan berdasarkan apa) dan `reverse=True`.

```python run
nama = ["dewi", "Bagus", "andi", "Citra"]
print(sorted(nama))
print(sorted(nama, key=str.lower))
print(sorted(nama, key=len, reverse=True))
angka = [5, 3, 8, 1]
angka.sort()
print(angka, sum(angka), min(angka), max(angka))
print(angka.index(8), angka.count(3), list(reversed(angka)))
```
```output
['Bagus', 'Citra', 'andi', 'dewi']
['andi', 'Bagus', 'Citra', 'dewi']
['Bagus', 'Citra', 'dewi', 'andi']
[1, 3, 5, 8] 17 1 8
3 1 [8, 5, 3, 1]
```

Huruf besar diurutkan sebelum huruf kecil karena string dibandingkan menurut nomor Unicode; `key=str.lower` mengurutkan seperti kamus. Pengurutan Python bersifat *stabil*: item yang dianggap sama tetap pada urutan aslinya (`Bagus` dan `Citra` sama-sama lima huruf).

## List comprehension

*Comprehension* membuat list baru dari urutan lain dalam satu ekspresi: `[ekspresi for item in urutan if kondisi]`. Ini menggantikan pola umum "list kosong, loop, append".

```python run
harga = [12_000, 45_000, 8_000, 30_000]
dengan_pajak = [round(h * 1.11) for h in harga]
murah = [h for h in harga if h < 20_000]
tabel = [[b * k for k in range(1, 4)] for b in range(1, 4)]
print(dengan_pajak)
print(murah)
print(tabel)
```
```output
[13320, 49950, 8880, 33300]
[12000, 8000]
[[1, 2, 3], [2, 4, 6], [3, 6, 9]]
```

Buat comprehension tetap pendek. Jika logikanya butuh beberapa baris, loop biasa lebih mudah dibaca.

## Tuple

Tuple seperti list yang tidak bisa diubah: `(lintang, bujur)`, `(tahun, bulan, hari)`. Pakai tuple untuk rekaman kecil yang tetap, di mana setiap posisi punya arti, dan list untuk kumpulan item yang sejenis. Karena immutable, tuple bisa menjadi kunci dictionary.

```python run
jakarta = (-6.2, 106.8)
lintang, bujur = jakarta      # unpacking
print(f"lintang {lintang}, bujur {bujur}")
titik = 3, 4                  # tanda kurung boleh tidak ditulis
print(type(titik), titik)
tunggal = (42,)               # satu item butuh koma di belakang
print(tunggal, len(tunggal))
jakarta[0] = 0
```
```output
lintang -6.2, bujur 106.8
<class 'tuple'> (3, 4)
(42,) 1
Traceback (most recent call last):
  File "main.py", line 8, in <module>
    jakarta[0] = 0
    ~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment
```

Unpacking juga bisa memakai bintang untuk mengumpulkan "sisanya": `pertama, *sisa = [1, 2, 3]` menghasilkan `pertama = 1` dan `sisa = [2, 3]`.

## Seberapa cepat?

| Operasi | Biaya | Alasannya |
|---|---|---|
| `xs[i]`, `xs[i] = v` | konstan | item disimpan bersebelahan |
| `xs.append(v)`, `xs.pop()` | rata-rata konstan | di ujungnya masih ada ruang |
| `xs.insert(0, v)`, `xs.pop(0)` | bertambah sesuai panjang | setiap item sesudahnya bergeser satu tempat |
| `v in xs` | bertambah sesuai panjang | Python memeriksa item satu per satu |

Jika kamu sering memeriksa `in` pada banyak item, pakai set; jika kamu menambah dan menghapus di kedua ujung, pakai `collections.deque`. Keduanya muncul di pelajaran berikutnya.

<!-- quiz -->
1. Dengan `xs = [10, 20, 30, 40]`, apa hasil `xs[1:3]`?
   - [x] `[20, 30]`
   - [ ] `[10, 20, 30]`
   - [ ] `[20, 30, 40]`
   > Slice mengambil indeks 1 dan 2; indeks stop 3 tidak ikut.
2. Apa isi `xs` setelah `xs = xs.sort()`?
   - [ ] List yang terurut
   - [x] `None`
   - [ ] List aslinya
   > `.sort()` mengurutkan di tempat dan mengembalikan `None`. Tulis `xs.sort()` saja, atau `xs = sorted(xs)`.
3. Comprehension mana yang menghasilkan kuadrat dari bilangan genap di bawah 10?
   - [ ] `[x for x in range(10) if x ** 2 % 2 == 0]`
   - [x] `[x ** 2 for x in range(10) if x % 2 == 0]`
   - [ ] `[x ** 2 if x % 2 == 0 for x in range(10)]`
   > Ekspresinya di depan dan saringannya di belakang: `[ekspresi for item in urutan if kondisi]`.
4. Mengapa memilih tuple daripada list untuk `(tahun, bulan, hari)`?
   - [ ] Tuple selalu lebih cepat untuk semua operasi
   - [x] Itu rekaman tetap yang tidak seharusnya berubah, dan bisa dipakai sebagai kunci dictionary
   - [ ] List tidak bisa menyimpan angka yang ukurannya berbeda
   > Sifat immutable menunjukkan maksudnya dan membuat nilainya bisa di-hash.
<!-- /quiz -->
