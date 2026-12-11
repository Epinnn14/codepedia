---
title: Ujian: List, array, dan tuple
---

<!-- quiz -->
1. Berapa `nums[-1]` untuk `nums = [4, 8, 15]`?
   - [ ] 4
   - [x] 15
   - [ ] `IndexError`
   > Indeks negatif dihitung dari belakang; -1 adalah item terakhir.
2. Apa beda `sorted(nums)` dan `nums.sort()`?
   - [ ] Tidak ada
   - [x] `sorted` mengembalikan list baru; `.sort()` mengubah list itu dan mengembalikan `None`
   - [ ] `.sort()` hanya untuk string
   > Menulis `nums = nums.sort()` adalah bug klasik: `nums` menjadi `None`.
3. Mengapa memakai tuple alih-alih list untuk titik `(x, y)`?
   - [ ] Tuple lebih cepat diurutkan
   - [x] Rekaman tetap yang tidak boleh berubah, dan bisa menjadi kunci dict
   - [ ] List tidak bisa menyimpan angka
   > Tuple bersifat immutable dan hashable, jadi cocok untuk rekaman tetap dan kunci dictionary.
4. Apa hasil `[x * 2 for x in range(4) if x % 2]`?
   - [ ] `[0, 4]`
   - [x] `[2, 6]`
   - [ ] `[0, 2, 4, 6]`
   > Filternya menyimpan `x` ganjil (1 dan 3) lalu menggandakannya.
<!-- /quiz -->

<!-- task -->
## Terbesar kedua

Baca bilangan bulat dalam satu baris lalu cetak nilai terbesar kedua yang **berbeda**. Jika tidak ada nilai seperti itu (semua angka sama, atau hanya satu angka), cetak `none`.

```python starter
nums = list(map(int, input().split()))
# tulis kodemu di sini
```

```python solution
nums = list(map(int, input().split()))
distinct = sorted(set(nums), reverse=True)
print(distinct[1] if len(distinct) >= 2 else "none")
```

```tests
in:
3 9 4 9 7
out:
7
---
in:
5 5 5
out:
none
---
in:
42
out:
none
---
in:
-1 -5 -3
out:
-3
---
in:
1 2
out:
1
```

<!-- explain -->
**Teori.** `set(...)` membuang duplikat, dan `sorted(..., reverse=True)` mengurutkan dari terbesar ke terkecil, sehingga indeks 1 adalah nilai berbeda terbesar kedua. `len` memberi tahu apakah indeks itu ada.

**Praktik.** `sorted(nums)[-2]` gagal pada `3 9 4 9 7`: hasilnya 9 lagi karena ada duplikat. Selalu periksa panjangnya sebelum mengakses indeks, atau kamu mendapat `IndexError` untuk input pendek.
<!-- /task -->

<!-- task -->
## Memutar list

Baris pertama berisi item (kata dipisah spasi), baris kedua bilangan bulat `k`. Putar list sebanyak `k` langkah ke kanan (item terakhir pindah ke depan) lalu cetak, dipisah spasi. `k` bisa lebih besar dari panjang list atau 0.

```python starter
items = input().split()
k = int(input())
# tulis kodemu di sini
```

```python solution
items = input().split()
k = int(input())
k %= len(items)
rotated = items[-k:] + items[:-k]
print(" ".join(rotated))
```

```tests
in:
a b c d e
2
out:
d e a b c
---
in:
a b c
0
out:
a b c
---
in:
a b c
3
out:
a b c
---
in:
1 2 3 4
5
out:
4 1 2 3
---
in:
x
7
out:
x
```

<!-- explain -->
**Teori.** Slicing membuat list baru: `items[-k:]` adalah `k` item terakhir dan `items[:-k]` semua sebelumnya. `k % len(items)` memperkecil `k` berapa pun menjadi putaran antara 0 dan panjang list dikurangi satu.

**Praktik.** Perkecil `k` lebih dulu. Tanpa `k %= len(items)`, memutar 4 item sebanyak 5 menghasilkan `items[-5:]` (seluruh list) ditambah `items[:-5]` (kosong): tidak berputar sama sekali, padahal seharusnya satu langkah. Dengan `k = 0` rumusnya tetap benar, karena `items[-0:]` adalah seluruh list dan `items[:-0]` kosong. `collections.deque.rotate(k)` melakukan hal yang sama secara langsung.
<!-- /task -->
