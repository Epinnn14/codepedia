---
title: Idiom Pythonic
level: advanced
minutes: 30
summary: Kebiasaan yang membuat kode Python enak dibaca, dari penamaan dan nilai kebenaran sampai unpacking, enumerate dan zip, comprehension, guard clause, type hint, dan dataclass.
---

## Apa arti "Pythonic"

Kode jauh lebih sering dibaca daripada ditulis. Kode **Pythonic** memakai fitur bahasa itu sendiri seperti yang diharapkan programmer Python berpengalaman, sehingga ringkas tanpa terlalu cerdik. Pelajaran ini mengumpulkan kebiasaan yang paling berpengaruh, masing-masing ditunjukkan sebagai sebelum dan sesudah. Jalankan `import this` di IDE untuk melihat prinsip desain bahasa ini sendiri, "The Zen of Python".

## Penamaan dan tata letak (PEP 8)

PEP 8 adalah panduan gaya Python. Sebagian besar tim menegakkannya dengan formatter seperti `black` atau `ruff format`, sehingga jarang ada perdebatan.

| Jenis | Gaya | Contoh |
| --- | --- | --- |
| variabel, fungsi, modul | `snake_case` | `total_harga`, `muat_tugas()` |
| class | `CapWords` | `KeranjangBelanja` |
| konstanta | `UPPER_SNAKE_CASE` | `MAKS_PERCOBAAN = 3` |
| internal, "jangan disentuh" | garis bawah di depan | `_cache` |

Pakai empat spasi per indentasi, jaga baris tetap cukup pendek, dan pilih nama yang menyatakan **arti** sebuah nilai (`tagihan_belum_lunas`, bukan `lst2`).

## Nilai kebenaran, unpacking, dan menukar

```python run
isi = []
nama = "  "

# sebelum
if len(isi) == 0:
    print("kosong (cek len)")
# sesudah: koleksi kosong, 0, "" dan None bernilai salah
if not isi:
    print("kosong")
if not nama.strip():
    print("nama kosong")

# unpacking alih-alih indeks
titik = (3, 4)
x, y = titik
pertama, *tengah, terakhir = [1, 2, 3, 4, 5]
print(x, y, pertama, tengah, terakhir)

# menukar tanpa variabel sementara
a, b = 1, 2
a, b = b, a
print(a, b)

# perbandingan berantai
umur = 25
print(18 <= umur < 65)
```
```output
kosong (cek len)
kosong
nama kosong
3 4 1 [2, 3, 4] 5
2 1
True
```

## Loop atas isinya, bukan indeksnya

```python run
buah = ["mangga", "salak", "durian"]
harga = [15000, 8000, 60000]

# sebelum
for i in range(len(buah)):
    print(i + 1, buah[i], harga[i])

# sesudah
for nomor, (b, h) in enumerate(zip(buah, harga), start=1):
    print(nomor, b, h)

print(dict(zip(buah, harga)))
for b in reversed(sorted(buah)):
    print(b, end=" ")
print()
```
```output
1 mangga 15000
2 salak 8000
3 durian 60000
1 mangga 15000
2 salak 8000
3 durian 60000
{'mangga': 15000, 'salak': 8000, 'durian': 60000}
salak mangga durian 
```

`zip` berhenti di input terpendek. Berikan `strict=True` ketika input harus sama panjang, agar ketidakcocokan memunculkan error alih-alih diam-diam membuang data.

## Membangun koleksi dengan comprehension dan fungsi bawaan

```python run
kata = ["Apel", "belimbing", "Ceri", "duku", "Erbis"]

# sebelum
panjang_besar = []
for k in kata:
    if len(k) > 4:
        panjang_besar.append(k.upper())
print(panjang_besar)

# sesudah
print([k.upper() for k in kata if len(k) > 4])
print({k[0].lower(): len(k) for k in kata})
print(any(k.islower() for k in kata), all(k.isalpha() for k in kata))
print(", ".join(sorted(kata, key=str.lower)))
print(max(kata, key=len), sum(len(k) for k in kata))
```
```output
['BELIMBING', 'ERBIS']
['BELIMBING', 'ERBIS']
{'a': 4, 'b': 9, 'c': 4, 'd': 4, 'e': 5}
True True
Apel, belimbing, Ceri, duku, Erbis
belimbing 26
```

Bangun string dengan `"".join(bagian)`, bukan `+=` di dalam loop. Ketika sebuah comprehension butuh lebih dari satu `for` dan satu `if`, tulis loop biasa: kejelasan lebih penting.

## Dictionary dengan cara mudah

```python run
from collections import Counter, defaultdict

suara = ["merah", "biru", "merah", "hijau", "merah", "biru"]

# sebelum
hitungan = {}
for s in suara:
    if s in hitungan:
        hitungan[s] += 1
    else:
        hitungan[s] = 1
print(hitungan)

# sesudah
print(Counter(suara).most_common(2))

per_huruf = defaultdict(list)
for s in suara:
    per_huruf[s[0]].append(s)
print(dict(per_huruf))

pengaturan = {"tema": "gelap"}
print(pengaturan.get("font", "IBM Plex Mono"))
bawaan = {"tema": "terang", "ukuran": 14}
print(bawaan | pengaturan)          # digabung; sisi kanan menang
```
```output
{'merah': 3, 'biru': 2, 'hijau': 1}
[('merah', 3), ('biru', 2)]
{'m': ['merah', 'merah', 'merah'], 'b': ['biru', 'biru'], 'h': ['hijau']}
IBM Plex Mono
{'tema': 'gelap', 'ukuran': 14}
```

