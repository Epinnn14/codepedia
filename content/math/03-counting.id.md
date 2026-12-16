---
title: Menghitung tanpa mendaftar
minutes: 30
summary: Aturan perkalian, permutasi dan kombinasi, memilih dengan math.comb dan itertools, prinsip sarang merpati, dan kenapa "coba semua kemungkinan" cepat sekali berhenti berhasil.
---

## Aturan perkalian

Jika satu pilihan punya m opsi dan pilihan kedua yang independen punya n, bersama-sama ada m × n. PIN 4 digit punya 10 × 10 × 10 × 10 = 10⁴ = 10 000 kemungkinan; kata sandi 8 huruf kecil punya 26⁸, sekitar 209 miliar.

```python run
print(10 ** 4)
print(26 ** 8)
print(62 ** 12)   # 12 karakter dari a-z, A-Z, dan 0-9
```
```output
10000
208827064576
3226266762397899821056
```

Karena itulah panjang mengalahkan kerumitan dalam kata sandi: setiap karakter tambahan melipatgandakan kerja menebak.

## Urutan penting: permutasi

Banyaknya cara **menyusun** n benda berbeda dalam satu baris adalah n! (n faktorial: n × (n − 1) × … × 1). Untuk menyusun k saja, hasilnya n × (n − 1) × … × (n − k + 1).

```python run
import math
from itertools import permutations

print(math.factorial(5))          # urutan 5 pelari
print(math.perm(5, 3))            # emas, perak, perunggu di antara 5
print(list(permutations("ABC")))  # setiap urutan tiga huruf
```
```output
120
60
[('A', 'B', 'C'), ('A', 'C', 'B'), ('B', 'A', 'C'), ('B', 'C', 'A'), ('C', 'A', 'B'), ('C', 'B', 'A')]
```

## Urutan tidak penting: kombinasi

Memilih **kelompok** berisi k dari n, tanpa memperhatikan urutan, disebut "n pilih k": C(n, k) = n! / (k! (n − k)!). Setiap kelompok berisi 3 bisa diurutkan dengan 3! = 6 cara, jadi jumlah kelompok 6 kali lebih sedikit daripada susunan.

```python run
import math
from itertools import combinations

print(math.comb(5, 3))                 # tim berisi 3 dari 5 orang
print(math.perm(5, 3) // math.factorial(3))
print(list(combinations(["Ana", "Budi", "Citra", "Dewi"], 2)))
print(math.comb(45, 6))                # peluang satu tiket lotre: 1 dari angka ini
```
```output
10
10
[('Ana', 'Budi'), ('Ana', 'Citra'), ('Ana', 'Dewi'), ('Budi', 'Citra'), ('Budi', 'Dewi'), ('Citra', 'Dewi')]
8145060
```

## Prinsip sarang merpati

Jika n + 1 merpati menempati n sarang, ada sarang yang berisi minimal dua. Kedengarannya jelas, tetapi membuktikan hal yang mengejutkan: di antara 367 orang ada dua yang berulang tahun sama, dan setiap fungsi hash yang memetakan teks panjang ke 256 bit pasti memberi hash yang sama untuk beberapa teks berbeda, karena jumlah teks lebih banyak daripada jumlah hash.

## Kenapa brute force meledak

Himpunan berisi n elemen punya 2ⁿ himpunan bagian (setiap elemen masuk atau tidak). Program yang mencoba setiap himpunan bagian menggandakan kerjanya untuk setiap elemen baru:

```python run
from itertools import combinations

items = ["a", "b", "c", "d"]
subsets = [c for k in range(len(items) + 1) for c in combinations(items, k)]
print(len(subsets), 2 ** len(items))

for n in [10, 20, 30, 40]:
    print(n, "items:", f"{2 ** n:,}", "subsets")
```
```output
16 16
10 items: 1,024 subsets
20 items: 1,048,576 subsets
30 items: 1,073,741,824 subsets
40 items: 1,099,511,627,776 subsets
```

Empat puluh elemen saja sudah menghasilkan satu triliun himpunan bagian. Menghitung sebelum menulis kode memberi tahu kamu apakah "coba semuanya" akan selesai, atau kamu butuh algoritma yang lebih baik seperti dynamic programming.

<!-- quiz -->
1. Sebuah kode terdiri dari 3 huruf (A sampai Z) lalu 2 digit. Ada berapa kode?
   - [x] 26³ × 10²
   - [ ] 26 × 3 + 10 × 2
   - [ ] 26 + 10
   > Aturan perkalian: kalikan opsi di setiap posisi.
2. Dengan berapa urutan 4 buku berbeda bisa berdiri di rak?
   - [ ] 4
   - [ ] 16
   - [x] 24
   > 4! = 4 × 3 × 2 × 1.
3. Mana yang menghitung cara memilih 2 dari 10 orang untuk panitia dengan peran yang sama?
   - [x] `math.comb(10, 2)`, yaitu 45
   - [ ] `math.perm(10, 2)`, yaitu 90
   - [ ] `10 ** 2`
   > Urutan keduanya tidak penting, jadi ini kombinasi.
4. Kenapa dua file berbeda kadang pasti punya hash 256 bit yang sama?
   - [ ] Fungsi hash ditulis dengan buruk
   - [x] Kemungkinan file lebih banyak daripada kemungkinan hash: prinsip sarang merpati
   - [ ] File dikompresi dulu
   > Jika merpati lebih banyak daripada sarang, ada sarang yang berisi dua.
<!-- /quiz -->
