---
title: Stack, queue, dan heap
level: dsa
minutes: 25
summary: Stack (terakhir masuk, pertama keluar) dengan list, queue (pertama masuk, pertama keluar) dengan deque, memeriksa kurung dengan stack, dan selalu mendapat item terkecil lebih dulu dengan heapq.
---

## Stack: terakhir masuk, pertama keluar

**Stack** seperti tumpukan piring: kamu menaruh di atas dan mengambil dari atas. Item terakhir yang masuk adalah yang pertama keluar (LIFO). List Python adalah stack yang baik, karena `append` dan `pop` di ujung belakang O(1).

```python run
riwayat = []
for halaman in ["beranda", "produk", "keranjang"]:
    riwayat.append(halaman)        # push
    print("buka", halaman, riwayat)

print("kembali dari", riwayat.pop())   # pop: yang terbaru lebih dulu
print("kembali dari", riwayat.pop())
print("sekarang di", riwayat[-1])      # intip tanpa menghapus
```
```output
buka beranda ['beranda']
buka produk ['beranda', 'produk']
buka keranjang ['beranda', 'produk', 'keranjang']
kembali dari keranjang
kembali dari produk
sekarang di beranda
```

Tombol Back di browser, Undo di editor, dan call stack yang menjalankan fungsimu semuanya bekerja seperti ini.

## Memeriksa kurung dengan stack

Kegunaan klasik: apakah kurung dalam sebuah ekspresi seimbang? Setiap kurung buka masuk ke stack; setiap kurung tutup harus cocok dengan yang paling atas.

```python run
PASANGAN = {")": "(", "]": "[", "}": "{"}

def seimbang(teks):
    stack = []
    for ch in teks:
        if ch in "([{":
            stack.append(ch)
        elif ch in PASANGAN:
            if not stack or stack.pop() != PASANGAN[ch]:
                return False
    return not stack               # tidak ada yang masih terbuka

for s in ["(a[1] + b) * {c}", "(]", "((x)", "f(g(h()))"]:
    print(f"{s!r:22} {seimbang(s)}")
```
```output
'(a[1] + b) * {c}'     True
'(]'                   False
'((x)'                 False
'f(g(h()))'            True
```

Jalankan per langkah dengan `"((x)"` dan lihat satu kurung buka tetap tertinggal di stack di akhir.

## Queue: pertama masuk, pertama keluar

**Queue** bekerja seperti antrean di loket: yang datang pertama dilayani pertama (FIFO). Menghapus dari depan list dengan `pop(0)` itu O(n), karena semua item lain bergeser satu tempat. `collections.deque` dibuat untuk ini: menambah dan menghapus di kedua ujung O(1).

```python run
from collections import deque

antrean = deque()
for pelanggan in ["Ana", "Budi", "Citra"]:
    antrean.append(pelanggan)      # masuk di belakang
print(antrean)

while antrean:
    print("melayani", antrean.popleft(), "| menunggu:", list(antrean))
```
```output
deque(['Ana', 'Budi', 'Citra'])
melayani Ana | menunggu: ['Budi', 'Citra']
melayani Budi | menunggu: ['Citra']
melayani Citra | menunggu: []
```

Queue menampung pekerjaan cetak, pesan antarprogram, dan tempat-tempat yang masih harus dikunjungi dalam breadth-first search, yang akan kamu temui di pelajaran graf.

## Heap: yang terkecil lebih dulu

Kadang urutan kedatangan tidak penting, hanya prioritas: rumah sakit menangani pasien paling darurat lebih dulu. **Heap** memberimu item terkecil dalam O(1) dan menambah atau menghapus item dalam O(log n). `heapq` di Python menyimpan heap di dalam list biasa.

```python run
import heapq

tugas = []
heapq.heappush(tugas, (3, "tulis laporan"))
heapq.heappush(tugas, (1, "perbaiki server"))
heapq.heappush(tugas, (2, "balas email"))
print("berikutnya:", tugas[0])            # yang terkecil selalu di indeks 0

while tugas:
    prioritas, nama = heapq.heappop(tugas)
    print(prioritas, nama)

print(heapq.nsmallest(3, [42, 7, 19, 3, 25, 11]))
```
```output
berikutnya: (1, 'perbaiki server')
1 perbaiki server
2 balas email
3 tulis laporan
[3, 7, 11]
```

Tuple dibandingkan berdasarkan elemen pertamanya, jadi pasangan `(prioritas, nama)` keluar sesuai urutan prioritas. Untuk "terbesar lebih dulu", masukkan prioritas negatif.

| Struktur | Tambah | Hapus | Python |
| --- | --- | --- | --- |
| stack | O(1) di atas | O(1) dari atas | `list.append`, `list.pop` |
| queue | O(1) di belakang | O(1) dari depan | `deque.append`, `deque.popleft` |
| heap | O(log n) | O(log n), terkecil lebih dulu | `heapq.heappush`, `heapq.heappop` |

<!-- quiz -->
1. Kamu push 1, 2, 3 ke stack lalu pop sekali. Apa yang keluar?
   - [ ] 1
   - [x] 3
   - [ ] 2
   > Terakhir masuk, pertama keluar: 3 di-push paling akhir.
2. Mengapa memakai `deque.popleft()` dan bukan `list.pop(0)` untuk queue?
   - [x] `pop(0)` menggeser semua item lain, O(n); `popleft` O(1)
   - [ ] `list.pop(0)` menghapus dari belakang
   - [ ] deque mengurutkan itemnya
   > List menyimpan itemnya berdampingan, jadi menghapus yang pertama menggeser semua sisanya.
3. Di pemeriksa kurung, apa arti stack yang tidak kosong di akhir?
   - [x] Ada kurung yang dibuka dan tidak pernah ditutup
   - [ ] Ada terlalu banyak kurung tutup
   - [ ] Teksnya seimbang
   > Setiap kurung buka menunggu di stack sampai pasangan tutupnya menghapusnya.
4. Apa yang dikembalikan `heapq.heappop`?
   - [ ] Item yang ditambahkan terakhir
   - [ ] Item yang ditambahkan pertama
   - [x] Item terkecil
   > Heap selalu menyimpan item terkecilnya di depan.
<!-- /quiz -->
