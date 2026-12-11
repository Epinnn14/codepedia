---
title: Ujian: File dan format data
---

<!-- quiz -->
1. Apa yang terjadi saat membuka file yang sudah ada dengan mode `"a"`?
   - [ ] Mengosongkannya
   - [x] Menambah teks baru di akhir
   - [ ] Memunculkan error
   > `"a"` menambah di akhir; `"w"` akan mengosongkan file lebih dulu.
2. Mengapa memberi `encoding="utf-8"` pada `open`?
   - [ ] Agar file lebih kecil
   - [x] Encoding bawaan berbeda antarkomputer
   - [ ] Wajib untuk file biner
   > Tanpanya, program yang sama bisa membaca teks beraksen secara berbeda di Windows dan Linux.
3. Tipe apa yang dikembalikan `json.loads("[1, 2]")`?
   - [ ] `tuple`
   - [x] `list`
   - [ ] `str`
   > Array JSON menjadi list, objek menjadi dict, `null` menjadi `None`.
4. Mengapa memakai modul `csv` alih-alih `line.split(",")`?
   - [x] Nilai bisa berisi koma di dalam tanda kutip
   - [ ] `split` lebih lambat
   - [ ] File CSV berformat biner
   > `"Rice, 5 kg",72000` punya dua field; `split(",")` akan memberi tiga.
<!-- /quiz -->

<!-- task -->
## Simpan lalu muat ulang

Baca baris sampai input habis lalu tulis, tanpa diubah, ke file bernama `notes.txt` (UTF-8). Lalu buka file itu lagi dan cetak berapa banyak barisnya, berapa yang tidak kosong, dan baris terpanjang (yang pertama jika seri).

```python starter
import sys

text = sys.stdin.read()
# tulis kodemu di sini
```

```python solution
import sys

text = sys.stdin.read()
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write(text)

with open("notes.txt", encoding="utf-8") as f:
    lines = f.read().splitlines()

print(len(lines))
print(sum(1 for line in lines if line.strip()))
print(max(lines, key=len) if lines else "")
```

```tests
in:
first

the longest line
end
out:
4
3
the longest line
---
in:
only
out:
1
1
only
---
in:
ab

cd
out:
3
2
ab
---
in:
Café crème
out:
1
1
Café crème
```

<!-- explain -->
**Teori.** `with open(...)` menutup file ketika blok selesai, sehingga teks yang ditulis tersimpan ke disk sebelum kamu membacanya kembali. Mode `"w"` membuat atau mengosongkan file; membaca dengan `splitlines()` memberi baris tanpa `\n`-nya.

**Praktik.** Tulis dan baca dengan `encoding="utf-8"` yang sama, atau "Café" bisa kembali dalam bentuk rusak. `max(lines, key=len)` mengembalikan baris terpanjang yang pertama, dan menjaga kasus kosong menghindari `ValueError` pada input kosong.
<!-- /task -->

<!-- task -->
## CSV ke JSON

Inputnya tabel CSV dengan baris header `name,city,score`. Nilai bisa diberi tanda kutip dan berisi koma. Cetak satu array JSON dengan satu objek per baris, dengan `score` sebagai angka, memakai `json.dumps` dengan pengaturan bawaan.

```text
input:  name,city,score              output: [{"name": "Ana", "city": "Bandung", "score": 90}]
        Ana,Bandung,90
```

```python starter
import csv
import json
import sys

rows = list(csv.DictReader(sys.stdin))
# tulis kodemu di sini
```

```python solution
import csv
import json
import sys

rows = list(csv.DictReader(sys.stdin))
for row in rows:
    row["score"] = int(row["score"])
print(json.dumps(rows))
```

```tests
in:
name,city,score
Ana,Bandung,90
out:
[{"name": "Ana", "city": "Bandung", "score": 90}]
---
in:
name,city,score
"Lee, Jr.",Medan,75
Budi,"Jakarta, Pusat",80
out:
[{"name": "Lee, Jr.", "city": "Medan", "score": 75}, {"name": "Budi", "city": "Jakarta, Pusat", "score": 80}]
---
in:
name,city,score
out:
[]
```

<!-- explain -->
**Teori.** `csv.DictReader` membaca header lalu mengubah setiap baris menjadi dictionary, sambil menangani tanda kutip dan koma di dalam nilai. `json.dumps` mengubah list dan dict menjadi teks JSON; angka tetap angka hanya jika di Python memang angka.

**Praktik.** CSV memberi setiap nilai sebagai string, jadi ubah `score` dengan `int()` sebelum di-dump, atau JSON menampilkan `"90"` dengan tanda kutip. Kedua modul menerima objek mirip file apa pun, termasuk `sys.stdin`.
<!-- /task -->
