---
title: Pencarian: linear dan biner
level: dsa
minutes: 25
summary: Linear search di list apa pun, binary search di list yang terurut, menulisnya tanpa salah satu angka, dan modul bisect yang mengerjakannya untukmu.
---

## Linear search

Cara paling sederhana mencari sesuatu adalah melihat setiap item bergantian sampai ketemu. Inilah **linear search**: bekerja di list apa pun, terurut atau tidak, dan butuh O(n) langkah pada kasus terburuk.

```python run
def linear_search(items, target):
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1          # tidak ketemu

stok = ["pena", "penggaris", "penghapus", "lem"]
print(linear_search(stok, "penghapus"))
print(linear_search(stok, "stapler"))
```
```output
2
-1
```

Mengembalikan `-1` untuk "tidak ketemu" adalah kebiasaan yang umum; `list.index()` melakukan pencarian yang sama tetapi memunculkan `ValueError`.

## Binary search: bagi masalahnya dua

Jika list-nya **terurut**, kamu bisa jauh lebih baik. Lihat item di tengah: jika target lebih kecil, ia hanya mungkin ada di separuh kiri; jika lebih besar, hanya di separuh kanan. Setiap perbandingan membuang separuh sisanya, jadi sejuta item butuh sekitar 20 perbandingan: O(log n).

<!-- diagram: binary-search -->

```python run
def binary_search(items, target):
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1       # target ada di kanan mid
        else:
            hi = mid - 1       # target ada di kiri mid
    return -1

harga = [3, 8, 12, 19, 25, 31, 40, 52]
print(binary_search(harga, 31))
print(binary_search(harga, 20))
```
```output
5
-1
```

Tekan **Jalankan per langkah** dan lihat `lo`, `mid`, dan `hi` mendekati jawabannya. Loop berhenti ketika `lo` melewati `hi`: rentang yang tersisa untuk dicari sudah kosong.

## Batasnya harus tepat

Binary search terkenal dengan kesalahan meleset satu. Tiga aturan menjaganya tetap benar:

- `lo` dan `hi` sama-sama posisi yang mungkin masih berisi target, jadi loop berjalan `while lo <= hi`.
- Setelah dibandingkan, `mid` sendiri sudah tersingkir: pindah ke `mid + 1` atau `mid - 1`, jangan pernah ke `mid`, atau loop bisa berjalan selamanya.
- Hanya bekerja pada data terurut. Pada list yang tidak terurut, ia memberi jawaban salah tanpa error apa pun.

Menghitung perbandingannya memperlihatkan bedanya dengan linear search:

```python run
def perbandingan(n, target):
    items = list(range(n))
    lo, hi, hitung = 0, n - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        hitung += 1
        if items[mid] == target:
            return hitung
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return hitung

for n in [100, 10_000, 1_000_000]:
    print(f"{n:>9,} item: paling banyak {perbandingan(n, -1)} perbandingan")
```
```output
      100 item: paling banyak 6 perbandingan
   10,000 item: paling banyak 13 perbandingan
1,000,000 item: paling banyak 19 perbandingan
```

## Modul bisect

Pustaka standar Python sudah punya binary search. `bisect_left(items, x)` mengembalikan posisi tempat `x` akan disisipkan agar list tetap terurut, yang juga merupakan posisi `x` jika ia ada. `insort` menyisipkan ke list yang terurut.

```python run
from bisect import bisect_left, bisect_right, insort

nilai = [55, 61, 70, 70, 84, 92]
i = bisect_left(nilai, 70)
print("70 pertama di", i, "ketemu:", i < len(nilai) and nilai[i] == 70)
print("berapa yang di bawah 70:", bisect_left(nilai, 70))
print("berapa yang 70 atau di bawahnya:", bisect_right(nilai, 70))

insort(nilai, 75)
print(nilai)
```
```output
70 pertama di 2 ketemu: True
berapa yang di bawah 70: 2
berapa yang 70 atau di bawahnya: 4
[55, 61, 70, 70, 75, 84, 92]
```

`bisect` menjawab pertanyaan seperti "berapa banyak nilai di bawah x" atau "nilai ini masuk rentang huruf mutu yang mana" dalam O(log n), yang sering lebih berguna daripada mencari yang persis sama.

<!-- quiz -->
1. Apa yang dibutuhkan binary search dari list-nya?
   - [x] List harus terurut
   - [ ] List tidak boleh punya duplikat
   - [ ] Panjangnya harus pangkat dua
   > Langkah membagi dua hanya masuk akal jika semua yang di kiri tengah lebih kecil dan semua yang di kanannya lebih besar.
2. Kira-kira berapa perbandingan yang dibutuhkan binary search untuk 1 000 000 item terurut?
   - [ ] 1 000
   - [ ] 500 000
   - [x] 20
   > Setiap perbandingan membagi dua sisanya, dan sejuta menjadi 1 setelah sekitar 20 langkah.
3. Mengapa loop memakai `lo = mid + 1` dan bukan `lo = mid`?
   - [x] `mid` baru saja diperiksa, dan menyimpannya bisa membuat loop berjalan selamanya
   - [ ] Menambah 1 lebih cepat
   - [ ] List Python dimulai dari 1
   > Ketika `lo` dan `hi` bersebelahan, `mid` sama dengan `lo`; `lo = mid` tidak akan pernah bergeser.
4. `bisect_left([10, 20, 20, 30], 20)` mengembalikan apa?
   - [ ] 2
   - [x] 1
   - [ ] 20
   > Itu posisi 20 yang pertama, tempat 20 baru akan disisipkan di sebelah kiri yang lain.
<!-- /quiz -->
