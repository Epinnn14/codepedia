---
title: Graf: BFS dan DFS
level: dsa
minutes: 30
summary: Graf sebagai dictionary berisi tetangga, breadth-first search untuk langkah paling sedikit antara dua tempat, depth-first search untuk menjelajah semua yang bisa dicapai, dan grid sebagai graf.
---

## Graf adalah benda dan hubungannya

**Graf** punya **node** (tempat, orang, halaman web) dan **edge** di antaranya (jalan, pertemanan, tautan). Di Python cara yang umum untuk menyimpannya adalah **adjacency list**: dictionary dari setiap node ke list tetangganya.

```python run
jalan = {
    "Home":    ["Market", "School"],
    "Market":  ["Home", "Station", "Park"],
    "School":  ["Home", "Park"],
    "Park":    ["Market", "School", "Library"],
    "Station": ["Market"],
    "Library": ["Park"],
}
print("tetangga Park:", jalan["Park"])
print("jalan:", sum(len(v) for v in jalan.values()) // 2)
```
```output
tetangga Park: ['Market', 'School', 'Library']
jalan: 6
```

Di sini setiap jalan berlaku dua arah, jadi masing-masing muncul dua kali. Dalam graf **berarah**, seperti "mengikuti" di media sosial, sebuah edge hanya berlaku satu arah.

## Breadth-first search

**Breadth-first search** (BFS) menjelajah per lingkaran: pertama semua tetangga titik awal, lalu tetangga mereka, dan seterusnya. BFS memakai queue, dan set berisi node yang sudah terlihat agar tidak pernah mengunjungi node dua kali. Karena berjalan lingkaran demi lingkaran, pertama kali ia mencapai sebuah node adalah lewat **edge paling sedikit**.

<!-- diagram: bfs -->

```python run
from collections import deque

jalan = {
    "Home": ["Market", "School"], "Market": ["Home", "Station", "Park"],
    "School": ["Home", "Park"], "Park": ["Market", "School", "Library"],
    "Station": ["Market"], "Library": ["Park"],
}

def bfs(graf, awal):
    jarak = {awal: 0}
    queue = deque([awal])
    while queue:
        node = queue.popleft()
        for berikut in graf[node]:
            if berikut not in jarak:         # belum terlihat
                jarak[berikut] = jarak[node] + 1
                queue.append(berikut)
    return jarak

print(bfs(jalan, "Home"))
```
```output
{'Home': 0, 'Market': 1, 'School': 1, 'Station': 2, 'Park': 2, 'Library': 3}
```

Jalankan per langkah dan perhatikan queue-nya: node keluar dari depan sesuai urutan ditemukan, satu lingkaran demi satu lingkaran.

## Jalur terpendeknya

Untuk mendapatkan rutenya, bukan hanya panjangnya, ingat dari mana kamu datang untuk setiap node, lalu berjalan mundur dari tujuan.

```python run
from collections import deque

jalan = {
    "Home": ["Market", "School"], "Market": ["Home", "Station", "Park"],
    "School": ["Home", "Park"], "Park": ["Market", "School", "Library"],
    "Station": ["Market"], "Library": ["Park"],
}

def jalur_terpendek(graf, awal, tujuan):
    asal = {awal: None}
    queue = deque([awal])
    while queue:
        node = queue.popleft()
        if node == tujuan:
            break
        for berikut in graf[node]:
            if berikut not in asal:
                asal[berikut] = node
                queue.append(berikut)
    if tujuan not in asal:
        return None                      # tidak terjangkau
    jalur = []
    while tujuan is not None:
        jalur.append(tujuan)
        tujuan = asal[tujuan]
    return jalur[::-1]

print(jalur_terpendek(jalan, "Home", "Library"))
print(jalur_terpendek(jalan, "Station", "School"))
```
```output
['Home', 'Market', 'Park', 'Library']
['Station', 'Market', 'Home', 'School']
```

BFS itu O(V + E): setiap node (V) masuk queue sekali dan setiap edge (E) dilihat sekali. Ketika edge punya panjang berbeda, seperti kilometer, edge paling sedikit belum tentu jarak terpendek; algoritma Dijkstra menangani itu dengan heap, bukan queue.

## Depth-first search

**Depth-first search** (DFS) mengikuti satu jalur sejauh mungkin sebelum mundur, seperti menjelajah labirin dengan satu tangan di dinding. Ditulis dengan rekursi, call stack mengingat ke mana harus mundur. DFS menjawab "apa saja yang bisa kucapai?" dan "apakah ada siklus?", dan mengunjungi semuanya dengan O(V + E) yang sama.

```python run
teman = {
    "Ana": ["Budi"], "Budi": ["Ana", "Citra"], "Citra": ["Budi"],
    "Dewi": ["Eko"], "Eko": ["Dewi"], "Fajar": [],
}

def dfs(graf, node, terlihat):
    terlihat.add(node)
    for berikut in graf[node]:
        if berikut not in terlihat:
            dfs(graf, berikut, terlihat)
    return terlihat

kelompok = []
selesai = set()
for orang in teman:
    if orang not in selesai:
        grup = dfs(teman, orang, set())
        selesai |= grup
        kelompok.append(sorted(grup))
print(kelompok)
```
```output
[['Ana', 'Budi', 'Citra'], ['Dewi', 'Eko'], ['Fajar']]
```

Setiap kelompok yang terpisah disebut **connected component**. Grid, seperti labirin atau peta piksel, juga graf: tetangga setiap sel adalah sel di atas, bawah, kiri, dan kanannya, dan BFS di atasnya menemukan jalan terpendek melewati labirin.

<!-- quiz -->
1. Mengapa BFS menemukan jalur dengan edge paling sedikit?
   - [x] Ia menjelajah lingkaran demi lingkaran, jadi mencapai setiap node pertama kali lewat edge paling sedikit
   - [ ] Ia mencoba setiap jalur yang mungkin dan menyimpan yang terpendek
   - [ ] Ia selalu memilih tetangga dengan nama terkecil
   > Node keluar dari queue sesuai urutan jaraknya dari titik awal.
2. Untuk apa set berisi node yang sudah terlihat?
   - [ ] Untuk mengurutkan hasilnya
   - [x] Agar tidak ada node yang dikunjungi dua kali, yang juga mencegah loop tanpa akhir di sekitar siklus
   - [ ] Untuk menyimpan edge-nya
   > Tanpanya, dua tetangga yang saling menunjuk akan membuat pencarian bolak-balik selamanya.
3. Struktur data apa yang menggerakkan BFS?
   - [x] Queue
   - [ ] Stack
   - [ ] Heap
   > Pertama masuk, pertama keluar menjaga lingkarannya tetap berurutan. DFS memakai stack, sering kali call stack lewat rekursi.
4. Sebuah graf punya 1 000 node dan 5 000 edge. Kira-kira seberapa banyak pekerjaan BFS?
   - [ ] 1 000 × 5 000 langkah
   - [x] Sekitar 1 000 + 5 000 langkah
   - [ ] 1 000² langkah
   > O(V + E): setiap node dan setiap edge ditangani sekali.
<!-- /quiz -->
