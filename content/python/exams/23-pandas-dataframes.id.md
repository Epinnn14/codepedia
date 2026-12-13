---
title: Ujian: pandas: tabel data
---

<!-- quiz -->
1. Apa yang dikembalikan `df["score"]`?
   - [x] Sebuah Series
   - [ ] Sebuah DataFrame
   - [ ] Sebuah list
   > Satu nama kolom menghasilkan Series; list nama, `df[["score"]]`, menghasilkan DataFrame.
2. Mana yang memilih baris pertama apa pun labelnya?
   - [ ] `df.loc[0]`
   - [x] `df.iloc[0]`
   - [ ] `df[0]`
   > `iloc` bekerja berdasarkan posisi. `loc[0]` mencari label 0, yang hanya ada pada index bawaan.
3. Bagaimana mengurutkan baris menurut `score`, tertinggi dulu?
   - [x] `df.sort_values("score", ascending=False)`
   - [ ] `df.sort("score")`
   - [ ] `sorted(df)`
   > `sort_values` mengurutkan berdasarkan satu kolom atau lebih; `ascending=False` membalik urutannya.
4. Apa yang dilakukan `pd.read_csv` pada setiap kolom?
   - [ ] Menyimpan semuanya sebagai teks
   - [x] Menebak tipenya, seperti int, float, atau teks
   - [ ] Membuang kolom berisi teks
   > Fungsi itu menebak tipe tiap kolom, karena itu memeriksa `dtypes` setelah membaca adalah kebiasaan yang baik.
<!-- /quiz -->

<!-- task -->
## Siapa yang lulus

Inputnya adalah CSV dengan header `name,city,score`. Baca dengan `pd.read_csv(sys.stdin)`. Cetak siswa dengan nilai minimal 70, satu per baris sebagai `name score`, diurutkan dari nilai tertinggi ke terendah dan, untuk nilai yang sama, menurut nama. Lalu cetak `passed N of M`.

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
ok = df[df["score"] >= 70].sort_values(["score", "name"], ascending=[False, True])
for row in ok.itertuples():
    print(row.name, row.score)
print(f"passed {len(ok)} of {len(df)}")
```

```tests
in:
name,city,score
Ana,Jakarta,82
Budi,Bandung,64
Cici,Medan,91
Dedi,Jakarta,70
out:
Cici 91
Ana 82
Dedi 70
passed 3 of 4
---
in:
name,city,score
zed,A,75
amy,B,75
bob,C,40
out:
amy 75
zed 75
passed 2 of 3
---
in:
name,city,score
x,A,10
out:
passed 0 of 1
```

<!-- explain -->
**Teori.** Kondisi pada sebuah kolom menghasilkan mask boolean untuk baris-barisnya, dan mengindeks dengannya menyisakan baris yang cocok. `sort_values` dengan list kolom dan list untuk `ascending` mengurutkan nilai menurun lalu nama menaik.

**Praktik.** "Minimal 70" berarti `>=`. `itertuples` memberi satu baris setiap kali dengan kolom sebagai atribut, praktis untuk mencetak; `len` sebuah DataFrame adalah banyak barisnya.
<!-- /task -->

<!-- task -->
## Baris pesanan terbesar

Inputnya adalah CSV dengan header `product,qty,price`. Tambahkan kolom `total = qty * price`. Cetak `revenue R` (jumlah semua total), lalu `largest P T` untuk baris dengan total terbesar (yang pertama jika sama), lalu `lines over 20000: N`.

```python starter
import sys
import pandas as pd

sales = pd.read_csv(sys.stdin)
# tulis kodemu di sini
```

```python solution
import sys
import pandas as pd

sales = pd.read_csv(sys.stdin)
sales["total"] = sales["qty"] * sales["price"]
print("revenue", sales["total"].sum())
top = sales.loc[sales["total"].idxmax()]
print("largest", top["product"], top["total"])
print("lines over 20000:", (sales["total"] > 20000).sum())
```

```tests
in:
product,qty,price
tea,2,5000
coffee,3,8000
cake,1,18000
out:
revenue 52000
largest coffee 24000
lines over 20000: 1
---
in:
product,qty,price
book,1,50000
pen,10,5000
out:
revenue 100000
largest book 50000
lines over 20000: 2
---
in:
product,qty,price
x,1,1
out:
revenue 1
largest x 1
lines over 20000: 0
```

<!-- explain -->
**Teori.** Aritmetika kolom bekerja pada semua baris sekaligus, dan menetapkan nilai ke nama baru menambah kolom. `idxmax` mengembalikan label nilai terbesar, dan `loc` mengambil baris itu.

**Praktik.** Menjumlahkan Series boolean menghitung banyak True, cara singkat menghitung baris yang memenuhi syarat. `idxmax` mempertahankan baris pertama jika sama.
<!-- /task -->
