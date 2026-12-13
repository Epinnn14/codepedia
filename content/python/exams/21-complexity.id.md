---
title: Ujian: Seberapa cepat? Notasi Big O
---

<!-- quiz -->
1. Sebuah fungsi punya loop atas n item dengan loop lain atas n item yang sama di dalamnya. Berapa Big O-nya?
   - [ ] O(n)
   - [x] O(n²)
   - [ ] O(2n)
   > Loop dalam berjalan n kali untuk setiap n langkah loop luar: n × n.
2. Operasi mana yang rata-rata O(1)?
   - [ ] `x in a_list`
   - [x] `key in a_dict`
   - [ ] `max(a_list)`
   > Dict menemukan kunci lewat hash-nya; dua yang lain melihat setiap item.
3. Program O(n) butuh 2 detik untuk 1 juta item. Kira-kira berapa lama untuk 3 juta?
   - [ ] 2 detik
   - [x] 6 detik
   - [ ] 18 detik
   > Waktu linear tumbuh sebanding dengan n: item tiga kali lipat, waktu tiga kali lipat.
4. Mengapa mengubah list menjadi set sebelum memeriksa banyak nilai terhadapnya?
   - [ ] Set menjaga urutan item
   - [x] Membuat set butuh satu kali lewat, lalu setiap pemeriksaan O(1), bukan O(n)
   - [ ] Set memakai memori lebih sedikit
   > Membayar O(n) sekali untuk menghemat O(n) di setiap pencarian adalah pertukaran klasik memori dengan waktu.
<!-- /quiz -->

<!-- task -->
## Duplikat, dengan cepat

Baris pertama berisi angka-angka dipisah spasi. Cetak angka yang muncul lebih dari sekali, masing-masing sekali, sesuai urutan kemunculan **kedua**-nya, dipisah spasi, atau `none`. Pakai set agar program tetap O(n), bahkan untuk sejuta angka.

```python starter
numbers = input().split()
# tulis kodemu di sini
```

```python solution
numbers = input().split()
seen, reported, out = set(), set(), []
for x in numbers:
    if x in seen and x not in reported:
        out.append(x)
        reported.add(x)
    seen.add(x)
print(" ".join(out) if out else "none")
```

```tests
in:
4 7 4 2 7 4 9
out:
4 7
---
in:
1 2 3
out:
none
---
in:
5 5 5 5
out:
5
---
in:
3 1 2 1 3
out:
1 3
```

<!-- explain -->
**Teori.** Memeriksa `x in numbers[:i]` di dalam loop akan membuatnya O(n²). Set menjawab "sudah pernah terlihat?" dalam O(1), jadi seluruh program cukup satu kali lewat: O(n).

**Praktik.** Dua set mengerjakannya: `seen` untuk setiap nilai yang sudah ditemui, `reported` agar nilai yang sudah dicetak tidak dicetak lagi pada kemunculan ketiganya.
<!-- /task -->

<!-- task -->
## Dua angka yang jumlahnya pas

Baris pertama berisi angka-angka dipisah spasi, baris kedua sebuah target. Cetak posisi (mulai 0) dari pasangan **posisi berbeda** pertama yang angkanya berjumlah sama dengan target, sebagai `i j` dengan `i < j`; "pertama" berarti `j` terkecil, dan untuk `j` itu `i` terkecil. Cetak `none` jika tidak ada pasangan seperti itu. Kerjakan dalam satu kali lewat dengan dictionary dari nilai ke posisi pertamanya.

```python starter
numbers = [int(x) for x in input().split()]
target = int(input())
# tulis kodemu di sini
```

```python solution
numbers = [int(x) for x in input().split()]
target = int(input())
first = {}
for j, x in enumerate(numbers):
    if target - x in first:
        print(first[target - x], j)
        break
    first.setdefault(x, j)
else:
    print("none")
```

```tests
in:
2 7 11 15
9
out:
0 1
---
in:
3 2 4
6
out:
1 2
---
in:
1 2 3
7
out:
none
---
in:
5 5 1
10
out:
0 1
---
in:
1 4 4 2 3
5
out:
0 1
```

<!-- explain -->
**Teori.** Mencoba setiap pasangan itu O(n²). Untuk setiap angka kamu cukup tahu apakah `target - x` sudah muncul sebelumnya, dan dictionary menjawabnya dalam O(1): satu kali lewat, O(n).

**Praktik.** Periksa sebelum menyimpan, agar sebuah angka tidak dipasangkan dengan dirinya sendiri. `setdefault` menyimpan posisi pertama setiap nilai, yang memberi `i` terkecil. `else` pada loop `for` hanya berjalan jika loop tidak di-`break`.
<!-- /task -->
