---
title: Alat fungsional
level: advanced
minutes: 35
summary: Fungsi sebagai nilai, closure, map dan filter, generator dan pipeline malas, itertools dan functools, serta decorator.
---

## Fungsi adalah nilai

Di Python, fungsi adalah objek seperti objek lainnya. Kamu bisa menyimpannya di variabel, memasukkannya ke dictionary, mengopernya ke fungsi lain, dan mengembalikannya dari fungsi. Fungsi yang menerima atau mengembalikan fungsi disebut **fungsi tingkat tinggi** (higher-order function).

```python run
def teriak(teks):
    return teks.upper() + "!"

def bisik(teks):
    return teks.lower() + "..."

gaya = {"keras": teriak, "pelan": bisik}
for nama, g in gaya.items():
    print(nama, "->", g("Halo"))

kata = ["kiwi", "Pisang", "ara", "apel"]
print(sorted(kata, key=len))
print(sorted(kata, key=str.lower))
print(max(kata, key=lambda k: k.count("a")))
```
```output
keras -> HALO!
pelan -> halo...
['ara', 'kiwi', 'apel', 'Pisang']
['apel', 'ara', 'kiwi', 'Pisang']
ara
```

`lambda` adalah fungsi kecil tanpa nama yang ditulis sebagai satu ekspresi. Pakai untuk argumen `key=` yang pendek; beri yang lebih panjang `def` yang layak dan sebuah nama.

## Closure

Fungsi yang didefinisikan di dalam fungsi lain mengingat variabel di sekitarnya, bahkan setelah fungsi luarnya selesai. Lingkungan yang diingat itu disebut **closure**, dan memungkinkanmu membuat fungsi yang sudah dikonfigurasi.

```python run
def buat_penghitung(langkah=1):
    hitungan = 0
    def penghitung():
        nonlocal hitungan       # mengubah variabel luar, bukan membuat lokal baru
        hitungan += langkah
        return hitungan
    return penghitung

per_satu = buat_penghitung()
per_sepuluh = buat_penghitung(10)
print(per_satu(), per_satu(), per_satu())
print(per_sepuluh(), per_sepuluh())
print(per_satu())
```
```output
1 2 3
10 20
4
```

Setiap panggilan `buat_penghitung` membuat `hitungan` tersendiri, sehingga kedua penghitung tidak saling mengganggu.

## map, filter, dan comprehension

`map(f, isi)` menerapkan `f` ke setiap item; `filter(syarat, isi)` menyimpan item yang membuat `syarat` bernilai benar. Keduanya mengembalikan iterator malas. Di Python, comprehension biasanya lebih enak dibaca untuk pekerjaan yang sama.

```python run
harga = [12000, 4500, 30000, 8000]

dengan_pajak = list(map(lambda h: round(h * 1.11), harga))
murah = list(filter(lambda h: h < 10000, harga))
print(dengan_pajak, murah)

# sama, dengan comprehension
print([round(h * 1.11) for h in harga], [h for h in harga if h < 10000])

from functools import reduce
print(reduce(lambda total, h: total + h, harga, 0), sum(harga))
```
```output
[13320, 4995, 33300, 8880] [4500, 8000]
[13320, 4995, 33300, 8880] [4500, 8000]
54500 54500
```

`reduce` melipat sebuah urutan menjadi satu nilai. Fungsi bawaan seperti `sum`, `max`, `any`, dan `all` menangani kasus umum dengan lebih jelas.

## Generator: nilai sesuai permintaan

Fungsi yang berisi `yield` adalah **generator**. Memanggilnya mengembalikan iterator yang menjalankan isi fungsi hanya sampai `yield` berikutnya, berhenti sejenak, lalu lanjut ketika nilai berikutnya diminta. Tidak ada yang dihitung sampai ada yang meminta, sehingga generator bahkan bisa tak terbatas.

```python run
def hitung_mundur(n):
    print("  (mulai)")
    while n > 0:
        yield n
        n -= 1
    print("  (selesai)")

gen = hitung_mundur(3)
print("sudah dibuat, belum ada yang berjalan")
print(next(gen))
print(next(gen))
for nilai in gen:          # mengambil sisanya
    print(nilai)

kuadrat = (x * x for x in range(1_000_000))   # ekspresi generator: tidak membuat list
print(sum(x for x in kuadrat if x % 7 == 0))
```
```output
sudah dibuat, belum ada yang berjalan
  (mulai)
3
2
1
  (selesai)
47619404762214285
```

## Pipeline malas

Generator yang dirangkai membentuk **pipeline**: setiap tahap menarik satu item setiap kali dari tahap sebelumnya, sehingga input yang sangat besar pun hampir tidak memakan memori.

<!-- diagram: pipeline -->

