---
title: Ujian: Membersihkan dan merangkum data
---

<!-- quiz -->
1. Apa yang dilakukan `df.dropna()` secara bawaan?
   - [x] Menghapus setiap baris yang punya minimal satu nilai kosong
   - [ ] Mengisi nilai kosong dengan 0
   - [ ] Hanya menghapus kolom kosong
   > Fungsi itu membuang baris yang berisi NaN apa pun. `subset=[...]` membatasi pemeriksaan ke beberapa kolom.
2. Kolom harga terbaca sebagai teks. Apa yang dilakukan `pd.to_numeric(col, errors="coerce")` pada sel berisi `free`?
   - [ ] Memunculkan error
   - [x] Mengubahnya menjadi NaN
   - [ ] Mengubahnya menjadi 0
   > Coerce membuat sel yang tak terbaca menjadi NaN, sehingga kamu bisa menemukan dan menanganinya dengan sengaja.
3. Apa yang dikembalikan `df["city"].value_counts()`?
   - [ ] Banyak kota yang berbeda
   - [x] Seberapa sering setiap kota muncul, yang terbanyak dulu
   - [ ] Kota-kota menurut abjad
   > Fungsi itu menghitung setiap nilai dan mengurutkan dari yang terbanyak. `nunique()` akan memberi banyak nilai yang berbeda.
4. Mengapa memeriksa NaN setelah `merge(..., how="left")`?
   - [x] Left join mempertahankan baris tanpa pasangan dengan NaN di kolom lainnya
   - [ ] Merge selalu membuat NaN
   - [ ] Tidak perlu
   > Baris tanpa pasangan mendapat NaN, dan `groupby` berikutnya diam-diam melewatkannya.
<!-- /quiz -->

<!-- task -->
## Isi umur yang kosong

Inputnya adalah CSV dengan header `name,age`; sebagian umur kosong. Ganti setiap umur yang kosong dengan median dari umur yang diketahui, lalu cetak setiap baris sebagai `name age` dengan umur berupa bilangan bulat (bulatkan median dengan cara `round` Python, setengah ke genap). Akhiri dengan `filled N`, banyak umur yang kamu isi.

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
missing = df["age"].isna().sum()
df["age"] = df["age"].fillna(df["age"].median())
for row in df.itertuples():
    print(row.name, round(row.age))
print("filled", missing)
```

```tests
in:
name,age
Ana,31
Budi,
Cici,25
Dedi,40
out:
Ana 31
Budi 31
Cici 25
Dedi 40
filled 1
---
in:
name,age
x,20
y,30
z,
out:
x 20
y 30
z 25
filled 1
---
in:
name,age
a,5
b,7
out:
a 5
b 7
filled 0
```

<!-- explain -->
**Teori.** `isna()` menandai sel kosong dan menjumlahkannya menghitung banyaknya; lakukan sebelum mengisi, kalau tidak hitungannya hilang. `fillna(median)` hanya mengganti nilai yang kosong. Median lebih aman daripada rata-rata jika ada beberapa umur yang ekstrem.

**Praktik.** Kolom yang berisi nilai kosong terbaca sebagai float, jadi umur tercetak `31.0` kecuali dibulatkan. Hitung dulu, isi kemudian, cetak terakhir.
<!-- /task -->

<!-- task -->
## Total per region

Inputnya adalah CSV dengan header `region,amount`. Cetak satu baris per region sebagai `region total`, diurutkan dari total tertinggi ke terendah (menurut nama jika sama). Lalu cetak `top share: P%`, bagian region teratas dari total keseluruhan, dibulatkan ke persen bulat.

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
totals = df.groupby("region")["amount"].sum().reset_index()
totals = totals.sort_values(["amount", "region"], ascending=[False, True])
for row in totals.itertuples():
    print(row.region, row.amount)
share = totals["amount"].iloc[0] / totals["amount"].sum() * 100
print(f"top share: {share:.0f}%")
```

```tests
in:
region,amount
north,10
south,8
north,24
south,25
north,18
out:
north 52
south 33
top share: 61%
---
in:
region,amount
b,5
a,5
out:
a 5
b 5
top share: 50%
---
in:
region,amount
west,100
out:
west 100
top share: 100%
```

<!-- explain -->
**Teori.** `groupby("region")["amount"].sum()` memisahkan baris per region dan menjumlahkan setiap grup. `reset_index()` mengubah hasilnya kembali menjadi tabel dengan kolom `region`, sehingga mengurutkan dengan dua kolom menjadi mudah.

**Praktik.** Urutkan total menurun lalu nama menaik agar hasil yang sama bisa ditebak. Setelah diurutkan, region teratas adalah baris pertama, `iloc[0]`.
<!-- /task -->
