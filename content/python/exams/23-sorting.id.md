---
title: Ujian: Algoritma pengurutan
---

<!-- quiz -->
1. Pada input apa insertion sort bekerja paling sedikit?
   - [ ] List dengan urutan terbalik
   - [x] List yang sudah terurut
   - [ ] List acak
   > Setiap item baru dibandingkan sekali dengan tetangga kirinya dan tidak bergeser: O(n).
2. Apa hasil `merge([1, 4, 9], [2, 3, 10])`?
   - [ ] `[1, 4, 9, 2, 3, 10]`
   - [x] `[1, 2, 3, 4, 9, 10]`
   - [ ] `[1, 2, 4, 3, 9, 10]`
   > Penggabungan terus mengambil item depan yang lebih kecil, jadi dua list terurut menjadi satu list terurut.
3. Panggilan mana yang mengurutkan orang berdasarkan umur, tertua lebih dulu?
   - [x] `sorted(people, key=lambda p: p.age, reverse=True)`
   - [ ] `sorted(people, reverse=p.age)`
   - [ ] `people.sort(p.age)`
   > `key` menentukan apa yang dibandingkan dan `reverse=True` menaruh yang terbesar lebih dulu.
4. Mengapa Python tidak memakai merge sort atau insertion sort saja?
   - [x] Timsort menggabungkan keduanya: merge sort untuk O(n log n), insertion sort untuk potongan pendek atau hampir terurut
   - [ ] Keduanya terlalu lambat untuk list
   - [ ] Python memakai bubble sort
   > Data nyata sering punya bagian yang sudah terurut, yang ditemukan dan dimanfaatkan Timsort.
<!-- /quiz -->

<!-- task -->
## Insertion sort, geser demi geser

Baris pertama berisi angka-angka dipisah spasi. Urutkan dengan insertion sort yang kamu tulis sendiri (tanpa `sorted` atau `sort`). Setelah menempatkan setiap item mulai dari yang kedua, cetak list-nya dengan item dipisah spasi. Terakhir cetak `shifts: S`, total berapa kali sebuah item bergeser satu tempat ke kanan.

```python starter
a = [int(x) for x in input().split()]
shifts = 0
# tulis kodemu di sini
```

```python solution
a = [int(x) for x in input().split()]
shifts = 0
for i in range(1, len(a)):
    current = a[i]
    j = i - 1
    while j >= 0 and a[j] > current:
        a[j + 1] = a[j]
        shifts += 1
        j -= 1
    a[j + 1] = current
    print(" ".join(map(str, a)))
print("shifts:", shifts)
```

```tests
in:
5 2 9 1 6
out:
2 5 9 1 6
2 5 9 1 6
1 2 5 9 6
1 2 5 6 9
shifts: 5
---
in:
1 2 3 4
out:
1 2 3 4
1 2 3 4
1 2 3 4
shifts: 0
---
in:
4 3 2 1
out:
3 4 2 1
2 3 4 1
1 2 3 4
shifts: 6
---
in:
7
out:
shifts: 0
```

<!-- explain -->
**Teori.** Banyaknya geseran sama dengan banyaknya pasangan yang urutannya salah. List terurut tidak punya satu pun (O(n) pekerjaan); list terbalik berisi n item punya n(n - 1)/2, karena itulah kasus terburuknya O(n²).

**Praktik.** Simpan item di `current` selagi item yang lebih besar bergeser ke kanan, lalu taruh di celah `j + 1`. Pakai `>`, bukan `>=`, agar item yang sama tetap pada urutannya dan pengurutannya stabil.
<!-- /task -->

<!-- task -->
## Papan peringkat

Baris pertama berisi banyaknya pemain n, lalu n baris `nama poin menit`. Cetak papan peringkatnya: poin terbanyak lebih dulu; jika poin sama, menit lebih sedikit lebih dulu; jika poin dan menit sama, berdasarkan nama A sampai Z. Cetak masing-masing sebagai `peringkat. nama poin`.

```python starter
n = int(input())
players = []
for _ in range(n):
    name, points, minutes = input().split()
    players.append((name, int(points), int(minutes)))
# tulis kodemu di sini
```

```python solution
n = int(input())
players = []
for _ in range(n):
    name, points, minutes = input().split()
    players.append((name, int(points), int(minutes)))
ranked = sorted(players, key=lambda p: (-p[1], p[2], p[0]))
for i, (name, points, _) in enumerate(ranked, start=1):
    print(f"{i}. {name} {points}")
```

```tests
in:
4
Sari 30 12
Budi 45 20
Ana 30 10
Dewi 45 20
out:
1. Budi 45
2. Dewi 45
3. Ana 30
4. Sari 30
---
in:
1
Eko 0 5
out:
1. Eko 0
---
in:
3
Citra 10 5
Bayu 10 5
Adi 10 5
out:
1. Adi 10
2. Bayu 10
3. Citra 10
```

<!-- explain -->
**Teori.** Kunci tuple membandingkan elemen pertamanya, lalu elemen berikutnya jika seri, jadi satu kali pengurutan menangani ketiga aturan. Menegatifkan poin mengurutkannya dari besar ke kecil sementara menit dan nama tetap dari kecil ke besar.

**Praktik.** `key=lambda p: (-p[1], p[2], p[0])` menggantikan tiga perbandingan bertingkat, dan `enumerate(..., start=1)` memberi nomor peringkat mulai dari 1.
<!-- /task -->
