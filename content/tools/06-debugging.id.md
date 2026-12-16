---
title: Debugging dan editormu
minutes: 30
summary: Cara tenang mencari bug, membaca traceback dari bawah ke atas, print debugging dan logging, menelusuri kode dengan debugger, dan keterampilan editor yang paling menghemat waktu.
---

## Pakai metode, bukan untung-untungan

Debugging adalah pencarian, dan berjalan lebih cepat dengan metode:

1. **Ulangi** bug-nya dengan pasti: input dan langkah yang persis.
2. **Baca** pesan error-nya sampai habis.
3. **Tebak** penyebabnya, lalu **uji**: cetak sebuah nilai, tambahkan pengecekan, jalankan input yang lebih kecil.
4. **Persempit** sampai tersisa satu baris: jadikan komentar separuh kode, atau cari versi terakhir yang masih jalan (`git bisect` mengerjakannya untukmu).
5. **Perbaiki**, lalu tambahkan tes agar bug itu tidak kembali.

Menjelaskan masalahnya dengan suara keras, bahkan ke bebek karet, sering membuat jawabannya jelas: kamu dipaksa mengucapkan apa yang kamu asumsikan.

## Membaca traceback

Laporan error Python dibaca **dari bawah ke atas**: baris terakhir adalah error-nya, baris di atasnya adalah tempat terjadinya, dan baris-baris di atas itu menunjukkan bagaimana program sampai ke sana.

```python run
def average(values):
    return sum(values) / len(values)

def report(groups):
    for name, values in groups.items():
        print(name, average(values))

report({"morning": [3, 5, 4], "evening": []})
```
```output
morning 4.0
Traceback (most recent call last):
  File "main.py", line 8, in <module>
    report({"morning": [3, 5, 4], "evening": []})
    ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "main.py", line 6, in report
    print(name, average(values))
                ~~~~~~~^^^^^^^^
  File "main.py", line 2, in average
    return sum(values) / len(values)
           ~~~~~~~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

`ZeroDivisionError` di `average`, dipanggil dari `report`, untuk kelompok yang list-nya kosong. Perbaikannya ada di tempat list kosong itu seharusnya ditangani.

## Print debugging dan logging

Mencetak nilai adalah alat paling sederhana dan sah-sah saja. Untuk program yang berjalan lama, pakai **logging**: setiap pesan punya level dan waktu, dan kamu bisa menambah atau mengurangi detailnya tanpa menghapus baris.

```python run
import logging, sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("shop")

def checkout(cart):
    log.info("checkout with %d items", len(cart))
    if not cart:
        log.warning("empty cart")
        return 0
    total = sum(price * qty for price, qty in cart)
    log.debug("total is %d", total)       # tersembunyi: level-nya INFO
    return total

print(checkout([(12000, 2), (5000, 1)]))
print(checkout([]))
```
```output
INFO checkout with 2 items
29000
INFO checkout with 0 items
WARNING empty cart
0
```

## Debugger

**Debugger** menghentikan sementara program di sebuah **breakpoint** dan membiarkanmu melihat setiap variabel, lalu menjalankan satu baris sekaligus. Di VS Code, klik di kiri nomor baris untuk memasang breakpoint lalu tekan F5. Di Python biasa, taruh `breakpoint()` di sebuah baris lalu jalankan programnya di terminal; `p nama` mencetak nilai, `n` menjalankan baris berikutnya, `c` melanjutkan. Tombol **Jalankan per langkah** di contoh Python codepedia memperlihatkan ide yang sama.

## Keterampilan editor yang terbayar

Beberapa kebiasaan di editor modern mana pun (VS Code, PyCharm, dan lainnya) menghemat lebih banyak waktu daripada mengetik lebih cepat:

- **Command palette** (Ctrl+Shift+P): semua perintah berdasarkan namanya.
- **Go to file** (Ctrl+P) dan **go to definition** (F12): bergerak di dalam proyek tanpa mouse.
- **Find in all files** (Ctrl+Shift+F) dan **rename symbol** (F2): mengganti sebuah nama di mana-mana dengan aman.
- **Multiple cursor** (Alt+klik, Ctrl+D): mengedit beberapa tempat sekaligus.
- **Format on save** dan **linter**: biarkan alat menjaga gaya kode dan menunjuk kesalahan saat kamu mengetik.

Di macOS, Cmd menggantikan Ctrl di pintasan-pintasan ini.

<!-- quiz -->
1. Dari mana mulai membaca traceback Python?
   - [ ] Dari baris pertama
   - [x] Dari baris terakhir: error-nya, dan tepat di atasnya tempat terjadinya
   - [ ] Dari tengah
   > Baris-baris di atasnya menunjukkan bagaimana program sampai ke sana, panggilan terlama lebih dulu.
2. Apa langkah pertama ketika sebuah bug dilaporkan?
   - [x] Mengulanginya dengan pasti
   - [ ] Menulis ulang fungsinya
   - [ ] Menambah try/except di mana-mana
   > Bug yang tidak bisa kamu munculkan dengan sengaja tidak bisa dipastikan sudah diperbaiki.
3. Kenapa memakai logging alih-alih print di program yang berjalan lama?
   - [ ] print lebih lambat
   - [x] Pesan mendapat level dan waktu, dan detailnya bisa diubah tanpa mengedit kode
   - [ ] logging tidak bisa crash
   > Mengatur level ke DEBUG atau WARNING menampilkan lebih banyak atau lebih sedikit tanpa menghapus baris.
4. Apa yang dilakukan breakpoint?
   - [x] Menghentikan sementara program di baris itu agar kamu bisa memeriksa variabelnya
   - [ ] Menghentikan program untuk selamanya
   - [ ] Menandai sebuah baris sebagai salah
   > Dari situ kamu bisa menelusuri satu baris demi satu baris.
<!-- /quiz -->
