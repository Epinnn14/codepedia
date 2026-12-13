---
title: pandas: tabel data
level: data
minutes: 35
summary: Series dan DataFrame, membaca CSV, memilih kolom dan baris dengan loc dan iloc, menyaring dengan kondisi, mengurutkan, dan menambah kolom hasil perhitungan.
---

## Series dan DataFrame

pandas menambahkan tabel berlabel ke Python. **Series** adalah satu kolom nilai dengan label untuk setiap baris (**index**). **DataFrame** adalah tabel: beberapa Series yang berbagi index yang sama, satu per kolom. Di baliknya, setiap kolom adalah array NumPy.

```python run
import pandas as pd

suhu = pd.Series([31, 24, 33], index=["Jakarta", "Bandung", "Surabaya"])
print(suhu)
print(suhu["Bandung"])

kota = pd.DataFrame({
    "kota": ["Jakarta", "Bandung", "Surabaya"],
    "suhu": [31, 24, 33],
    "hujan_mm": [180, 210, 95],
})
print(kota)
print(kota.shape)
```
```output
Jakarta     31
Bandung     24
Surabaya    33
dtype: int64
24
       kota  suhu  hujan_mm
0   Jakarta    31       180
1   Bandung    24       210
2  Surabaya    33        95
(3, 3)
```

## Membaca CSV

Data nyata biasanya datang sebagai file. `pd.read_csv` membacanya menjadi DataFrame sambil menebak tipe setiap kolom. Di sini teks CSV-nya ada di dalam program; dengan file sungguhan kamu cukup memberikan nama filenya.

```python run
import io
import pandas as pd

csv = """tanggal,produk,jumlah,harga
2026-01-03,teh,2,5000
2026-01-03,kopi,1,8000
2026-01-04,teh,3,5000
2026-01-05,kue,1,18000
2026-01-05,kopi,2,8000
"""
penjualan = pd.read_csv(io.StringIO(csv))
print(penjualan.head(3))
print(penjualan.dtypes)
print(len(penjualan), "baris")
```
```output
      tanggal produk  jumlah  harga
0  2026-01-03    teh       2   5000
1  2026-01-03   kopi       1   8000
2  2026-01-04    teh       3   5000
tanggal      str
produk       str
jumlah     int64
harga      int64
dtype: object
5 baris
```

`head()` menampilkan baris-baris pertama, `dtypes` tipe setiap kolom, dan `describe()` ringkasan statistik singkat. Lihat ketiganya sebelum memercayai data baru.

## Memilih kolom dan baris

Satu nama kolom di dalam kurung siku menghasilkan Series; list nama menghasilkan DataFrame yang lebih kecil. Untuk baris, `loc` memilih berdasarkan **label** dan `iloc` berdasarkan **posisi**.

```python run
import pandas as pd

kota = pd.DataFrame({
    "kota": ["Jakarta", "Bandung", "Surabaya", "Medan"],
    "suhu": [31, 24, 33, 30],
    "hujan_mm": [180, 210, 95, 160],
}).set_index("kota")
print(kota["suhu"])
print(kota[["suhu", "hujan_mm"]].iloc[:2])
print(kota.loc["Medan"])
print(kota.loc["Bandung", "hujan_mm"])
```
```output
kota
Jakarta     31
Bandung     24
Surabaya    33
Medan       30
Name: suhu, dtype: int64
         suhu  hujan_mm
kota                   
Jakarta    31       180
Bandung    24       210
suhu         30
hujan_mm    160
Name: Medan, dtype: int64
210
```

`set_index("kota")` menjadikan nama kota sebagai label baris, sehingga `loc["Medan"]` bisa menemukan baris berdasarkan namanya.

## Menyaring dengan kondisi

Menyaring bekerja seperti mask boolean NumPy: kondisi pada sebuah kolom menghasilkan satu `True` atau `False` per baris, dan mengindeks dengannya menyisakan baris yang cocok.

```python run
import pandas as pd

kota = pd.DataFrame({
    "kota": ["Jakarta", "Bandung", "Surabaya", "Medan"],
    "suhu": [31, 24, 33, 30],
    "hujan_mm": [180, 210, 95, 160],
})
print(kota[kota["suhu"] >= 30])
print(kota[(kota["suhu"] > 25) & (kota["hujan_mm"] > 150)]["kota"].tolist())
print(kota.query("hujan_mm < 200 and suhu > 30"))
```
```output
       kota  suhu  hujan_mm
0   Jakarta    31       180
2  Surabaya    33        95
3     Medan    30       160
['Jakarta', 'Medan']
       kota  suhu  hujan_mm
0   Jakarta    31       180
2  Surabaya    33        95
```

`query` membuatmu bisa menulis kondisi sebagai teks, lebih mudah dibaca untuk kondisi yang panjang.

## Mengurutkan dan kolom baru

`sort_values` mengurutkan baris berdasarkan satu kolom atau lebih. Menetapkan nilai ke nama kolom baru menambah kolom, dihitung untuk semua baris sekaligus.

```python run
import io
import pandas as pd

penjualan = pd.read_csv(io.StringIO("""produk,jumlah,harga
teh,2,5000
kopi,1,8000
kue,1,18000
kopi,2,8000
"""))
penjualan["total"] = penjualan["jumlah"] * penjualan["harga"]
penjualan["besar"] = penjualan["total"] >= 15000
print(penjualan.sort_values("total", ascending=False))
print(penjualan["total"].sum())
```
```output
  produk  jumlah  harga  total  besar
2    kue       1  18000  18000   True
3   kopi       2   8000  16000   True
0    teh       2   5000  10000  False
1   kopi       1   8000   8000  False
52000
```

<!-- quiz -->
1. Apa beda `loc` dan `iloc`?
   - [ ] `loc` lebih cepat
   - [x] `loc` memilih berdasarkan label, `iloc` berdasarkan posisi
   - [ ] `iloc` hanya bekerja pada kolom
   > `loc["Medan"]` mencari baris berlabel Medan; `iloc[0]` mengambil baris pertama apa pun labelnya.
2. Apa yang dikembalikan `df[["a", "b"]]`?
   - [ ] Sebuah Series
   - [x] DataFrame dengan kolom a dan b
   - [ ] Baris bernama a dan b
   > List nama kolom menghasilkan DataFrame; satu nama menghasilkan Series.
3. Bagaimana menyisakan baris yang memenuhi `x > 1` sekaligus `y < 5`?
   - [x] `df[(df["x"] > 1) & (df["y"] < 5)]`
   - [ ] `df[df["x"] > 1 and df["y"] < 5]`
   - [ ] `df.loc[1:5]`
   > Seperti NumPy, kondisi digabung dengan `&` dan masing-masing perlu kurung.
4. Apa yang dilakukan `df["total"] = df["jumlah"] * df["harga"]`?
   - [ ] Menelusuri baris satu per satu di Python
   - [x] Menambah kolom yang dihitung untuk semua baris sekaligus
   - [ ] Mengubah kolom jumlah
   > Aritmetika kolom bersifat vektor, dan menetapkan nilai ke nama baru menambah kolom.
<!-- /quiz -->