```python run
import itertools

log = """\
200 /home 12ms
500 /bayar 340ms
200 /keranjang 25ms
404 /lama 3ms
500 /bayar 512ms
200 /home 9ms""".splitlines()

def urai(baris_baris):
    for baris in baris_baris:
        status, path, ms = baris.split()
        yield int(status), path, int(ms.removesuffix("ms"))

def galat(catatan):
    return (c for c in catatan if c[0] >= 500)

galat_terlambat = sorted(galat(urai(log)), key=lambda c: -c[2])
print(galat_terlambat)

# itertools: balok penyusun untuk iterator
genap = itertools.count(0, 2)
print(list(itertools.islice(genap, 5)))
print(list(itertools.accumulate([3, 1, 4, 1, 5])))
kelompok = itertools.groupby(sorted(urai(log), key=lambda c: c[0]), key=lambda c: c[0])
print({status: len(list(isi)) for status, isi in kelompok})
```
```output
[(500, '/bayar', 512), (500, '/bayar', 340)]
[0, 2, 4, 6, 8]
[3, 4, 8, 9, 14]
{200: 3, 404: 1, 500: 2}
```

Generator hanya bisa dipakai **sekali**. Setelah loop pertama ia kosong; panggil lagi fungsi generatornya untuk mendapat yang baru.

## functools: partial dan cache

```python run
from functools import partial, lru_cache

def pangkat(basis, eksponen):
    return basis ** eksponen

kuadrat = partial(pangkat, eksponen=2)
print(kuadrat(9), list(map(kuadrat, [1, 2, 3])))

panggilan = 0

@lru_cache(maxsize=None)
def fib(n):
    global panggilan
    panggilan += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80), "dihitung dengan", panggilan, "panggilan")
```
```output
81 [1, 4, 9]
23416728348467685 dihitung dengan 81 panggilan
```

Tanpa cache, `fib(80)` akan melakukan sekitar 76 kuadriliun panggilan, pekerjaan berabad-abad bagi Python. `lru_cache` mengingat hasil berdasarkan argumen, yang hanya aman untuk fungsi **murni**: fungsi yang hasilnya hanya bergantung pada argumennya dan tidak mengubah apa pun di luar.

## Decorator

**Decorator** adalah fungsi yang menerima sebuah fungsi dan mengembalikan penggantinya, biasanya pembungkus yang menambah perilaku sebelum atau sesudah fungsi aslinya. `@nama` di atas `def` adalah singkatan dari `f = nama(f)`.

```python run
import functools

def dicatat(func):
    @functools.wraps(func)          # mempertahankan nama dan docstring asli
    def pembungkus(*args, **kwargs):
        print(f"-> {func.__name__}{args}")
        hasil = func(*args, **kwargs)
        print(f"<- {func.__name__} = {hasil!r}")
        return hasil
    return pembungkus

def ulangi(kali):
    def hias(func):
        @functools.wraps(func)
        def pembungkus(*args):
            for percobaan in range(1, kali + 1):
                try:
                    return func(*args)
                except ConnectionError as e:
                    print(f"   percobaan {percobaan} gagal: {e}")
            raise ConnectionError(f"menyerah setelah {kali} percobaan")
        return pembungkus
    return hias

@dicatat
def tambah(a, b):
    return a + b

jawaban = iter([ConnectionError("timeout"), ConnectionError("timeout"), "pong"])

@ulangi(kali=3)
def ping(host):
    hasil = next(jawaban)
    if isinstance(hasil, Exception):
        raise hasil
    return hasil

tambah(2, 3)
print(ping("contoh.com"), tambah.__name__)
```
```output
-> tambah(2, 3)
<- tambah = 5
   percobaan 1 gagal: timeout
   percobaan 2 gagal: timeout
pong tambah
```

`ulangi(kali=3)` adalah **pabrik** decorator: ia menerima pengaturan lalu mengembalikan decorator yang sebenarnya. Kamu sudah bertemu decorator dari pustaka standar: `@property`, `@staticmethod`, `@dataclass`, dan `@lru_cache`.

<!-- quiz -->
1. Apa yang dikembalikan saat memanggil fungsi generator?
   - [ ] List berisi semua nilai yang di-yield
   - [x] Iterator yang menjalankan isi fungsi hanya ketika nilai diminta
   - [ ] Nilai pertama yang di-yield
   > Generator bersifat malas; isinya berjalan sampai setiap `yield` sesuai permintaan.
2. Mengapa setiap penghitung dari `buat_penghitung()` menyimpan hitungannya sendiri?
   - [x] Setiap panggilan membuat `hitungan` baru, yang ditangkap closure fungsi di dalamnya
   - [ ] Python menyalin variabel global ke setiap fungsi
   - [ ] `nonlocal` membuat variabel itu privat milik class
   > Closure menangkap variabel dari panggilan yang membuatnya.
3. Kapan `@lru_cache` aman dipakai?
   - [ ] Pada fungsi apa pun yang lambat
   - [ ] Hanya pada fungsi tanpa argumen
   - [x] Pada fungsi murni, yang hasilnya hanya bergantung pada argumennya
   > Hasil yang di-cache akan salah jika fungsi membaca atau mengubah keadaan di luar.
4. `@dicatat` di atas `def tambah` adalah singkatan dari apa?
   - [ ] `dicatat = tambah(dicatat)`
   - [x] `tambah = dicatat(tambah)`
   - [ ] `tambah.dicatat = True`
   > Decorator menerima fungsinya, dan nilai kembaliannya menggantikan fungsi itu.
<!-- /quiz -->
