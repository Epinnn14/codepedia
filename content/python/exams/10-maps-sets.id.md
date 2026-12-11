---
title: Ujian: Map, dictionary, dan set
---

<!-- quiz -->
1. Apa hasil `d.get("x", 0)` ketika `"x"` bukan kunci?
   - [ ] Memunculkan `KeyError`
   - [x] `0`
   - [ ] `None`
   > `get` mengembalikan nilai bawaan yang kamu berikan alih-alih memunculkan `KeyError`.
2. Mengapa list tidak bisa menjadi kunci dictionary?
   - [ ] List terlalu lambat
   - [x] List bersifat mutable, sehingga hash-nya bisa berubah
   - [ ] Kunci harus string
   > Dict menemukan kunci lewat hash-nya; kunci yang isinya bisa berubah akan hilang. Pakai tuple sebagai gantinya.
3. Apa hasil `{1, 2, 3} & {2, 3, 4}`?
   - [ ] `{1, 2, 3, 4}`
   - [x] `{2, 3}`
   - [ ] `{1, 4}`
   > `&` adalah irisan (ada di keduanya), `|` gabungan, `-` selisih, `^` selisih simetris.
4. Seberapa cepat `x in sebuah_set` untuk set yang besar?
   - [x] Kira-kira sama untuk ukuran berapa pun
   - [ ] Makin lambat makin besar set-nya, seperti list
   - [ ] Selalu memeriksa setiap item
   > Set dan dict memakai hashing, jadi pemeriksaan keanggotaan butuh waktu hampir konstan. List harus memeriksa satu per satu.
<!-- /quiz -->

<!-- task -->
## Kata terbanyak

Baca teks sampai input habis. Hitung kata-katanya (pisah berdasarkan spasi, bandingkan dalam huruf kecil) lalu cetak 3 kata terbanyak sebagai `kata jumlah`, satu per baris, dari terbanyak ke tersedikit; jika jumlahnya sama, urutkan menurut abjad. Cetak lebih sedikit baris jika kata berbedanya kurang dari 3.

```python starter
import sys

words = sys.stdin.read().lower().split()
# tulis kodemu di sini
```

```python solution
import sys
from collections import Counter

words = sys.stdin.read().lower().split()
counts = Counter(words)
for word, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:3]:
    print(word, n)
```

```tests
in:
the cat and the hat
the end
out:
the 3
and 1
cat 1
---
in:
B a b A c
out:
a 2
b 2
c 1
---
in:
one
out:
one 1
---
in:
x y x y x z z z
out:
x 3
z 3
y 2
```

<!-- explain -->
**Teori.** Dictionary memetakan setiap kata ke jumlahnya; `Counter` melakukan penghitungan untukmu. Mengurutkan dengan kunci tuple `(-jumlah, kata)` mengurutkan jumlah menurun, lalu kata menaik.

**Praktik.** `Counter.most_common(3)` mempertahankan urutan kemunculan pertama untuk nilai yang sama, bukan urutan abjad, sehingga gagal pada tes seri di sini. Urutkan secara eksplisit ketika urutan nilai seri penting, dan potong `[:3]` agar input pendek tetap aman.
<!-- /task -->

<!-- task -->
## Sama dan hanya di satu

Baca dua baris kata. Cetak tiga baris: kata yang muncul di kedua baris, kata yang hanya ada di baris pertama, dan kata yang hanya ada di baris kedua. Setiap baris berisi kata yang diurutkan menurut abjad dan dipisah spasi (baris kosong jika tidak ada).

```python starter
a = set(input().split())
b = set(input().split())
# tulis kodemu di sini
```

```python solution
a = set(input().split())
b = set(input().split())
for group in (a & b, a - b, b - a):
    print(" ".join(sorted(group)))
```

```tests
in:
tea coffee milk
milk juice tea
out:
milk tea
coffee
juice
---
in:
a b
a b
out:
a b
---
in:
x
y
out:

x
y
---
in:
a a b
b b c c
out:
b
a
c
```

<!-- explain -->
**Teori.** Set menyimpan setiap nilai sekali dan mendukung aljabar himpunan: `&` (ada di keduanya), `-` (ada di yang pertama tetapi tidak di yang kedua). Set tidak berurutan, jadi urutkan sebelum mencetak.

**Praktik.** Duplikat hilang dengan sendirinya (`a a b` menjadi `{a, b}`). Loop atas tuple berisi tiga set menghindari menulis tiga baris `print` yang hampir sama.
<!-- /task -->
