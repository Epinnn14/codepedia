---
title: File dan format data
level: intermediate
minutes: 30
summary: Membaca dan menulis file teks dengan open dan with, mode file, pathlib, serta dua format data sehari-hari, CSV dan JSON.
---

## File berada di luar programmu

Variabel hilang saat program selesai. Untuk menyimpan data, tulis ke sebuah **file**; untuk memakai data dari tempat lain, bacalah file. File teks adalah deretan karakter di disk, biasanya disimpan sebagai UTF-8.

Contoh di halaman ini berjalan di browsermu, yang memberi Python disk kecil pribadi yang hilang ketika tab ditutup. Kodenya persis sama dengan yang akan kamu tulis di komputermu sendiri.

## Menulis dan membaca dengan `with`

`open(path, mode)` mengembalikan objek file. Pakai di dalam blok `with`: file ditutup ketika blok selesai, bahkan jika terjadi error, sehingga data tersimpan ke disk dan file tidak tertinggal dalam keadaan terkunci.

```python run
with open("buku_harian.txt", "w", encoding="utf-8") as f:
    f.write("Senin: mulai belajar Python\n")
    f.write("Selasa: menulis loop pertama\n")

with open("buku_harian.txt", "a", encoding="utf-8") as f:
    print("Rabu: membaca sebuah file", file=f)

with open("buku_harian.txt", encoding="utf-8") as f:
    teks = f.read()

print(teks, end="")
print(len(teks), "karakter")
```
```output
Senin: mulai belajar Python
Selasa: menulis loop pertama
Rabu: membaca sebuah file
83 karakter
```

| Mode | Arti |
| --- | --- |
| `"r"` | baca (bawaan); file harus sudah ada |
| `"w"` | tulis; membuat file atau **mengosongkan** file yang sudah ada |
| `"a"` | tambahkan di akhir; membuat file bila perlu |
| `"x"` | buat; gagal jika file sudah ada |
| ditambah `"b"`, seperti `"rb"` | biner: byte, bukan teks, untuk gambar dan file non-teks lainnya |

Selalu berikan `encoding="utf-8"` untuk teks. Tanpanya Python memakai bawaan sistem, yang berbeda antarkomputer dan rusak pada huruf beraksen.

## Membaca baris demi baris

Loop atas sebuah file memberi satu baris setiap kali, termasuk `\n`-nya. Cara ini sanggup menangani file yang jauh lebih besar dari memori.

```python run
with open("nilai.txt", "w", encoding="utf-8") as f:
    f.write("ana 82\nbudi 67\n\ncitra 91\n")

total = 0
with open("nilai.txt", encoding="utf-8") as f:
    for nomor, baris in enumerate(f, start=1):
        baris = baris.strip()
        if not baris:
            continue                     # lewati baris kosong
        nama, nilai = baris.split()
        total += int(nilai)
        print(f"baris {nomor}: {nama:<6}{nilai:>4}")
print("total", total)
```
```output
baris 1: ana     82
baris 2: budi    67
baris 4: citra   91
total 240
```

## pathlib

`pathlib.Path` mewakili sebuah path dan tahu cara menggabungkan bagian, membaca, menulis, dan mendaftar isi folder. Ia bekerja sama di Windows, macOS, dan Linux, jadi utamakan ini daripada menyusun path dari string.

```python run
from pathlib import Path

folder = Path("catatan")
folder.mkdir(exist_ok=True)
(folder / "a.txt").write_text("pertama", encoding="utf-8")
(folder / "b.md").write_text("# kedua", encoding="utf-8")

for p in sorted(folder.iterdir()):
    print(p.name, p.suffix, p.stat().st_size, "byte")

target = folder / "tidak_ada.txt"
print(target, "ada?", target.exists())
print((folder / "b.md").read_text(encoding="utf-8"))
```
```output
a.txt .txt 7 byte
b.md .md 7 byte
catatan/tidak_ada.txt ada? False
# kedua
```

## Ketika filenya tidak ada

Membuka file yang tidak ada memunculkan `FileNotFoundError`. Tangani di tempat kamu bisa berbuat sesuatu yang masuk akal, misalnya mulai dengan data kosong.

