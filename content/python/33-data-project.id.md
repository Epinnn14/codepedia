---
title: Dari data menjadi jawaban
level: data
minutes: 35
summary: Analisis kecil yang lengkap atas penjualan sebuah kedai kopi, dari pertanyaan sampai jawaban: muat, periksa, bersihkan, rangkum, buat grafik, simpulkan. Lalu langkah berikutnya.
---

## Mulai dengan pertanyaan

Analisis dimulai dengan pertanyaan, bukan dengan data. Di sini sebuah kedai kopi kecil ingin tahu: **produk mana yang menghasilkan uang paling banyak, dan pada hari apa dalam seminggu kedai perlu tambahan karyawan?** Setiap langkah di bawah melayani pertanyaan itu.

## Muat dan periksa

Lihat dulu sebelum melakukan apa pun: berapa baris, kolom apa saja, tipe apa, dan apa yang kosong.

```python run
import io
import pandas as pd

csv = """tanggal,produk,jumlah,harga
2026-05-04,kopi,12,8000
2026-05-04,teh,7,5000
2026-05-05,kopi,9,8000
2026-05-05,kue,4,
2026-05-06,kopi,15,8000
2026-05-06,teh,lima,5000
2026-05-07,kue,6,18000
2026-05-08,kopi,20,8000
2026-05-08,teh,11,5000
2026-05-09,kopi,25,8000
2026-05-09,kue,9,18000
2026-05-10,kopi,22,8000
"""
penjualan = pd.read_csv(io.StringIO(csv))
print(penjualan.shape)
print(penjualan.dtypes)
print(penjualan.isna().sum())
```
```output
(12, 4)
tanggal        str
produk         str
jumlah         str
harga      float64
dtype: object
tanggal    0
produk     0
jumlah     0
harga      1
dtype: int64
```

Dua masalah muncul: `jumlah` berupa teks karena satu sel bertuliskan `lima` alih-alih `5`, dan satu kue tidak punya harga.

## Bersihkan

Setiap perbaikan adalah keputusan, jadi tuliskan alasannya. Jumlah yang tidak terbaca dibuang, karena menebak penjualan akan merusak jawabannya. Harga yang kosong bisa diisi dari harga produk yang sudah diketahui, karena harga di kedai ini tetap.

```python run
import io
import pandas as pd

csv = """tanggal,produk,jumlah,harga
2026-05-04,kopi,12,8000
2026-05-04,teh,7,5000
2026-05-05,kopi,9,8000
2026-05-05,kue,4,
2026-05-06,kopi,15,8000
2026-05-06,teh,lima,5000
2026-05-07,kue,6,18000
2026-05-08,kopi,20,8000
2026-05-08,teh,11,5000
2026-05-09,kopi,25,8000
2026-05-09,kue,9,18000
2026-05-10,kopi,22,8000
"""
penjualan = pd.read_csv(io.StringIO(csv))
penjualan["jumlah"] = pd.to_numeric(penjualan["jumlah"], errors="coerce")
penjualan = penjualan.dropna(subset=["jumlah"])
diketahui = penjualan.groupby("produk")["harga"].max()
penjualan["harga"] = penjualan["harga"].fillna(penjualan["produk"].map(diketahui))
penjualan["tanggal"] = pd.to_datetime(penjualan["tanggal"])
penjualan["total"] = penjualan["jumlah"] * penjualan["harga"]
print(len(penjualan), "baris tersisa")
print(penjualan.isna().sum().sum(), "nilai kosong")
```
```output
11 baris tersisa
0 nilai kosong
```

## Rangkum dan buat grafik

Sekarang pertanyaannya bisa dijawab: pendapatan per produk, dan pendapatan per hari dalam seminggu.

