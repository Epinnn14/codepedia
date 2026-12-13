---
title: Ujian: Pencarian: linear dan biner
---

<!-- quiz -->
1. Binary search pada `[2, 5, 8, 12, 16, 23, 38]` untuk 23 pertama kali melihat nilai apa?
   - [ ] 2
   - [x] 12
   - [ ] 23
   > `mid = (0 + 6) // 2 = 3`, dan posisi 3 berisi 12; lalu pencarian berlanjut ke kanan.
2. Apa yang terjadi jika binary search dijalankan pada list yang tidak terurut?
   - [ ] Python memunculkan error
   - [x] Ia bisa memberi jawaban salah tanpa error apa pun
   - [ ] Ia mengurutkan list lebih dulu
   > Tidak ada yang memeriksa urutannya; pembagian dua itu membuang separuh yang berisi target.
3. Kondisi loop mana yang benar jika `lo` dan `hi` sama-sama posisi yang mungkin berisi target?
   - [ ] `while lo < hi`
   - [x] `while lo <= hi`
   - [ ] `while hi - lo > 1`
   > Ketika `lo == hi` masih ada satu posisi yang harus diperiksa.
4. `bisect_right([1, 3, 3, 3, 7], 3)` mengembalikan apa?
   - [ ] 1
   - [ ] 3
   - [x] 4
   > Posisi setelah 3 yang terakhir: ada 4 nilai yang 3 atau lebih kecil.
<!-- /quiz -->

<!-- task -->
## Binary search, dihitung

Baris pertama berisi list angka yang terurut, baris kedua angka yang dicari. Tulis binary search sendiri (tanpa `bisect`, `in`, atau `index`) dengan `mid = (lo + hi) // 2`. Cetak `found at P after K comparisons` atau `not found after K comparisons`, dengan satu perbandingan berarti satu kali melihat `items[mid]`.

```python starter
items = [int(x) for x in input().split()]
target = int(input())
# tulis kodemu di sini
```

```python solution
items = [int(x) for x in input().split()]
target = int(input())
lo, hi, k = 0, len(items) - 1, 0
while lo <= hi:
    mid = (lo + hi) // 2
    k += 1
    if items[mid] == target:
        print(f"found at {mid} after {k} comparisons")
        break
    if items[mid] < target:
        lo = mid + 1
    else:
        hi = mid - 1
else:
    print(f"not found after {k} comparisons")
```

```tests
in:
3 8 12 19 25 31 40 52
40
out:
found at 6 after 3 comparisons
---
in:
3 8 12 19 25 31 40 52
20
out:
not found after 3 comparisons
---
in:
7
7
out:
found at 0 after 1 comparisons
---
in:
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
1
out:
found at 0 after 4 comparisons
---
in:
10 20
30
out:
not found after 2 comparisons
```

<!-- explain -->
**Teori.** Setiap perbandingan membagi dua rentang dari `lo` ke `hi`, jadi 16 item butuh paling banyak 5 perbandingan. Pencarian selesai ketika rentangnya kosong, `lo > hi`.

**Praktik.** Hitung tepat setelah menghitung `mid`, sebelum membandingkan. Pindah ke `mid + 1` atau `mid - 1`, jangan ke `mid`, dan pakai `else` pada loop untuk "tidak ketemu".
<!-- /task -->

<!-- task -->
## Rentang huruf mutu

Baris pertama berisi nilai-nilai dipisah spasi. Dengan `bisect`, cetak huruf mutu setiap nilai dipisah spasi: di bawah 50 `E`, mulai 50 `D`, mulai 65 `C`, mulai 75 `B`, mulai 85 `A`. Lalu cetak `A: n`, banyaknya nilai A.

```python starter
from bisect import bisect_right

scores = [int(x) for x in input().split()]
LIMITS = [50, 65, 75, 85]
LETTERS = "EDCBA"
# tulis kodemu di sini
```

```python solution
from bisect import bisect_right

scores = [int(x) for x in input().split()]
LIMITS = [50, 65, 75, 85]
LETTERS = "EDCBA"
grades = [LETTERS[bisect_right(LIMITS, s)] for s in scores]
print(" ".join(grades))
print("A:", grades.count("A"))
```

```tests
in:
49 50 64 65 74 75 84 85 100
out:
E D D C C B B A A
A: 2
---
in:
90 91
out:
A A
A: 2
---
in:
0
out:
E
A: 0
```

<!-- explain -->
**Teori.** `bisect_right(LIMITS, s)` menghitung berapa batas yang sama dengan atau di bawah `s`: 0 untuk nilai di bawah 50, 4 untuk 85 ke atas. Hitungan itu tepat posisi hurufnya, ditemukan dalam O(log k) tanpa rangkaian `if`.

**Praktik.** Pakai `bisect_right`, bukan `bisect_left`, agar nilai yang sama dengan batas (50, 65, ...) naik ke rentang yang lebih tinggi.
<!-- /task -->