```python run
def muat_baris(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        print(f"({path} tidak ditemukan, mulai dari kosong)")
        return []

print(muat_baris("tugas.txt"))
```
```output
(tugas.txt tidak ditemukan, mulai dari kosong)
[]
```

## CSV: tabel sebagai teks

CSV ("comma-separated values") menyimpan tabel satu baris per baris teks. Jangan memecah sendiri berdasarkan koma, karena sebuah nilai bisa berisi koma di dalam tanda kutip. Modul `csv` menangani hal itu, dan `DictReader` memberi tiap baris sebagai dictionary dengan kunci dari header.

```python run
import csv

baris = [
    {"barang": "Beras, 5 kg", "harga": "72000", "jumlah": "1"},
    {"barang": "Telur", "harga": "2500", "jumlah": "10"},
]
with open("belanja.csv", "w", newline="", encoding="utf-8") as f:
    penulis = csv.DictWriter(f, fieldnames=["barang", "harga", "jumlah"])
    penulis.writeheader()
    penulis.writerows(baris)

print(open("belanja.csv", encoding="utf-8").read(), end="")

with open("belanja.csv", newline="", encoding="utf-8") as f:
    total = sum(int(r["harga"]) * int(r["jumlah"]) for r in csv.DictReader(f))
print("total:", total)
```
```output
barang,harga,jumlah
"Beras, 5 kg",72000,1
Telur,2500,10
total: 97000
```

`newline=""` membiarkan modul `csv` mengatur akhir baris sendiri; tanpanya kamu mendapat baris kosong di antara baris data di Windows.

## JSON: data bersarang

JSON menyimpan dictionary, list, string, angka, `true`/`false`, dan `null`. Format ini umum untuk file pengaturan dan API web. `json.dump` menulis data Python ke file; `json.load` membacanya kembali.

```python run
import json

pengaturan = {"tema": "gelap", "ukuran_font": 14, "terakhir": ["a.py", "b.py"], "beta": False, "token": None}
with open("pengaturan.json", "w", encoding="utf-8") as f:
    json.dump(pengaturan, f, indent=2)

print(open("pengaturan.json", encoding="utf-8").read())

with open("pengaturan.json", encoding="utf-8") as f:
    dimuat = json.load(f)
print(dimuat == pengaturan, type(dimuat["terakhir"]).__name__)
print(json.dumps({"kota": "Bandung", "suhu": 23.5}))
```
```output
{
  "tema": "gelap",
  "ukuran_font": 14,
  "terakhir": [
    "a.py",
    "b.py"
  ],
  "beta": false,
  "token": null
}
True list
{"kota": "Bandung", "suhu": 23.5}
```

`dumps` dan `loads` (dengan **s**, untuk "string") melakukan hal yang sama dengan string, bukan file. JSON tidak punya tuple, set, atau tanggal: tuple kembali sebagai list, dan yang lain perlu diubah dulu.

<!-- quiz -->
1. Apa yang terjadi saat membuka file yang sudah ada dengan mode `"w"`?
   - [ ] Teks baru ditambahkan di akhir
   - [x] File dikosongkan sebelum ditulis
   - [ ] Muncul error karena file sudah ada
   > Pakai `"a"` untuk menambah di akhir, atau `"x"` untuk menolak menimpa.
2. Mengapa membuka file di dalam blok `with`?
   - [ ] Membuat pembacaan lebih cepat
   - [x] File ditutup otomatis, bahkan jika terjadi error
   - [ ] Satu-satunya cara menulis UTF-8
   > Menutup file menyimpan data yang masih di buffer dan melepaskan file.
3. Mengapa memakai modul `csv`, bukan `baris.split(",")`?
   - [x] Nilai bisa berisi koma di dalam tanda kutip, yang akan dirusak split
   - [ ] split tidak bekerja pada file
   - [ ] File CSV berformat biner
   > Modul csv mengikuti aturan tanda kutip format tersebut.
4. Apa hasil `json.load` untuk array JSON?
   - [ ] Tuple
   - [ ] String
   - [x] List
   > Array JSON menjadi list dan objek JSON menjadi dictionary.
<!-- /quiz -->