```python run
import io
import pandas as pd
import matplotlib.pyplot as plt

csv = """tanggal,produk,jumlah,harga
2026-05-04,kopi,12,8000
2026-05-04,teh,7,5000
2026-05-05,kopi,9,8000
2026-05-05,kue,4,18000
2026-05-07,kue,6,18000
2026-05-08,kopi,20,8000
2026-05-08,teh,11,5000
2026-05-09,kopi,25,8000
2026-05-09,kue,9,18000
2026-05-10,kopi,22,8000
"""
penjualan = pd.read_csv(io.StringIO(csv), parse_dates=["tanggal"])
penjualan["total"] = penjualan["jumlah"] * penjualan["harga"]
per_produk = penjualan.groupby("produk")["total"].sum().sort_values(ascending=False)
print(per_produk)
penjualan["hari"] = penjualan["tanggal"].dt.day_name()
per_hari = penjualan.groupby("hari")["total"].sum().sort_values(ascending=False)
print(per_hari.head(3))

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3))
a.bar(per_produk.index, per_produk.values)
a.set_title("Pendapatan per produk")
b.bar(per_hari.index, per_hari.values, color="#ce422b")
b.set_title("Pendapatan per hari")
b.tick_params(axis="x", rotation=45)
fig.tight_layout()
```
```output
produk
kopi    704000
kue     342000
teh      90000
Name: total, dtype: int64
hari
Saturday    362000
Friday      215000
Sunday      176000
Name: total, dtype: int64
```

## Simpulkan dengan jujur

Jawabannya: kopi menghasilkan uang paling banyak, dan Sabtu (Saturday) jelas hari tersibuk, di atas Jumat dan Minggu. Sama pentingnya adalah apa yang tidak bisa dikatakan data: data ini hanya mencakup satu minggu, jadi satu hari yang ramai bisa saja kebetulan. Kesimpulan yang hati-hati menyebut keduanya: "kopi jelas unggul; Sabtu tampak paling sibuk, periksa lagi setelah ada data sebulan".

Putaran ini (pertanyaan, periksa, bersihkan, rangkum, grafik, simpulkan) adalah pekerjaan harian analisis data, dan paruh pertama dari setiap proyek machine learning.

## Ke mana selanjutnya

Sekarang kamu menguasai Python yang dipakai untuk menulis data science dan machine learning. Langkah berikutnya adalah membuat komputer **belajar** dari data: memprediksi, mengklasifikasi, menemukan pola, dan jaringan saraf di balik AI modern. Itu bidang tersendiri, jadi tempatnya di situs tersendiri, **ml-atlas**, yang tautannya ada di bawah bab ini. Situs itu dimulai dari NumPy yang baru saja kamu pelajari.

<!-- quiz -->
1. Dengan apa sebuah analisis seharusnya dimulai?
   - [ ] Memuat data sebanyak mungkin
   - [x] Pertanyaan yang jelas
   - [ ] Grafik
   > Pertanyaan menentukan data, pembersihan, dan ringkasan apa yang kamu butuhkan.
2. Sebuah sel jumlah bertuliskan `lima`. Mengapa baris itu dibuang alih-alih diisi rata-rata?
   - [ ] Rata-rata selalu salah
   - [x] Mengarang penjualan akan merusak jawaban tentang penjualan
   - [ ] pandas tidak bisa mengisi teks
   > Mengisi wajar jika kamu tahu nilai sebenarnya (seperti harga tetap); menebak hal yang justru diukur tidak wajar.
3. Mengapa kesimpulannya menyebut bahwa data hanya mencakup satu minggu?
   - [ ] Supaya laporannya lebih panjang
   - [x] Periode singkat bisa membuat pola tampak lebih kuat daripada sebenarnya
   - [ ] Karena pandas mewajibkannya
   > Menyebut apa yang tidak bisa ditunjukkan data adalah bagian dari jawaban yang jujur.
4. Langkah mana di bab ini yang juga merupakan paruh pertama setiap proyek machine learning?
   - [x] Memeriksa dan membersihkan data
   - [ ] Memilih warna grafik
   - [ ] Mencetak hasil
   > Model belajar dari data apa pun yang diberikan, jadi data yang rusak menghasilkan model yang rusak.
<!-- /quiz -->
