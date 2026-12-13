---
title: Membersihkan dan merangkum data
level: data
minutes: 35
summary: Menemukan dan menangani nilai kosong, memperbaiki tipe kolom, mengelompokkan dan merangkum, menghitung kategori, dan menggabungkan dua tabel.
---

## Nilai kosong

Data nyata punya celah. pandas menandai nilai kosong sebagai `NaN` (not a number). `isna()` menemukannya, `dropna()` menghapus baris yang memilikinya, dan `fillna()` menggantinya. Mana yang tepat bergantung pada datanya: harga yang kosong mungkin bisa diisi median, tetapi ID pelanggan yang kosong sebaiknya tidak ditebak sama sekali.

```python run
import io
import pandas as pd

df = pd.read_csv(io.StringIO("""nama,umur,kota
Ana,31,Jakarta
Budi,,Bandung
Cici,25,
Dedi,40,Medan
"""))
print(df.isna().sum())
print(df.dropna())
df["umur"] = df["umur"].fillna(df["umur"].median())
df["kota"] = df["kota"].fillna("tidak diketahui")
print(df)
```
```output
nama    0
umur    1
kota    1
dtype: int64
   nama  umur     kota
0   Ana  31.0  Jakarta
3  Dedi  40.0    Medan
   nama  umur             kota
0   Ana  31.0          Jakarta
1  Budi  31.0          Bandung
2  Cici  25.0  tidak diketahui
3  Dedi  40.0            Medan
```

## Memperbaiki tipe

Kolom yang seharusnya berisi angka kadang datang sebagai teks, misalnya karena satu sel bertuliskan `tutup` atau memakai pemisah ribuan. `pd.to_numeric(..., errors="coerce")` mengubah apa pun yang tidak terbaca menjadi `NaN`, sehingga kamu bisa melihat dan menangani sel bermasalah itu. Tanggal dibaca dengan `pd.to_datetime`.

```python run
import io
import pandas as pd

df = pd.read_csv(io.StringIO("""hari,pengunjung
2026-03-01,120
2026-03-02,tutup
2026-03-03,98
"""))
print(df.dtypes)
df["pengunjung"] = pd.to_numeric(df["pengunjung"], errors="coerce")
df["hari"] = pd.to_datetime(df["hari"])
print(df.dtypes)
print(df["pengunjung"].mean())
print(df["hari"].dt.day_name().tolist())
```
```output
hari          str
pengunjung    str
dtype: object
hari          datetime64[us]
pengunjung           float64
dtype: object
109.0
['Sunday', 'Monday', 'Tuesday']
```

`day_name()` memberi nama hari dalam bahasa Inggris, dan itu tidak masalah untuk analisis.

## Mengelompokkan dan merangkum

`groupby` memisahkan baris menjadi grup menurut nilai sebuah kolom, menerapkan perhitungan ke setiap grup, lalu menggabungkan hasilnya: pola split-apply-combine. `agg` menghitung beberapa statistik sekaligus.

```python run
import io
import pandas as pd

penjualan = pd.read_csv(io.StringIO("""wilayah,produk,jumlah,harga
utara,teh,2,5000
selatan,kopi,1,8000
utara,kopi,3,8000
selatan,teh,5,5000
utara,kue,1,18000
"""))
penjualan["total"] = penjualan["jumlah"] * penjualan["harga"]
print(penjualan.groupby("wilayah")["total"].sum())
print(penjualan.groupby("produk").agg(unit=("jumlah", "sum"), pesanan=("jumlah", "count")))
```
```output
wilayah
selatan    33000
utara      52000
Name: total, dtype: int64
        unit  pesanan
produk               
kopi       4        2
kue        1        1
teh        7        2
```

<!-- diagram: groupby -->

## Menghitung kategori

`value_counts` menghitung seberapa sering setiap nilai muncul di sebuah kolom, diurutkan dari yang terbanyak. Dengan `normalize=True` kamu mendapat proporsi, bukan jumlah.

```python run
import pandas as pd

jawaban = pd.Series(["ya", "tidak", "ya", "ya", "mungkin", "tidak", "ya"])
print(jawaban.value_counts())
print(jawaban.value_counts(normalize=True).round(2))
```
```output
ya         4
tidak      2
mungkin    1
Name: count, dtype: int64
ya         0.57
tidak      0.29
mungkin    0.14
Name: proportion, dtype: float64
```

## Menggabungkan tabel

Data sering tersimpan di lebih dari satu tabel: pesanan di satu tabel, pelanggan di tabel lain. `merge` menggabungkannya lewat kolom yang sama, seperti join di SQL. `how="left"` mempertahankan setiap baris tabel kiri meskipun tidak ada pasangannya.

```python run
import pandas as pd

pesanan = pd.DataFrame({"pesanan": [1, 2, 3, 4], "pelanggan": ["c1", "c2", "c1", "c9"], "total": [50, 20, 35, 10]})
pelanggan = pd.DataFrame({"pelanggan": ["c1", "c2"], "nama": ["Ana", "Budi"]})
gabung = pesanan.merge(pelanggan, on="pelanggan", how="left")
print(gabung)
print(gabung.groupby("nama")["total"].sum())
```
```output
   pesanan pelanggan  total  nama
0        1        c1     50   Ana
1        2        c2     20  Budi
2        3        c1     35   Ana
3        4        c9     10   NaN
nama
Ana     85
Budi    20
Name: total, dtype: int64
```

Pesanan `4` tidak punya pelanggan di tabel kedua, jadi namanya `NaN`, dan `groupby` melewatkannya. Memeriksa celah seperti ini setelah join adalah bagian dari pekerjaan.

<!-- quiz -->
1. Apa yang ditampilkan `df.isna().sum()`?
   - [ ] Jumlah setiap kolom
   - [x] Berapa banyak nilai yang kosong di setiap kolom
   - [ ] Baris-baris tanpa nilai kosong
   > `isna()` memberi True untuk setiap sel kosong, dan menjumlahkannya menghitung True per kolom.
2. Mengapa memakai `pd.to_numeric(kolom, errors="coerce")`?
   - [ ] Untuk membulatkan angka
   - [x] Untuk mengubah kolom menjadi angka, dengan sel yang tak terbaca menjadi NaN
   - [ ] Untuk menghapus kolom
   > Coerce memperlihatkan sel bermasalah sebagai NaN alih-alih gagal di sel pertama.
3. Apa yang dikembalikan `df.groupby("wilayah")["total"].sum()`?
   - [ ] Total semua baris
   - [x] Satu total per wilayah
   - [ ] Baris yang diurutkan menurut wilayah
   > Baris dipisah menurut wilayah dan total setiap grup dijumlahkan.
4. Pada `kiri.merge(kanan, on="id", how="left")`, apa yang terjadi pada baris kiri tanpa pasangan?
   - [ ] Dibuang
   - [x] Dipertahankan, dengan NaN di kolom dari tabel kanan
   - [ ] Menyebabkan error
   > Left join mempertahankan setiap baris tabel kiri.
<!-- /quiz -->
