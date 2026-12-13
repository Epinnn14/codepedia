---
title: Ujian: Stack, queue, dan heap
---

<!-- quiz -->
1. Sebuah queue menerima A, B, C berurutan. Apa yang dikembalikan pengambilan kedua?
   - [ ] A
   - [x] B
   - [ ] C
   > Pertama masuk, pertama keluar: A keluar lebih dulu, lalu B.
2. Struktur mana yang memberi "batalkan aksi terakhir"?
   - [x] Stack
   - [ ] Queue
   - [ ] Set
   > Aksi terakhir ada di puncak stack dan diambil lebih dulu.
3. Setelah `heappush` 5, 1, 8, 3 ke heap kosong `h`, berapa `h[0]`?
   - [ ] 5
   - [x] 1
   - [ ] 3
   > Heap selalu menyimpan item terkecilnya di indeks 0; sisanya tidak sepenuhnya terurut.
4. Bagaimana mendapat item terbesar lebih dulu dari `heapq`?
   - [x] Masukkan nilai yang dinegatifkan dan negatifkan lagi saat mengambil
   - [ ] Panggil `heapq.reverse()`
   - [ ] Pakai `heappop(h, -1)`
   > `heapq` hanya min-heap; angka terbesar menjadi negatif terkecil.
<!-- /quiz -->

<!-- task -->
## Pemeriksa kurung

Setiap baris input adalah satu potong teks (baca sampai input habis). Untuk setiap baris cetak `ok` jika kurung `()`, `[]`, dan `{}` seimbang dan bersarang dengan benar, selain itu `error at P`, dengan P posisi (mulai 0) kurung tutup pertama yang tidak punya pasangan buka, atau panjang baris jika masih ada kurung terbuka di akhir.

```python starter
import sys

PAIRS = {")": "(", "]": "[", "}": "{"}
for line in sys.stdin.read().splitlines():
    # tulis kodemu di sini
    pass
```

```python solution
import sys

PAIRS = {")": "(", "]": "[", "}": "{"}
for line in sys.stdin.read().splitlines():
    stack = []
    error = None
    for i, ch in enumerate(line):
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                error = i
                break
    if error is None and stack:
        error = len(line)
    print("ok" if error is None else f"error at {error}")
```

```tests
in:
(a[1] + b) * {c}
(]
((x)
f(g(h()))
)
out:
ok
error at 1
error at 4
ok
error at 0
---
in:
no brackets here
[{()}]
{[}]
out:
ok
ok
error at 2
---
in:
print(len([1, 2]))
{"a": [1, 2}
out:
ok
error at 11
```

<!-- explain -->
**Teori.** Kurung yang paling akhir dibuka harus ditutup lebih dulu: terakhir masuk, pertama keluar, sebuah stack. Apa pun yang masih ada di stack di akhir tidak pernah ditutup.

**Praktik.** `stack.pop()` sekaligus menghapus dan mengembalikan puncaknya, jadi perbandingan memeriksa pasangannya dalam satu langkah. Uji `not stack` lebih dulu, atau pop dari list kosong akan memunculkan error pada `)` yang nyasar.
<!-- /task -->

<!-- task -->
## Meja bantuan

Setiap baris adalah perintah sampai input habis: `arrive NAMA PRIORITAS` menambah pelanggan (prioritas 1 paling mendesak), `serve` melayani pelanggan paling mendesak, dan di antara prioritas yang sama yang datang lebih dulu. Untuk setiap `serve` cetak `serving NAMA`, atau `nobody waiting`. Di akhir cetak `waiting: N`.

```python starter
import heapq
import sys

heap = []
arrival = 0
for line in sys.stdin.read().splitlines():
    # tulis kodemu di sini
    pass
```

```python solution
import heapq
import sys

heap = []
arrival = 0
for line in sys.stdin.read().splitlines():
    parts = line.split()
    if parts[0] == "arrive":
        heapq.heappush(heap, (int(parts[2]), arrival, parts[1]))
        arrival += 1
    elif heap:
        print("serving", heapq.heappop(heap)[2])
    else:
        print("nobody waiting")
print("waiting:", len(heap))
```

```tests
in:
arrive Ana 3
arrive Budi 1
arrive Citra 3
serve
serve
arrive Dewi 2
serve
out:
serving Budi
serving Ana
serving Dewi
waiting: 1
---
in:
serve
arrive Eko 5
out:
nobody waiting
waiting: 1
---
in:
arrive Zed 2
arrive Amir 2
serve
serve
serve
out:
serving Zed
serving Amir
nobody waiting
waiting: 0
```

<!-- explain -->
**Teori.** Heap mengembalikan item terkecil dalam O(log n). Memasukkan `(prioritas, kedatangan, nama)` membuat yang seri jatuh ke nomor kedatangan, jadi prioritas yang sama dilayani sesuai siapa yang datang lebih dulu.

**Praktik.** Penghitung kedatangan itu penting: tanpanya, dua pelanggan dengan prioritas sama akan dibandingkan berdasarkan nama, dan Zed harus menunggu di belakang Amir padahal ia datang lebih dulu.
<!-- /task -->
