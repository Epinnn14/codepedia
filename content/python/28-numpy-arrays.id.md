---
title: Array NumPy
level: data
minutes: 30
summary: Mengapa pekerjaan data memakai array alih-alih list, membuat array, shape dan dtype, indexing dan slicing dua dimensi, mask boolean, dan mengubah bentuk.
---

## Mengapa array

List Python bisa menampung apa saja, sehingga fleksibel tetapi lambat untuk angka: setiap item adalah objek terpisah di suatu tempat di memori. **Array NumPy** menyimpan angka bertipe sama berdampingan dalam satu blok memori, dan operasinya berjalan di kode terkompilasi. Hasilnya: perhitungan yang sama sering seratus kali lebih cepat, dan terbaca seperti rumus matematika, bukan loop.

```python run
import numpy as np

harga = [12_500, 8_000, 15_000]
print([h * 2 for h in harga])      # list butuh loop

a = np.array(harga)
print(a * 2)                       # array melakukannya sekaligus
print(type(a), a.dtype)
```
```output
[25000, 16000, 30000]
[25000 16000 30000]
<class 'numpy.ndarray'> int32
```

Semua library data dan machine learning di Python (pandas, scikit-learn, PyTorch) dibangun di atas gagasan ini, jadi array adalah hal pertama yang perlu dipelajari.

## Membuat array

Selain mengubah list, NumPy punya fungsi untuk titik awal yang umum.

```python run
import numpy as np

print(np.zeros(4))
print(np.ones((2, 3)))
print(np.arange(0, 10, 2))      # seperti range, tetapi berupa array
print(np.linspace(0, 1, 5))     # 5 nilai berjarak sama dari 0 sampai 1
print(np.full(3, 7))
```
```output
[0. 0. 0. 0.]
[[1. 1. 1.]
 [1. 1. 1.]]
[0 2 4 6 8]
[0.   0.25 0.5  0.75 1.  ]
[7 7 7]
```

`arange` menerima langkah dan tidak menyertakan ujung akhirnya, seperti `range`. `linspace` menerima jumlah titik dan menyertakan kedua ujungnya, biasanya itulah yang kamu mau untuk titik-titik pada grafik.

## Shape, size, dan dtype

Array bisa punya dimensi berapa pun. Tabel angka adalah array 2-D: baris dan kolom. Tiga atribut menggambarkan sebuah array:

- `shape`: ukuran di setiap dimensi, sebagai tuple,
- `ndim`: banyak dimensi,
- `dtype`: tipe setiap elemen (semua elemen bertipe sama).

```python run
import numpy as np

nilai = np.array([[80, 92, 75],
                  [68, 85, 90]])
print(nilai.shape, nilai.ndim, nilai.size)
print(nilai.dtype)

campur = np.array([1, 2.5, 3])
print(campur, campur.dtype)      # satu float membuat semuanya float
```
```output
(2, 3) 2 6
int32
[1.  2.5 3. ] float64
```

<!-- diagram: numpy-shape -->

Karena semua elemen bertipe sama, mencampur bilangan bulat dan float mengubah semuanya menjadi float. Teks dan angka bersama-sama akan mengubah semuanya menjadi teks, dan itu jarang yang kamu inginkan.

## Indexing dan slicing

Satu dimensi bekerja seperti list. Di dua dimensi kamu memberi baris dan kolom, dipisah koma: `a[baris, kolom]`. Slice `:` berarti "semuanya".

```python run
import numpy as np

nilai = np.array([[80, 92, 75],
                  [68, 85, 90],
                  [95, 70, 88]])
print(nilai[0, 1])      # baris 0, kolom 1
print(nilai[2])         # seluruh baris ketiga
print(nilai[:, 0])      # kolom pertama
print(nilai[:2, 1:])    # dua baris pertama, dua kolom terakhir
```
```output
92
[95 70 88]
[80 68 95]
[[92 75]
 [85 90]]
```

Satu perbedaan penting dengan list: **slice sebuah array adalah view**, bukan salinan. Mengubah slice ikut mengubah array aslinya. Panggil `.copy()` jika kamu butuh array yang terpisah.

```python run
import numpy as np

a = np.arange(5)
bagian = a[1:3]
bagian[0] = 99
print(a)               # aslinya ikut berubah

aman = a[1:3].copy()
aman[0] = -1
print(a)               # kali ini tidak berubah
```
```output
[ 0 99  2  3  4]
[ 0 99  2  3  4]
```

## Mask boolean

Membandingkan array dengan sebuah nilai menghasilkan array berisi `True` dan `False`, satu per elemen. Memakai array itu sebagai indeks hanya menyisakan elemen yang `True`. Cara ini menggantikan sebagian besar `if` di dalam loop.

```python run
import numpy as np

suhu = np.array([31, 24, 33, 28, 35, 22])
panas = suhu > 30
print(panas)
print(suhu[panas])
print(suhu[(suhu > 25) & (suhu < 34)])
print(panas.sum(), "hari panas")   # True dihitung sebagai 1
```
```output
[ True False  True False  True False]
[31 33 35]
[31 33 28]
3 hari panas
```

Gabungkan kondisi dengan `&` (dan), `|` (atau), dan `~` (bukan), dan letakkan setiap kondisi di dalam kurung. `and` dan `or` milik Python tidak bekerja per elemen.

## Mengubah bentuk

`reshape` memberi elemen yang sama bentuk yang berbeda, asalkan jumlah elemennya tetap. `-1` berarti "hitungkan yang ini untukku". `flatten` kembali ke satu dimensi.

```python run
import numpy as np

a = np.arange(12)
grid = a.reshape(3, 4)
print(grid)
print(a.reshape(2, -1).shape)
print(grid.T.shape)          # T menukar baris dan kolom
print(grid.flatten()[:5])
```
```output
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
(2, 6)
(4, 3)
[0 1 2 3 4]
```

<!-- quiz -->
1. Mengapa array NumPy lebih cepat daripada list untuk angka?
   - [ ] Karena memakai angka yang kurang presisi
   - [x] Karena menyimpan angka bertipe sama secara berdampingan dan menjalankan operasinya di kode terkompilasi
   - [ ] Karena melewati sebagian elemen
   > List menampung objek Python yang terpisah; array adalah satu blok angka bertipe sama yang bisa langsung diproses oleh loop terkompilasi.
2. Apa yang dipilih `nilai[:, 0]` pada array 2-D?
   - [ ] Baris pertama
   - [x] Kolom pertama
   - [ ] Elemen pertama
   > `:` berarti setiap baris, dan `0` memilih kolom 0 di masing-masing baris.
3. Apa `np.array([1, 2.5, 3]).dtype`?
   - [ ] int64
   - [x] float64
   - [ ] object
   > Semua elemen bertipe sama, jadi bilangan bulatnya diubah menjadi float.
4. Bagaimana menyisakan nilai `a` yang berada di antara 10 dan 20?
   - [ ] `a[a > 10 and a < 20]`
   - [x] `a[(a > 10) & (a < 20)]`
   - [ ] `a[10:20]`
   > Kondisi per elemen memakai `&`, masing-masing di dalam kurung. `a[10:20]` adalah slice berdasarkan posisi, bukan nilai.
<!-- /quiz -->
