---
title: Grafik dengan matplotlib
level: data
minutes: 30
summary: Grafik garis, batang, scatter, dan histogram, judul dan label, beberapa grafik dalam satu figure, dan memilih grafik yang tepat untuk pertanyaannya.
---

## Grafik pertamamu

matplotlib menggambar grafik. Pintu masuk yang biasa adalah `pyplot`, diimpor sebagai `plt`. Kamu menambahkan sesuatu ke sebuah figure (garis, label, judul) dan figure itu ditampilkan di bawah output saat program selesai. Di sini setiap contoh juga mencetak angka yang digambarnya, supaya kamu bisa membandingkan.

```python run
import matplotlib.pyplot as plt

bulan = ["Jan", "Feb", "Mar", "Apr", "Mei"]
pengunjung = [120, 135, 160, 150, 190]
plt.plot(bulan, pengunjung, marker="o")
plt.title("Pengunjung per bulan")
plt.xlabel("bulan")
plt.ylabel("pengunjung")
print(max(pengunjung), "pada", bulan[pengunjung.index(max(pengunjung))])
```
```output
190 pada Mei
```

Selalu beri label pada sumbu dan beri judul: grafik tanpa keduanya membuat pembaca menebak-nebak.

## Grafik batang dan scatter plot

**Grafik batang** membandingkan jumlah antar kategori. **Scatter plot** memperlihatkan hubungan antara dua angka, satu titik per contoh.

```python run
import matplotlib.pyplot as plt
import numpy as np

produk = ["teh", "kopi", "kue"]
terjual = [42, 35, 12]
plt.figure()
plt.bar(produk, terjual, color="#3572a5")
plt.title("Unit terjual")

rng = np.random.default_rng(1)
jam = rng.uniform(0, 10, 40)
skor = 50 + 4 * jam + rng.normal(0, 5, 40)
plt.figure()
plt.scatter(jam, skor)
plt.title("Jam belajar dan nilai tes")
plt.xlabel("jam")
plt.ylabel("nilai")
print(round(np.corrcoef(jam, skor)[0, 1], 2))
```
```output
0.95
```

`plt.figure()` memulai figure baru, jadi program ini menggambar dua grafik terpisah. Angka yang tercetak adalah korelasi antara jam dan nilai: mendekati 1 berarti titik-titiknya berada dekat dengan garis yang naik.

## Histogram

**Histogram** memperlihatkan bagaimana nilai tersebar: rentangnya dipotong menjadi bin dan dihitung berapa nilai yang jatuh di setiap bin. Inilah grafik pertama yang perlu digambar untuk setiap kolom angka yang baru.

```python run
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(7)
tinggi = rng.normal(165, 7, 500)
plt.hist(tinggi, bins=20, color="#ce422b", edgecolor="white")
plt.title("Tinggi badan 500 orang")
plt.xlabel("cm")
jumlah, tepi = np.histogram(tinggi, bins=5)
print(jumlah)
```
```output
[  7  99 231 133  30]
```

## Beberapa grafik dalam satu figure

`plt.subplots(baris, kolom)` membuat figure berisi grid grafik (disebut axes). Lalu kamu menggambar di masing-masing dengan method seperti `ax.plot` dan `ax.set_title`. Gaya objek ini juga yang kamu pakai untuk apa pun yang lebih dari grafik cepat.

```python run
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2 * np.pi, 100)
fig, (kiri, kanan) = plt.subplots(1, 2, figsize=(8, 3))
kiri.plot(x, np.sin(x))
kiri.set_title("sin")
kanan.plot(x, np.cos(x), color="orange")
kanan.set_title("cos")
fig.tight_layout()
print(len(fig.axes), "grafik")
```
```output
2 grafik
```

## Grafik mana untuk pertanyaan apa

- Bagaimana sesuatu berubah dari waktu ke waktu? Grafik **garis**.
- Bagaimana kategori-kategori dibandingkan? Grafik **batang**, diurutkan jika urutannya tidak penting.
- Apakah dua angka berhubungan? **Scatter** plot.
- Bagaimana nilai-nilai tersebar, dan adakah yang janggal? **Histogram**.

Grafik bukan hiasan. Dalam pekerjaan data dan machine learning, grafik adalah cara menemukan data yang rusak, memeriksa apakah model belajar, dan menjelaskan hasil.

<!-- quiz -->
1. Grafik mana yang memperlihatkan sebaran satu kolom angka?
   - [ ] Grafik garis
   - [x] Histogram
   - [ ] Grafik batang kategori
   > Histogram menghitung berapa banyak nilai yang jatuh di setiap rentang nilai.
2. Apa yang dilakukan `plt.figure()`?
   - [x] Memulai figure baru yang terpisah
   - [ ] Langsung menampilkan grafik
   - [ ] Menghapus grafik sebelumnya
   > Semua yang digambar sesudahnya masuk ke figure baru itu.
3. Grafik mana yang cocok untuk "apakah pengeluaran berhubungan dengan pendapatan?"
   - [ ] Pie chart
   - [x] Scatter plot
   - [ ] Histogram pengeluaran
   > Scatter plot meletakkan satu angka di setiap sumbu, satu titik per orang, sehingga hubungan terlihat sebagai pola.
4. Apa yang kamu dapat dari `fig, axes = plt.subplots(2, 2)`?
   - [ ] Dua figure
   - [x] Satu figure dengan grid grafik 2 kali 2
   - [ ] Empat program terpisah
   > `axes` berisi empat grafik; gambar di masing-masing dengan `axes[baris, kolom].plot(...)`.
<!-- /quiz -->
