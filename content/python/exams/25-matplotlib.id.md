---
title: Ujian: Grafik dengan matplotlib
---

<!-- quiz -->
1. Kamu ingin melihat apakah waktu antar bergantung pada jarak. Grafik apa?
   - [x] Scatter plot
   - [ ] Pie chart
   - [ ] Histogram waktu
   > Satu angka di setiap sumbu dan satu titik per pengiriman memperlihatkan apakah keduanya bergerak bersama.
2. Apa yang digambar `plt.hist(values, bins=10)`?
   - [x] Sepuluh batang, masing-masing menghitung nilai dalam satu rentang
   - [ ] Sepuluh nilai pertama
   - [ ] Garis melalui sepuluh titik
   > Rentang nilai dipotong menjadi 10 bin yang sama besar dan setiap batang adalah jumlah di satu bin.
3. Baris mana yang memberi judul grafik dalam gaya objek?
   - [x] `ax.set_title("Sales")`
   - [ ] `ax.title = "Sales"`
   - [ ] `plt.figure("Sales")`
   > Objek axes memakai method `set_`: `set_title`, `set_xlabel`, `set_ylabel`.
4. Mengapa memberi label sumbu di setiap grafik?
   - [x] Tanpa label pembaca harus menebak apa dan satuan apa yang ditampilkan
   - [ ] matplotlib mewajibkannya
   - [ ] Supaya grafiknya lebih cepat
   > Grafik dibuat untuk pembaca; labelnya menjelaskan arti angka-angkanya.
<!-- /quiz -->

<!-- task -->
## Hitungan histogram

Baris pertama berisi angka-angka, baris kedua banyak bin `k`. Gambar histogram angka-angka itu dengan `k` bin, dan cetak jumlah di setiap bin, dipisah spasi, memakai `np.histogram` dengan bin yang sama. Grafiknya untukmu; tesnya memeriksa hitungannya.

```python starter
import numpy as np
import matplotlib.pyplot as plt

values = np.array(input().split(), dtype=float)
k = int(input())
# tulis kodemu di sini
```

```python solution
import numpy as np
import matplotlib.pyplot as plt

values = np.array(input().split(), dtype=float)
k = int(input())
counts, edges = np.histogram(values, bins=k)
plt.hist(values, bins=k)
plt.title("Histogram")
print(" ".join(map(str, counts)))
```

```tests
in:
1 2 2 3 3 3 4 4 5
4
out:
1 2 3 3
---
in:
10 20 30 40
2
out:
2 2
---
in:
5 5 5 5
3
out:
0 4 0
```

<!-- explain -->
**Teori.** Histogram memotong rentang dari nilai terkecil sampai terbesar menjadi bin yang sama besar dan menghitung nilai di setiap bin. `np.histogram` mengembalikan hitungan itu dan tepi-tepi bin; `plt.hist` menggambar hal yang sama.

**Praktik.** Bin terakhir mencakup tepi kanannya, jadi nilai terbesar ikut terhitung. Jika semua nilai sama, NumPy membuat rentang kecil di sekitarnya; percayakan saja pada `np.histogram` daripada menghitung bin sendiri.
<!-- /task -->

<!-- task -->
## Kenaikan terbesar

Inputnya adalah CSV dengan header `month,value`. Gambar grafik garis nilai per bulan dengan judul. Cetak `biggest rise: MONTH +N`, bulan yang nilainya paling naik dibanding bulan sebelumnya (yang pertama jika sama), atau `no rise` jika tidak ada bulan yang naik.

```python starter
import sys
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(sys.stdin)
# tulis kodemu di sini
```

```python solution
import sys
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(sys.stdin)
plt.plot(df["month"], df["value"], marker="o")
plt.title("Value per month")
change = df["value"].diff()
if change.max() > 0:
    i = change.idxmax()
    print(f"biggest rise: {df.loc[i, 'month']} +{int(change[i])}")
else:
    print("no rise")
```

```tests
in:
month,value
Jan,120
Feb,135
Mar,160
Apr,150
May,190
out:
biggest rise: May +40
---
in:
month,value
Jan,50
Feb,40
Mar,30
out:
no rise
---
in:
month,value
A,1
B,6
C,11
out:
biggest rise: B +5
```

<!-- explain -->
**Teori.** `diff()` mengurangi setiap nilai dengan nilai sebelumnya; baris pertama tidak punya nilai sebelumnya dan menjadi NaN. Selisih terbesar adalah kenaikan terbesar, dan `idxmax` menemukan barisnya (melewati NaN).

**Praktik.** Jika tidak ada selisih yang positif, berarti tidak ada kenaikan sama sekali, jadi periksa `change.max() > 0` sebelum memakai `idxmax`. Selisihnya bertipe float karena ada NaN, jadi ubah dengan `int` untuk dicetak.
<!-- /task -->
