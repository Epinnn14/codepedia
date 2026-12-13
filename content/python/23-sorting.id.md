---
title: Algoritma pengurutan
level: dsa
minutes: 30
summary: Insertion sort dan mengapa ia O(n²), merge sort dan mengapa ia O(n log n), pengurutan yang stabil, dan mengurutkan dengan kunci sendiri memakai sorted().
---

## Insertion sort

Saat mengurutkan kartu di tangan, kebanyakan orang mengambil satu kartu sekali waktu dan menggesernya ke kiri sampai berada setelah kartu yang lebih kecil. Itulah **insertion sort**:

```python run
def insertion_sort(items):
    a = list(items)                # urutkan salinannya
    for i in range(1, len(a)):
        sekarang = a[i]
        j = i - 1
        while j >= 0 and a[j] > sekarang:
            a[j + 1] = a[j]        # geser item yang lebih besar ke kanan
            j -= 1
        a[j + 1] = sekarang
    return a

print(insertion_sort([5, 2, 9, 1, 6]))
```
```output
[1, 2, 5, 6, 9]
```

Jalankan per langkah dan lihat `sekarang` bergerak ke kiri. Loop di dalam loop membuatnya O(n²) pada kasus terburuk (list dengan urutan terbalik), tetapi pada list yang hampir terurut ia hanya bekerja sedikit, karena itulah pustaka pengurutan sungguhan masih memakainya untuk potongan pendek.

## Merge sort: bagi dan taklukkan

**Merge sort** membagi list menjadi dua, mengurutkan tiap separuh (dengan membaginya lagi, secara rekursif), lalu **menggabungkan** dua separuh yang sudah urut dengan terus mengambil item depan yang lebih kecil.

<!-- diagram: merge-sort -->

```python run
def merge(kiri, kanan):
    hasil = []
    i = j = 0
    while i < len(kiri) and j < len(kanan):
        if kiri[i] <= kanan[j]:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1
    return hasil + kiri[i:] + kanan[j:]   # salah satunya kosong

def merge_sort(items):
    if len(items) <= 1:
        return items                     # sudah terurut
    mid = len(items) // 2
    return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))

print(merge([2, 5, 9], [1, 6]))
print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
```
```output
[1, 2, 5, 6, 9]
[3, 9, 10, 27, 38, 43, 82]
```

Membagi dua menghasilkan sekitar log n tingkat pembagian, dan penggabungan di setiap tingkat menyentuh semua n item sekali: O(n log n). Untuk sejuta item itu sekitar 20 juta langkah, bukan satu triliun.

## Menghitung bedanya

Menghitung perbandingan membuat pertumbuhannya terlihat:

```python run
import random

def perbandingan_insertion(a):
    a, hitung = list(a), 0
    for i in range(1, len(a)):
        cur, j = a[i], i - 1
        while j >= 0:
            hitung += 1
            if a[j] <= cur:
                break
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = cur
    return hitung

def perbandingan_merge(a):
    if len(a) <= 1:
        return a, 0
    m = len(a) // 2
    kiri, c1 = perbandingan_merge(a[:m])
    kanan, c2 = perbandingan_merge(a[m:])
    hasil, i, j, c = [], 0, 0, c1 + c2
    while i < len(kiri) and j < len(kanan):
        c += 1
        if kiri[i] <= kanan[j]:
            hasil.append(kiri[i]); i += 1
        else:
            hasil.append(kanan[j]); j += 1
    return hasil + kiri[i:] + kanan[j:], c

random.seed(1)
for n in [100, 1000, 4000]:
    data = [random.random() for _ in range(n)]
    print(f"n={n:>4}  insertion: {perbandingan_insertion(data):>8,}  merge: {perbandingan_merge(data)[1]:>6,}")
```
```output
n= 100  insertion:    2,268  merge:    549
n=1000  insertion:  246,604  merge:  8,679
n=4000  insertion: 3,999,974  merge: 42,824
```

## Pengurutan stabil dan kunci

Dalam praktik kamu memanggil `sorted()` (list baru) atau `list.sort()` (di tempat). Python memakai **Timsort**, campuran merge sort dan insertion sort, yang O(n log n) dan **stabil**: item yang dianggap sama tetap dalam urutan aslinya. Kestabilan memungkinkanmu mengurutkan berdasarkan beberapa hal bertahap, dan `key=` menentukan apa yang dibandingkan.

```python run
siswa = [("Sari", "B", 88), ("Budi", "A", 75), ("Ana", "B", 92), ("Dewi", "A", 88)]

per_nilai = sorted(siswa, key=lambda s: s[2], reverse=True)
print([s[0] for s in per_nilai])           # Sari tetap sebelum Dewi: stabil

per_kelas_lalu_nama = sorted(siswa, key=lambda s: (s[1], s[0]))
print([f"{s[1]}:{s[0]}" for s in per_kelas_lalu_nama])

kata = ["pisang", "Ceri", "apel"]
print(sorted(kata), sorted(kata, key=str.lower))
```
```output
['Ana', 'Sari', 'Dewi', 'Budi']
['A:Budi', 'A:Dewi', 'B:Ana', 'B:Sari']
['Ceri', 'apel', 'pisang'] ['apel', 'Ceri', 'pisang']
```

Tuple sebagai kunci mengurutkan berdasarkan elemen pertama, lalu elemen kedua jika seri. `sorted` biasa menaruh semua huruf kapital sebelum semua huruf kecil, jadi `key=str.lower` adalah cara yang umum untuk mengurutkan kata. Tulis pengurutanmu sendiri untuk belajar cara kerjanya; pakai `sorted()` di kode sungguhan.

<!-- quiz -->
1. Berapa waktu terburuk insertion sort?
   - [ ] O(n)
   - [ ] O(n log n)
   - [x] O(n²)
   > Setiap item baru mungkin digeser melewati semua item sebelumnya, loop di dalam loop.
2. Mengapa merge sort O(n log n)?
   - [x] Ada sekitar log n tingkat pembagian, dan penggabungan di setiap tingkat menyentuh semua n item
   - [ ] Ia membandingkan setiap item dengan log n item lain yang dipilih acak
   - [ ] Ia hanya mengurutkan separuh list
   > n pekerjaan per tingkat dikali log n tingkat.
3. Sebuah pengurutan stabil. Dua siswa sama-sama bernilai 88; Sari muncul sebelum Dewi di input. Setelah diurutkan berdasarkan nilai, apa yang benar?
   - [x] Sari tetap sebelum Dewi
   - [ ] Dewi sekarang sebelum Sari
   - [ ] Urutannya acak
   > Pengurutan stabil mempertahankan urutan asli item yang dianggap sama.
4. Bagaimana mengurutkan list kata tanpa memedulikan huruf besar dan kecil?
   - [ ] `sorted(kata, reverse=True)`
   - [x] `sorted(kata, key=str.lower)`
   - [ ] `sorted(kata.lower())`
   > `key` mengubah setiap item menjadi nilai yang dibandingkan, di sini bentuk huruf kecilnya.
<!-- /quiz -->
