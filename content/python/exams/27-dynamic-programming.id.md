---
title: Ujian: Rekursi dan dynamic programming
---

<!-- quiz -->
1. Dua sifat apa yang membuat sebuah masalah cocok untuk dynamic programming?
   - [x] Submasalah yang tumpang tindih dan jawaban terbaik yang dibangun dari jawaban terbaik masalah yang lebih kecil
   - [ ] Input terurut dan tanpa duplikat
   - [ ] Graf dan queue
   > Jika masalah-masalah kecil berulang, mengingat jawabannya menghemat pekerjaan yang berulang.
2. Apa yang dilakukan `@lru_cache(maxsize=None)` pada sebuah fungsi?
   - [x] Mengingat hasil untuk setiap argumen dan mengembalikannya di panggilan berikutnya
   - [ ] Menjalankannya secara paralel
   - [ ] Membatasinya ke satu panggilan
   > Itu memoization yang dikerjakan untukmu; argumennya harus bisa di-hash.
3. Di tabel untuk "cara menaiki n anak tangga dengan 1 atau 2 langkah", `table[i]` dibangun dari isian mana?
   - [ ] `table[i + 1]` and `table[i + 2]`
   - [x] `table[i - 1]` and `table[i - 2]`
   - [ ] `table[0]` only
   > Langkah terakhir ke anak tangga i datang dari anak tangga i - 1 atau i - 2.
4. Koin 1, 5, 6 dan jumlah 10. Apa hasil greedy (koin terbesar lebih dulu), dan apa yang terbaik?
   - [x] Greedy 5 koin (6 + 1 + 1 + 1 + 1), terbaik 2 (5 + 5)
   - [ ] Keduanya 2
   - [ ] Greedy 2, terbaik 5
   > Mengambil 6 lebih dulu menyisakan 4, yang hanya bisa dibentuk dengan koin 1. Dynamic programming mencoba setiap koin di setiap jumlah.
<!-- /quiz -->

<!-- task -->
## Jalur melewati grid

Baris pertama berisi banyaknya baris; setiap baris berikutnya adalah string berisi `.` (terbuka) dan `#` (terhalang). Mulai dari sel kiri atas dan hanya bergerak ke kanan atau ke bawah, hitung banyaknya jalur ke sel kanan bawah. Cetak hitungannya (0 jika sel awal atau akhir terhalang).

```python starter
rows = int(input())
grid = [input() for _ in range(rows)]
# tulis kodemu di sini
```

```python solution
rows = int(input())
grid = [input() for _ in range(rows)]
cols = len(grid[0])
ways = [[0] * cols for _ in range(rows)]
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == "#":
            continue
        if r == 0 and c == 0:
            ways[r][c] = 1
        else:
            ways[r][c] = (ways[r - 1][c] if r else 0) + (ways[r][c - 1] if c else 0)
print(ways[-1][-1])
```

```tests
in:
3
...
...
...
out:
6
---
in:
3
...
.#.
...
out:
2
---
in:
2
.#
#.
out:
0
---
in:
1
.....
out:
1
---
in:
4
....
.#..
...#
#...
out:
3
```

<!-- explain -->
**Teori.** Sebuah sel hanya bisa dimasuki dari atas atau dari kiri, jadi banyaknya jalur ke sel itu adalah jumlah keduanya. Mengisi tabel baris demi baris berarti keduanya sudah siap saat dibutuhkan: O(baris × kolom), bukan mencoba setiap jalur yang tumbuh eksponensial.

**Praktik.** Biarkan sel terhalang bernilai 0 agar tidak menambah apa pun. Tangani baris atas dan kolom kiri dengan hati-hati: `ways[r - 1]` dengan `r == 0` di Python akan melompat ke baris terakhir.
<!-- /task -->

<!-- task -->
## Koin paling sedikit

Baris pertama berisi nilai-nilai koin, baris kedua jumlahnya. Cetak koin paling sedikit yang membentuk jumlah itu dengan tepat (setiap koin boleh dipakai berapa kali pun), lalu koin yang dipakai dari terbesar ke terkecil dipisah spasi; cetak `impossible` jika tidak bisa, dan `0` saja untuk jumlah 0. Jika beberapa kumpulan sama sedikitnya, pilih yang ditemukan dengan mencoba koin sesuai urutan yang diberikan.

```python starter
coins = [int(x) for x in input().split()]
amount = int(input())
# tulis kodemu di sini
```

```python solution
coins = [int(x) for x in input().split()]
amount = int(input())
INF = float("inf")
best = [0] + [INF] * amount
last = [0] * (amount + 1)
for a in range(1, amount + 1):
    for c in coins:
        if c <= a and best[a - c] + 1 < best[a]:
            best[a] = best[a - c] + 1
            last[a] = c
if best[amount] == INF:
    print("impossible")
else:
    print(best[amount])
    used = []
    while amount > 0:
        used.append(last[amount])
        amount -= last[amount]
    if used:
        print(" ".join(map(str, sorted(used, reverse=True))))
```

```tests
in:
1 3 4
6
out:
2
3 3
---
in:
100 200 500 1000
1800
out:
4
1000 500 200 100
---
in:
5 10
3
out:
impossible
---
in:
1 5 6
10
out:
2
5 5
---
in:
2
0
out:
0
```

<!-- explain -->
**Teori.** `best[a]` adalah koin paling sedikit untuk jumlah `a`, dan koin terakhir yang dipakai pasti salah satu koin, jadi `best[a] = 1 + min(best[a - c])`. Setiap jumlah diselesaikan sekali dari yang lebih kecil: O(jumlah × koin).

**Praktik.** Simpan koin yang memberi jawaban terbaik di `last`; berjalan mundur dari jumlahnya dengan itu menyusun ulang koin yang sebenarnya, sama seperti BFS menyusun ulang jalur.
<!-- /task -->
