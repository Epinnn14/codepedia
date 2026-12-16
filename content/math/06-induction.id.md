---
title: Induksi, invarian, dan rekurensi
minutes: 30
summary: Bukti dengan induksi, ide yang sama di balik rekursi, invarian loop yang menunjukkan sebuah loop benar, dan rekurensi yang memberi waktu jalan algoritma rekursif.
---

## Bukti dengan induksi

Untuk membuktikan sebuah pernyataan bagi setiap bilangan bulat n, **induksi** membuktikan dua hal:

1. **Kasus dasar**: pernyataan benar untuk n pertama (biasanya 0 atau 1).
2. **Langkah**: jika benar untuk suatu n, maka juga benar untuk n + 1.

Maka pernyataan berlaku untuk semua n, seperti domino: yang pertama jatuh, dan setiap domino menjatuhkan yang berikutnya. Contoh: 1 + 2 + … + n = n(n + 1)/2. Untuk n = 1 kedua sisi bernilai 1. Jika berlaku untuk n, menambahkan n + 1 memberi n(n + 1)/2 + (n + 1) = (n + 1)(n + 2)/2, yaitu rumus untuk n + 1.

Program tidak bisa membuktikannya untuk setiap n, tetapi bisa memeriksa banyak kasus, dan itu cepat menangkap rumus yang salah:

```python run
def sum_to(n):
    return sum(range(1, n + 1))

print(all(sum_to(n) == n * (n + 1) // 2 for n in range(1, 1000)))
print(sum_to(100), 100 * 101 // 2)
```
```output
True
5050 5050
```

## Rekursi adalah induksi dalam kode

Fungsi rekursif benar dengan argumen yang sama: **kasus dasar** mengembalikan jawaban yang benar untuk input terkecil, dan **langkah rekursif** benar selama panggilan yang lebih kecil benar. Menulis kasus dasar lebih dulu dan memercayai panggilan yang lebih kecil adalah cara merancangnya.

```python run
def power(x, n):
    """x ** n dengan n == 0 sebagai kasus dasar."""
    if n == 0:
        return 1
    half = power(x, n // 2)
    return half * half if n % 2 == 0 else half * half * x

print([power(2, n) for n in range(11)])
print(power(3, 13) == 3 ** 13)
```
```output
[1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
True
```

## Invarian loop

**Invarian loop** adalah pernyataan yang benar sebelum loop, tetap benar setelah setiap putaran, dan bersama syarat berhentinya memberi hasil akhir. Ini adalah induksi atas putaran sebuah loop. Menuliskannya sebagai `assert` mendokumentasikan loop dan menangkap kesalahan:

```python run
def maximum(values):
    best = values[0]
    for i in range(1, len(values)):
        # invarian: best adalah yang terbesar di values[0:i]
        assert best == max(values[:i])
        if values[i] > best:
            best = values[i]
    return best

print(maximum([3, 9, 2, 9, 4]))
```
```output
9
```

Ketika loop selesai, i sudah mencapai len(values), jadi invariannya menyatakan best adalah yang terbesar di seluruh list: itulah bukti bahwa fungsinya benar.

## Rekurensi: biaya rekursi

Waktu jalan algoritma rekursif adalah sebuah **rekurensi**: biaya untuk n dinyatakan dengan biaya untuk input yang lebih kecil. Merge sort membagi dua dan menggabungkan dalam n langkah, jadi T(n) = 2T(n/2) + n, yang hasilnya sekitar n log₂ n. Menghitung langkah rekurensinya menunjukkan hal itu:

```python run
import math
from functools import lru_cache

@lru_cache(None)
def T(n):
    return 0 if n <= 1 else 2 * T(n // 2) + n

for n in [16, 256, 4096]:
    print(n, T(n), round(n * math.log2(n)))
```
```output
16 64 64
256 2048 2048
4096 49152 49152
```

Binary search memberi T(n) = T(n/2) + 1, sekitar log₂ n langkah; Fibonacci naif memberi T(n) = T(n − 1) + T(n − 2) + 1, yang tumbuh eksponensial. Menulis rekurensi adalah jalan tercepat dari kode ke Big O.

<!-- quiz -->
1. Apa dua bagian bukti dengan induksi?
   - [x] Kasus dasar, dan langkah dari n ke n + 1
   - [ ] Tebakan dan tes
   - [ ] Loop dan assert
   > Kasus dasar memulai rantainya; langkahnya membawa ke setiap n.
2. Kenapa memeriksa rumus untuk n = 1 sampai 999 tidak membuktikannya?
   - [ ] Python membuat kesalahan pembulatan
   - [x] Itu tidak mengatakan apa pun tentang n = 1000 dan seterusnya; hanya bukti yang mencakup setiap n
   - [ ] Pemeriksaannya terlalu lambat
   > Tes menemukan kesalahan; bukti menunjukkan tidak ada kesalahan.
3. Apa yang membuat invarian loop berguna?
   - [x] Ia berlaku sebelum dan sesudah setiap putaran, dan bersama syarat berhenti memberi hasilnya
   - [ ] Ia membuat loop lebih cepat
   - [ ] Ia hanya diperiksa sekali
   > Ini adalah induksi atas putaran loop.
4. Rekurensi mana yang menggambarkan binary search?
   - [ ] T(n) = 2T(n/2) + n
   - [x] T(n) = T(n/2) + 1
   - [ ] T(n) = T(n − 1) + n
   > Satu perbandingan, lalu separuh list: sekitar log₂ n langkah.
<!-- /quiz -->
