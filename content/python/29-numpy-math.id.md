---
title: Berhitung dengan NumPy
level: data
minutes: 30
summary: Aritmetika pada seluruh array sekaligus, jumlah dan rata-rata menurut axis, broadcasting array dengan shape berbeda, perkalian matriks, dan angka acak yang bisa diulang.
---

## Aritmetika seluruh array

Aritmetika antara dua array dengan shape yang sama bekerja per elemen, begitu juga fungsi matematika NumPy (`np.sqrt`, `np.exp`, `np.log`, `np.round`). Ini disebut kode **vektor**: satu baris untuk seluruh array, tanpa loop.

```python run
import numpy as np

jumlah = np.array([2, 1, 5])
harga = np.array([12_500, 30_000, 4_000])
total = jumlah * harga
print(total)
print(total.sum())
print(np.round(np.sqrt([2, 9, 10]), 2))
```
```output
[25000 30000 20000]
75000
[1.41 3.   3.16]
```

## Merangkum menurut axis

`sum`, `mean`, `min`, `max`, dan `std` meringkas array menjadi lebih sedikit angka. Pada array 2-D, `axis=0` bergerak ke bawah melewati baris dan memberi satu hasil per **kolom**; `axis=1` bergerak ke samping dan memberi satu hasil per **baris**. Tanpa axis kamu mendapat satu angka untuk semuanya.

```python run
import numpy as np

# baris: siswa, kolom: tiga tes
nilai = np.array([[80, 92, 75],
                  [68, 85, 90],
                  [95, 70, 88]])
print(nilai.mean())           # semuanya
print(nilai.mean(axis=0))     # per tes (kolom)
print(nilai.mean(axis=1))     # per siswa (baris)
print(nilai.argmax(axis=1))   # tes terbaik setiap siswa
```
```output
82.55555555555556
[81.         82.33333333 84.33333333]
[82.33333333 81.         84.33333333]
[1 2 0]
```

Cara mengingatnya: axis yang kamu sebut adalah axis yang hilang. `axis=0` menghilangkan baris, jadi tersisa satu nilai per kolom.

## Broadcasting

Jika shape-nya berbeda, NumPy merentangkan array yang lebih kecil agar pas, asalkan shape-nya cocok. Disejajarkan dari kanan, setiap pasangan ukuran harus sama atau salah satunya bernilai 1. Satu angka tunggal cocok dengan apa saja.

```python run
import numpy as np

nilai = np.array([[80, 92, 75],
                  [68, 85, 90]])
print(nilai + 5)                         # sebuah angka: ditambahkan ke semua
bonus = np.array([0, 10, -5])            # shape (3,): satu per kolom
print(nilai + bonus)
rata_kolom = nilai.mean(axis=0)
print(np.round(nilai - rata_kolom, 1))   # pusatkan setiap kolom
```
```output
[[85 97 80]
 [73 90 95]]
[[ 80 102  70]
 [ 68  95  85]]
[[ 6.   3.5 -7.5]
 [-6.  -3.5  7.5]]
```

<!-- diagram: broadcasting -->

Memusatkan atau menskalakan setiap kolom, seperti di baris terakhir, persis yang dilakukan saat menyiapkan data untuk machine learning. Jika shape-nya tidak cocok, kamu mendapat error yang jelas seperti `operands could not be broadcast together with shapes (2,3) (2,)`.

## Perkalian matriks

`*` mengalikan per elemen. **Perkalian matriks**, yang menggabungkan baris dengan kolom, ditulis `@`. Begitulah model linear menghitung semua prediksinya sekaligus: setiap baris fitur dikalikan dengan bobot.

```python run
import numpy as np

X = np.array([[1.0, 2.0],
              [3.0, 4.0],
              [5.0, 6.0]])      # 3 contoh, 2 fitur
w = np.array([0.5, -1.0])       # satu bobot per fitur
print(X @ w)                    # satu prediksi per contoh
print(X.T @ X)                  # (2, 3) @ (3, 2) menghasilkan (2, 2)
```
```output
[-1.5 -2.5 -3.5]
[[35. 44.]
 [44. 56.]]
```

Untuk `A @ B`, banyak kolom `A` harus sama dengan banyak baris `B`.

## Angka acak yang bisa diulang

`np.random.default_rng(seed)` membuat generator acak. Seed yang sama memberi angka yang sama setiap kali, sehingga eksperimen bisa diulang: kebiasaan yang layak dimiliki sejak hari pertama.

```python run
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=5))         # lima dadu
tinggi = rng.normal(165, 7, size=1000)    # rata-rata 165, sebaran 7
print(round(tinggi.mean(), 1), round(tinggi.std(), 1))
print(rng.choice(["merah", "hijau", "biru"], size=3))
```
```output
[1 5 4 3 3]
164.8 6.9
['biru' 'hijau' 'hijau']
```

<!-- quiz -->
1. Untuk `nilai` ber-shape `(3, 4)`, apa shape `nilai.sum(axis=0)`?
   - [ ] `(3,)`
   - [x] `(4,)`
   - [ ] `(3, 4)`
   > Axis yang disebut akan hilang: menjumlahkan 3 baris menyisakan satu nilai per kolom.
2. Bisakah kamu menjumlahkan array ber-shape `(2, 3)` dan `(3,)`?
   - [x] Bisa, array `(3,)` ditambahkan ke setiap baris
   - [ ] Tidak, shape-nya harus identik
   - [ ] Hanya jika keduanya di-reshape dulu
   > Dari kanan, 3 cocok dengan 3, dan dimensi yang tidak ada dianggap 1, jadi bisa di-broadcast.
3. Apa yang dihitung `X @ w` untuk `X` ber-shape `(100, 3)` dan `w` ber-shape `(3,)`?
   - [ ] 300 perkalian per elemen
   - [x] 100 angka, satu jumlah berbobot per baris
   - [ ] Error
   > Perkalian matriks menggabungkan setiap baris `X` dengan `w`: satu jumlah berbobot per contoh.
4. Mengapa memberi seed ke `default_rng`?
   - [ ] Supaya angkanya lebih acak
   - [x] Seed yang sama memberi angka yang sama, sehingga hasilnya bisa diulang
   - [ ] Karena wajib
   > Keacakan yang bisa diulang membuatmu dan orang lain mendapat hasil yang persis sama lagi.
<!-- /quiz -->