## Guard clause alih-alih sarang yang dalam

Tangani kasus khusus terlebih dulu lalu kembalikan lebih awal. Jalur utamanya lalu terbaca lurus ke bawah, tanpa tangga `if`/`else`.

```python run
# sebelum
def ongkir_bersarang(pesanan):
    if pesanan is not None:
        if pesanan["barang"]:
            if pesanan["total"] >= 100_000:
                return 0
            else:
                return 15_000
        else:
            raise ValueError("pesanan kosong")
    else:
        raise ValueError("tidak ada pesanan")

# sesudah
def ongkir(pesanan):
    if pesanan is None:
        raise ValueError("tidak ada pesanan")
    if not pesanan["barang"]:
        raise ValueError("pesanan kosong")
    if pesanan["total"] >= 100_000:
        return 0
    return 15_000

for total in (50_000, 250_000):
    pesanan = {"barang": ["buku"], "total": total}
    print(ongkir(pesanan), ongkir_bersarang(pesanan))
```
```output
15000 15000
0 0
```

## Type hint dan dataclass

**Type hint** mendokumentasikan apa yang diterima dan dikembalikan sebuah fungsi. Python mengabaikannya saat berjalan, tetapi editor memakainya untuk pelengkapan otomatis dan alat seperti `mypy` atau `pyright` memeriksanya sebelum kamu menjalankan apa pun. `@dataclass` menuliskan `__init__`, `__repr__`, dan `__eq__` untuk class yang terutama menyimpan data.

```python run
from dataclasses import dataclass, field

@dataclass
class Tugas:
    judul: str
    selesai: bool = False
    tag: list[str] = field(default_factory=list)   # jangan pernah [] bawaan yang dipakai bersama

def tertunda(daftar: list[Tugas]) -> list[str]:
    return [t.judul for t in daftar if not t.selesai]

def cari(daftar: list[Tugas], judul: str) -> Tugas | None:
    return next((t for t in daftar if t.judul == judul), None)

daftar = [Tugas("tulis laporan", tag=["kerja"]), Tugas("beli beras", selesai=True)]
print(daftar[0])
print(tertunda(daftar))
print(cari(daftar, "beli beras") == Tugas("beli beras", selesai=True))
print(cari(daftar, "terbang") is None)
```
```output
Tugas(judul='tulis laporan', selesai=False, tag=['kerja'])
['tulis laporan']
True
True
```

## Operator walrus

`:=` melakukan penugasan di dalam sebuah ekspresi. Pakai ketika ia menghilangkan panggilan yang berulang atau loop yang canggung, bukan di mana-mana.

```python run
perintah = iter(["tambah susu", "tambah telur", "", "tambah teh"])

while (baris := next(perintah)):          # berhenti di baris kosong pertama
    print("menerima", baris)

data = [3, 18, 7, 42, 5]
if (n := len(data)) > 3:
    print(f"{n} item, lebih banyak dari perkiraan")
```
```output
menerima tambah susu
menerima tambah telur
5 item, lebih banyak dari perkiraan
```

## Daftar periksa

- Nama menyatakan arti nilai; gaya mengikuti PEP 8 (biarkan formatter yang mengerjakannya).
- Loop atas item dengan `enumerate` dan `zip`, bukan `range(len(...))`.
- Utamakan comprehension dan fungsi bawaan (`sum`, `any`, `all`, `max(key=)`, `sorted(key=)`) untuk transformasi sederhana.
- Pakai `with` untuk file dan sumber daya lain; `pathlib` untuk path; f-string untuk format.
- Tangkap exception yang spesifik; kembalikan lebih awal untuk kasus khusus.
- Pakai `None` sebagai nilai bawaan argumen mutable; `dataclass` untuk class data; type hint untuk fungsi publik.
- Tulis tes sebelum memperbaiki bug.

<!-- quiz -->
1. Apa cara Pythonic untuk memeriksa bahwa list `isi` kosong?
   - [ ] `if len(isi) == 0:`
   - [x] `if not isi:`
   - [ ] `if isi == None:`
   > Koleksi kosong bernilai salah, sehingga `not isi` terbaca wajar dan bekerja untuk koleksi apa pun.
2. Loop mana yang Pythonic untuk mencetak nama bernomor?
   - [ ] `for i in range(len(nama)): print(i + 1, nama[i])`
   - [x] `for n, x in enumerate(nama, start=1): print(n, x)`
   - [ ] `i = 0` lalu `while i < len(nama):` dengan `i += 1`
   > enumerate memberi nomor dan itemnya sekaligus, tanpa hitung-hitungan indeks.
3. Apa yang dilakukan guard clause?
   - [x] Menangani kasus khusus lebih dulu lalu kembali atau memunculkan error lebih awal, sehingga jalur utama tidak bersarang
   - [ ] Melindungi variabel agar tidak diubah
   - [ ] Menangkap setiap exception di sebuah fungsi
   > Kembali lebih awal meratakan tangga blok if/else yang bersarang.
4. Apa yang diubah type hint saat program berjalan?
   - [ ] Mengonversi argumen ke tipe yang disebut
   - [ ] Memunculkan TypeError pada tipe yang salah
   - [x] Tidak ada; type hint dibaca oleh manusia, editor, dan pemeriksa seperti mypy
   > Python menyimpan hint-nya tetapi tidak menegakkannya saat program berjalan.
<!-- /quiz -->
