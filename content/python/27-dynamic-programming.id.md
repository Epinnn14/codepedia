---
title: Rekursi dan dynamic programming
level: dsa
minutes: 30
summary: Mengapa rekursi biasa bisa mengulang pekerjaan yang sama jutaan kali, mengingat jawaban dengan dictionary atau lru_cache, membangun tabel dari bawah ke atas, dan soal penukaran koin.
---

## Pekerjaan yang sama, lagi dan lagi

Fungsi rekursif menyelesaikan masalah dengan menyelesaikan versi-versi yang lebih kecil. Kadang versi-versi kecil itu tumpang tindih. Bilangan Fibonacci (setiap bilangan adalah jumlah dua bilangan sebelumnya) menunjukkan seberapa parah hasilnya:

```python run
panggilan = 0

def fib(n):
    global panggilan
    panggilan += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

for n in [10, 20, 25]:
    panggilan = 0
    print(f"fib({n}) = {fib(n)} setelah {panggilan:,} panggilan")
```
```output
fib(10) = 55 setelah 177 panggilan
fib(20) = 6765 setelah 21,891 panggilan
fib(25) = 75025 setelah 242,785 panggilan
```

`fib(25)` menghitung `fib(2)` puluhan ribu kali. Jumlah panggilan kira-kira berlipat dua setiap n naik satu: O(2ⁿ). Jalankan `fib(4)` per langkah (ubah loop-nya menjadi `[4]`) untuk melihat panggilan yang sama muncul di call stack lebih dari sekali.

## Memoization: ingat setiap jawaban

Perbaikannya adalah menyimpan setiap jawaban saat pertama kali dihitung dan mencarinya setelah itu. Ini disebut **memoization**, dan merupakan separuh pertama **dynamic programming**: selesaikan setiap masalah kecil sekali saja.

```python run
memo = {}

def fib(n):
    if n in memo:
        return memo[n]
    hasil = n if n < 2 else fib(n - 1) + fib(n - 2)
    memo[n] = hasil
    return hasil

print(fib(25), "memakai", len(memo), "jawaban tersimpan")
print(fib(90))
```
```output
75025 memakai 26 jawaban tersimpan
2880067194370816120
```

Setiap `fib(k)` sekarang dihitung sekali: O(n). Python bisa mengingatnya untukmu dengan decorator:

```python run
from functools import lru_cache

@lru_cache(maxsize=None)
def cara_naik(anak_tangga):
    """Berapa banyak cara menaiki tangga, melangkah 1 atau 2 anak tangga sekali jalan."""
    if anak_tangga <= 1:
        return 1
    return cara_naik(anak_tangga - 1) + cara_naik(anak_tangga - 2)

print([cara_naik(n) for n in range(1, 11)])
print(cara_naik(50))
```
```output
[1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
20365011074
```

## Dari bawah: isi sebuah tabel

Cara sebaliknya adalah mulai dari masalah terkecil dan mengisi tabel ke atas, sehingga tidak perlu rekursi sama sekali. Ini disebut **tabulasi**, dan menghindari batas rekursi Python untuk n yang besar.

```python run
def cara_naik(anak_tangga):
    tabel = [0] * (anak_tangga + 1)
    tabel[0] = 1
    for i in range(1, anak_tangga + 1):
        tabel[i] = tabel[i - 1] + (tabel[i - 2] if i >= 2 else 0)
    return tabel

print(cara_naik(10))
```
```output
[1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
```

Resep dynamic programming selalu sama: katakan arti satu isian tabel ("banyaknya cara mencapai anak tangga ke-i"), tulis bagaimana sebuah isian dibangun dari yang lebih kecil, lalu isi tabelnya dalam urutan yang membuat isian kecil sudah siap lebih dulu.

## Penukaran koin

Berapa koin paling sedikit untuk membentuk jumlah tertentu? Selalu mengambil koin terbesar yang muat (pendekatan **greedy**) berhasil untuk sebagian set koin dan gagal untuk yang lain. Dynamic programming selalu menemukan jawaban terbaik: `terbaik[a]` adalah koin paling sedikit untuk jumlah `a`, dibangun dari `terbaik[a - koin]` untuk setiap koin.

```python run
def koin_paling_sedikit(koin, jumlah):
    INF = float("inf")
    terbaik = [0] + [INF] * jumlah
    for a in range(1, jumlah + 1):
        for c in koin:
            if c <= a and terbaik[a - c] + 1 < terbaik[a]:
                terbaik[a] = terbaik[a - c] + 1
    return terbaik[jumlah] if terbaik[jumlah] != INF else -1

def greedy(koin, jumlah):
    hitung = 0
    for c in sorted(koin, reverse=True):
        hitung += jumlah // c
        jumlah %= c
    return hitung if jumlah == 0 else -1

koin = [1, 3, 4]
print("jumlah 6, greedy:", greedy(koin, 6), " dynamic programming:", koin_paling_sedikit(koin, 6))
print("koin Rupiah, 1800:", koin_paling_sedikit([100, 200, 500, 1000], 1800))
print("mustahil:", koin_paling_sedikit([5, 10], 3))
```
```output
jumlah 6, greedy: 3  dynamic programming: 2
koin Rupiah, 1800: 4
mustahil: -1
```

Greedy mengambil 4 + 1 + 1 untuk 6; yang terbaik adalah 3 + 3. Versi tabel mencoba setiap koin untuk setiap jumlah: O(jumlah × koin), kecil dan selalu benar.

<!-- quiz -->
1. Mengapa `fib(n)` rekursif biasa sangat lambat?
   - [x] Ia menghitung ulang nilai-nilai kecil yang sama berkali-kali, sekitar 2ⁿ panggilan
   - [ ] Rekursi selalu lambat di Python
   - [ ] Menjumlahkan bilangan besar itu lambat
   > Dua panggilan rekursifnya tumpang tindih: fib(n - 1) menghitung fib(n - 2) lagi.
2. Apa yang dilakukan memoization?
   - [ ] Membagi masalah menjadi dua
   - [x] Menyimpan setiap jawaban pertama kali lalu mencarinya setelah itu
   - [ ] Mengurutkan input lebih dulu
   > Setiap masalah kecil kemudian hanya diselesaikan sekali.
3. Apa kelebihan mengisi tabel dari bawah dibanding rekursi dengan memoization?
   - [x] Tidak ada rekursi yang dalam, jadi tidak ada batas rekursi untuk input besar
   - [ ] Hasilnya berbeda
   - [ ] Tidak butuh memori
   > Keduanya menyelesaikan setiap submasalah sekali; versi tabel cukup memakai loop.
4. Dengan koin 1, 3, dan 4, berapa koin paling sedikit untuk 6?
   - [ ] 3 (4 + 1 + 1)
   - [x] 2 (3 + 3)
   - [ ] 6
   > Greedy memilih 4 lebih dulu dan butuh tiga koin; dynamic programming menemukan 3 + 3.
<!-- /quiz -->
