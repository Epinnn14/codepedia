---
title: Ujian: Dari data menjadi jawaban
---

<!-- quiz -->
1. Apa yang datang pertama dalam sebuah analisis?
   - [x] Pertanyaan yang harus dijawab data
   - [ ] Model machine learning
   - [ ] Grafik
   > Pertanyaan menentukan apa yang dimuat, bagaimana membersihkannya, dan apa yang dirangkum.
2. Kapan mengisi nilai kosong masuk akal?
   - [x] Ketika nilai sebenarnya diketahui dari tempat lain, misalnya harga tetap
   - [ ] Selalu, dengan 0
   - [ ] Tidak pernah
   > Mengisi wajar jika kamu tahu nilainya; menebak hal yang justru diukur akan merusak jawabannya.
3. Data satu minggu menunjukkan Sabtu sebagai hari tersibuk. Apa kesimpulan yang jujur?
   - [x] Sabtu tampak paling sibuk; periksa lagi dengan lebih banyak minggu
   - [ ] Sabtu selalu paling sibuk
   - [ ] Datanya tidak berguna
   > Periode singkat bisa membuat kebetulan tampak seperti pola; katakan apa yang ditunjukkan data dan apa yang tidak.
4. Apa yang ditambahkan ml-atlas, langkah setelah track ini?
   - [x] Membuat komputer belajar pola dari data: machine learning, deep learning, dan AI
   - [ ] Lebih banyak sintaks Python
   - [ ] Desain web
   > Situs itu dibangun di atas NumPy dan kebiasaan data dari track ini, dan mengajarkan model yang belajar dari data.
<!-- /quiz -->

<!-- task -->
## Bersihkan, lalu jumlahkan

Inputnya adalah CSV dengan header `product,qty`. Sebagian jumlah bukan angka. Ubah `qty` menjadi angka dengan `pd.to_numeric(..., errors="coerce")`, buang baris yang tidak terbaca, lalu cetak `rows kept N of M`. Kemudian cetak total jumlah per produk, satu baris per produk sebagai `product total`, urut abjad, dengan bilangan bulat.

```python starter
import sys
import pandas as pd

df = pd.read_csv(sys.stdin)
# tulis kodemu di sini
```

```python solution
import sys
import pandas as pd

df = pd.read_csv(sys.stdin)
total_rows = len(df)
df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
df = df.dropna(subset=["qty"])
print(f"rows kept {len(df)} of {total_rows}")
for product, qty in df.groupby("product")["qty"].sum().items():
    print(product, int(qty))
```

```tests
in:
product,qty
coffee,12
tea,7
coffee,five
cake,4
tea,11
out:
rows kept 4 of 5
cake 4
coffee 12
tea 18
---
in:
product,qty
x,?
y,2
out:
rows kept 1 of 2
y 2
---
in:
product,qty
b,1
a,2
b,3
out:
rows kept 3 of 3
a 2
b 4
```

<!-- explain -->
**Teori.** Coerce mengubah teks yang tak terbaca menjadi NaN, dan `dropna(subset=["qty"])` menghapus tepat baris-baris itu. `groupby` mengurutkan grupnya menurut kunci, jadi produk keluar urut abjad tanpa pengurutan tambahan.

**Praktik.** Hitung baris sebelum membuang, kalau tidak bagian "of M" hilang. Setelah coerce, kolomnya bertipe float, jadi cetak totalnya dengan `int`.
<!-- /task -->

<!-- task -->
## Hari tersibuk

Inputnya adalah CSV dengan header `date,amount` (tanggal seperti 2026-05-09). Cetak `busiest: DAY TOTAL`, nama hari dengan total amount terbesar (yang pertama menurut abjad jika sama), dan `days seen: N`, banyak hari berbeda dalam data.

```python starter
import sys
import pandas as pd

df = pd.read_csv(sys.stdin, parse_dates=["date"])
# tulis kodemu di sini
```

```python solution
import sys
import pandas as pd

df = pd.read_csv(sys.stdin, parse_dates=["date"])
df["weekday"] = df["date"].dt.day_name()
by_day = df.groupby("weekday")["amount"].sum()
best = by_day.idxmax()
print("busiest:", best, by_day[best])
print("days seen:", by_day.size)
```

```tests
in:
date,amount
2026-05-08,215
2026-05-09,362
2026-05-10,176
2026-05-16,100
out:
busiest: Saturday 462
days seen: 3
---
in:
date,amount
2026-01-05,10
2026-01-06,10
out:
busiest: Monday 10
days seen: 2
---
in:
date,amount
2026-03-01,5
out:
busiest: Sunday 5
days seen: 1
```

<!-- explain -->
**Teori.** `parse_dates` membaca kolom sebagai tanggal, dan `.dt.day_name()` memberi nama hari masing-masing. Mengelompokkan menurut nama itu lalu menjumlahkan memberi satu total per hari; `idxmax` menyebut yang terbesar.

**Praktik.** Grup keluar terurut menurut nama, dan `idxmax` mempertahankan maksimum pertama, jadi jika sama, yang dipilih adalah hari pertama menurut abjad, sesuai permintaan. `by_day.size` adalah banyak grup.
<!-- /task -->
