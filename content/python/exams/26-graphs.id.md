---
title: Ujian: Graf: BFS dan DFS
---

<!-- quiz -->
1. Bagaimana graf biasanya disimpan di Python?
   - [x] Dictionary dari setiap node ke list tetangganya
   - [ ] Satu string panjang
   - [ ] List node yang terurut
   > Adjacency list memberi tetangga node mana pun dalam O(1).
2. BFS dari A pada graf A–B, A–C, B–D, C–D, D–E. Berapa edge jalur terpendek ke E?
   - [ ] 2
   - [x] 3
   - [ ] 4
   > A ke B (atau C), lalu D, lalu E: tiga edge.
3. DFS cocok untuk apa?
   - [x] Menemukan semua yang bisa dicapai, kelompok, dan siklus
   - [ ] Edge paling sedikit antara dua node
   - [ ] Mengurutkan node
   > DFS masuk dalam lebih dulu, jadi jalur pertama yang ditemukannya belum tentu terpendek; untuk itu pakai BFS.
4. Jalan punya panjang dalam kilometer. Algoritma mana yang menemukan jarak terpendek?
   - [ ] BFS
   - [ ] DFS
   - [x] Dijkstra
   > BFS menghitung edge, bukan kilometer. Dijkstra memakai heap untuk selalu memperluas node terdekat lebih dulu.
<!-- /quiz -->

<!-- task -->
## Transit paling sedikit

Baris pertama berisi banyaknya koneksi langsung m, lalu m baris `A B` (setiap koneksi berlaku dua arah), lalu satu baris `AWAL TUJUAN`. Cetak rute dengan koneksi paling sedikit sebagai nama stasiun digabung ` -> `, atau `no route`. Jika beberapa rute sama pendeknya, kunjungi tetangga sesuai urutan koneksinya dituliskan.

```python starter
from collections import deque

m = int(input())
graph = {}
for _ in range(m):
    a, b = input().split()
    graph.setdefault(a, []).append(b)
    graph.setdefault(b, []).append(a)
start, goal = input().split()
# tulis kodemu di sini
```

```python solution
from collections import deque

m = int(input())
graph = {}
for _ in range(m):
    a, b = input().split()
    graph.setdefault(a, []).append(b)
    graph.setdefault(b, []).append(a)
start, goal = input().split()
came_from = {start: None}
queue = deque([start])
while queue:
    node = queue.popleft()
    if node == goal:
        break
    for nxt in graph.get(node, []):
        if nxt not in came_from:
            came_from[nxt] = node
            queue.append(nxt)
if goal not in came_from:
    print("no route")
else:
    path = []
    while goal is not None:
        path.append(goal)
        goal = came_from[goal]
    print(" -> ".join(reversed(path)))
```

```tests
in:
6
Bogor Depok
Depok Manggarai
Manggarai Sudirman
Bogor Citayam
Citayam Manggarai
Sudirman Tanahabang
Bogor Tanahabang
out:
Bogor -> Depok -> Manggarai -> Sudirman -> Tanahabang
---
in:
2
A B
C D
A D
out:
no route
---
in:
1
X Y
X X
out:
X
---
in:
4
A B
A C
B D
C D
A D
out:
A -> B -> D
```

<!-- explain -->
**Teori.** BFS mencapai setiap stasiun pertama kali lewat koneksi paling sedikit, karena menjelajah lingkaran demi lingkaran dengan queue. Mengingat dari mana setiap stasiun dicapai memungkinkanmu menyusun ulang rute mundur dari tujuan.

**Praktik.** Tandai stasiun saat masuk queue (di `came_from`), bukan saat keluar, atau ia bisa masuk queue dua kali. Pakai `graph.get(node, [])` agar stasiun tanpa koneksi tidak memunculkan `KeyError`.
<!-- /task -->

<!-- task -->
## Pulau di peta

Baris pertama berisi banyaknya baris; setiap baris berikutnya adalah string berisi `#` (daratan) dan `.` (air). Sel daratan yang bersentuhan di atas, bawah, kiri, atau kanan termasuk pulau yang sama. Cetak `islands: N` lalu `largest: S`, banyaknya sel di pulau terbesar (0 jika tidak ada).

```python starter
rows = int(input())
grid = [input() for _ in range(rows)]
# tulis kodemu di sini
```

```python solution
rows = int(input())
grid = [input() for _ in range(rows)]
seen = set()
sizes = []
for r in range(rows):
    for c in range(len(grid[r])):
        if grid[r][c] != "#" or (r, c) in seen:
            continue
        stack = [(r, c)]
        seen.add((r, c))
        size = 0
        while stack:
            y, x = stack.pop()
            size += 1
            for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= ny < rows and 0 <= nx < len(grid[ny]) and grid[ny][nx] == "#" and (ny, nx) not in seen:
                    seen.add((ny, nx))
                    stack.append((ny, nx))
        sizes.append(size)
print("islands:", len(sizes))
print("largest:", max(sizes, default=0))
```

```tests
in:
4
##..#
#...#
..#..
.###.
out:
islands: 3
largest: 4
---
in:
2
...
...
out:
islands: 0
largest: 0
---
in:
3
#.#
.#.
#.#
out:
islands: 5
largest: 1
---
in:
1
#####
out:
islands: 1
largest: 5
```

<!-- explain -->
**Teori.** Grid adalah graf: setiap sel daratan adalah node, dan tetangga daratannya adalah edge-nya. Setiap DFS (atau BFS) yang dimulai dari sel daratan yang belum terlihat menjelajah tepat satu pulau, jadi banyaknya pencarian adalah banyaknya pulau.

**Praktik.** Stack eksplisit menghindari batas rekursi Python pada peta besar. Periksa batas tepi sebelum mengindeks, dan `max(sizes, default=0)` menangani peta tanpa daratan.
<!-- /task -->
