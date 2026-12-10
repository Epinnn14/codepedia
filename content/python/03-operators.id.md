---
title: Operator dan ekspresi
level: beginner
minutes: 20
summary: Aritmetika, dua jenis pembagian, perbandingan yang bisa dirangkai, and/or/not dengan short-circuit, keanggotaan dengan in, dan mengapa 0.1 + 0.2 tidak persis 0.3.
---

## Aritmetika

*Ekspresi* adalah apa pun yang bisa dihitung Python menjadi sebuah nilai: `2 + 3`, `harga * 1.11`, `len(nama) > 3`. Operator aritmetikanya:

| Operator | Arti | `7 ? 2` menghasilkan |
|---|---|---|
| `+` `-` `*` | tambah, kurang, kali | `9`, `5`, `14` |
| `/` | pembagian biasa, selalu float | `3.5` |
| `//` | pembagian lantai, dibulatkan ke bawah | `3` |
| `%` | sisa bagi (modulo) | `1` |
| `**` | pangkat | `49` |

```python run
print(7 / 2, 7 // 2, 7 % 2, 7 ** 2)
print(6 / 3)            # / selalu menghasilkan float, walau habis dibagi
print(-7 // 2, -7 % 2)  # // membulatkan ke arah minus tak hingga
menit = 135
print(menit // 60, "jam", menit % 60, "menit")
```
```output
3.5 3 1 49
2.0
-4 1
2 jam 15 menit
```

`//` dan `%` selalu berpasangan: untuk bilangan apa pun, `a == (a // b) * b + a % b`. Karena itu `-7 // 2` hasilnya `-4` (bukan `-3`) dan sisanya `1`. Baris terakhir menunjukkan pemakaian sehari-hari: memecah menit menjadi jam dan menit.

## Urutan operasi

Python mengikuti urutan matematika yang biasa: `**` dulu, lalu `*`, `/`, `//`, `%`, lalu `+` dan `-`. Operator setingkat dikerjakan dari kiri ke kanan, kecuali `**` yang dari kanan ke kiri. Kalau ragu, tambahkan tanda kurung: gratis dan membuat maksudnya jelas.

```python run
print(2 + 3 * 4)
print((2 + 3) * 4)
print(2 ** 3 ** 2)    # 2 ** (3 ** 2) = 2 ** 9
print(-2 ** 2)        # -(2 ** 2): pangkat lebih kuat daripada tanda minus
```
```output
14
20
512
-4
```

## Mengubah nilai variabel

`x += 5` adalah singkatan `x = x + 5`. Setiap operator aritmetika punya bentuk ini: `-=`, `*=`, `/=`, `//=`, `%=`, `**=`. Python tidak punya `++` atau `--`.

```python run
skor = 10
skor += 5
skor *= 2
skor -= 1
print(skor)
```
```output
29
```

## Perbandingan

Perbandingan menghasilkan `bool`: `==` (sama), `!=` (tidak sama), `<`, `<=`, `>`, `>=`. Python membolehkan perbandingan dirangkai seperti menulisnya di matematika.

```python run
umur = 16
print(umur >= 13, umur == 18, umur != 18)
print(13 <= umur < 20)      # sama dengan 13 <= umur and umur < 20
print("apel" < "pisang")    # string dibandingkan huruf demi huruf
print(1 == 1.0)
```
```output
True False True
True
True
True
```

## and, or, not

`and` bernilai benar hanya jika kedua sisinya benar; `or` jika minimal satu benar; `not` membalik nilai. `and` dan `or` melakukan **short-circuit**: berhenti begitu jawabannya sudah pasti, dan mengembalikan salah satu operannya, bukan sekadar `True` atau `False`.

```python run
sudah_masuk = True
admin = False
print(sudah_masuk and admin, sudah_masuk or admin, not admin)

nama = ""
print(nama or "tamu")      # or mengembalikan nilai truthy pertama
barang = []
print(len(barang) > 0 and barang[0])  # barang[0] tidak dijalankan, jadi tidak error
```
```output
False True True
tamu
False
```

`nama or "tamu"` adalah idiom umum untuk nilai bawaan. Baris terakhir menunjukkan pentingnya short-circuit: sisi kanan akan gagal pada list kosong, tetapi ia tidak pernah dihitung.

## Keanggotaan dan identitas

`in` menanyakan apakah sebuah nilai ada di dalam string atau koleksi. `is` menanyakan apakah dua nama merujuk ke *objek yang sama*; pakai hanya untuk `None`, dan pakai `==` untuk membandingkan nilai.

```python run
print("py" in "python", "z" not in "python")
print(3 in [1, 2, 3])
hasil = None
print(hasil is None)
```
```output
True True
True
True
```

## Float itu perkiraan

Float disimpan dalam biner dengan sekitar 15 sampai 17 digit bermakna, sehingga banyak pecahan desimal tidak bisa disimpan persis. Ini berlaku di semua bahasa yang memakai floating point IEEE 754, bukan bug Python.

```python run
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
import math
print(math.isclose(0.1 + 0.2, 0.3))
print(round(0.1 + 0.2, 2))
```
```output
0.30000000000000004
False
True
0.3
```

Bandingkan float dengan `math.isclose`, dan untuk uang pakai bilangan bulat dalam satuan terkecil (sen, rupiah) atau modul `decimal`.

<!-- quiz -->
1. Berapa `17 // 5` dan `17 % 5`?
   - [ ] `3.4` dan `2`
   - [x] `3` dan `2`
   - [ ] `3` dan `0.4`
   > `//` adalah pembagian lantai (berapa kali lima muat utuh) dan `%` adalah sisanya: 17 = 3 × 5 + 2.
2. Apa yang dicetak `print("" or "N/A")`?
   - [ ] `True`
   - [ ] baris kosong
   - [x] `N/A`
   > `or` mengembalikan operan truthy pertama. String kosong bernilai falsy, jadi hasilnya `"N/A"`.
3. Mengapa sebaiknya menulis `x is None` tetapi `x == 5`?
   - [ ] Keduanya sama; hanya soal gaya
   - [x] `is` memeriksa objek yang sama, cocok untuk objek `None` yang cuma satu, tetapi tidak untuk membandingkan angka atau string
   - [ ] `==` tidak bisa membandingkan dengan `None`
   > `==` membandingkan nilai. Objek `None` hanya ada satu, jadi identitas adalah pemeriksaan yang tepat untuknya.
4. `0.1 + 0.2 == 0.3` bernilai `False`. Bagaimana cara yang benar membandingkannya?
   - [ ] Ubah kedua sisi menjadi `int`
   - [x] `math.isclose(0.1 + 0.2, 0.3)`
   - [ ] Pakai `is` sebagai ganti `==`
   > Floating point biner tidak bisa menyimpan 0.1 dengan persis, jadi muncul galat kecil. Bandingkan float dengan toleransi.
<!-- /quiz -->
