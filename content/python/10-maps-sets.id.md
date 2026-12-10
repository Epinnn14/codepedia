---
title: Map, dictionary, dan set
level: intermediate
minutes: 30
summary: Dictionary yang memetakan kunci ke nilai, mencari dengan aman, menelusuri item, menghitung dengan dict dan Counter, dan set untuk keunikan serta pemeriksaan keanggotaan yang cepat.
---

## Dictionary

Dictionary (`dict`) memetakan **kunci** ke **nilai**: kata ke artinya, kode produk ke harganya, nama pengguna ke profilnya. Kamu mencari nilai berdasarkan kunci, bukan posisi.

```python run
stok = {"beras": 25, "gula": 10, "garam": 4}
print(stok["beras"])
stok["kopi"] = 7          # tambah kunci baru
stok["garam"] -= 1        # ubah nilai yang sudah ada
del stok["gula"]
print(stok)
print(len(stok), "kopi" in stok, "teh" in stok)
```
```output
25
{'beras': 25, 'garam': 3, 'kopi': 7}
3 True False
```

Dictionary menyimpan urutan kunci sesuai saat dimasukkan. `in` memeriksa **kunci**, bukan nilainya.

## Cara dictionary menemukan kunci

<!-- diagram: hash-buckets -->

Dict menghitung *hash* setiap kunci, yaitu angka yang diturunkan dari nilainya, lalu memakainya untuk melompat hampir langsung ke slot yang tepat. Karena itu mencari, menambah, dan menghapus memakan waktu yang kurang lebih sama, entah dict-nya berisi sepuluh kunci atau sepuluh juta. Itu juga alasan kunci harus **hashable**: nilai immutable seperti string, angka, dan tuple. List tidak bisa menjadi kunci, karena isinya, dan juga hash-nya, bisa berubah.

## Mencari dengan aman

`d[kunci]` memunculkan `KeyError` jika kuncinya tidak ada. `d.get(kunci, bawaan)` mengembalikan nilai bawaan, dan `setdefault` memasukkan nilai jika kuncinya belum ada.

```python run
harga = {"teh": 5_000, "kopi": 8_000}
print(harga.get("jus"))
print(harga.get("jus", 0))
print(harga.setdefault("jus", 9_000), harga)
print(harga["susu"])
```
```output
None
0
9000 {'teh': 5000, 'kopi': 8000, 'jus': 9000}
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    print(harga["susu"])
          ~~~~~^^^^^^^^
KeyError: 'susu'
```

## Menelusuri dictionary

Loop pada dict menghasilkan kuncinya. Pakai `.items()` untuk kunci dan nilai sekaligus, `.values()` untuk nilainya saja.

```python run
penduduk = {"Jakarta": 10.7, "Surabaya": 2.9, "Bandung": 2.5}
for kota, juta in penduduk.items():
    print(f"{kota:<10}{juta:>5.1f} jt")
print("total:", round(sum(penduduk.values()), 1))
terbesar = max(penduduk, key=penduduk.get)
print("terbesar:", terbesar)
```
```output
Jakarta    10.7 jt
Surabaya    2.9 jt
Bandung     2.5 jt
total: 16.1
terbesar: Jakarta
```

## Membuat dictionary

Dict comprehension bekerja seperti list comprehension dengan pasangan `kunci: nilai`. `zip` memasangkan dua list menjadi dict, dan `|` menggabungkan dua dict (sisi kanan menang jika ada kunci yang sama).

```python run
kata = ["apel", "pisang", "kiwi"]
panjang = {k: len(k) for k in kata}
print(panjang)
kode = dict(zip(["ID", "MY", "SG"], ["Indonesia", "Malaysia", "Singapura"]))
print(kode["MY"])
bawaan = {"tema": "terang", "ukuran": 14}
pengguna = {"ukuran": 18}
print(bawaan | pengguna)
```
```output
{'apel': 4, 'pisang': 6, 'kiwi': 4}
Malaysia
{'tema': 'terang', 'ukuran': 18}
```

## Menghitung dan mengelompokkan

Menghitung seberapa sering sesuatu muncul adalah salah satu tugas paling umum untuk dict. Pustaka standar punya alat siap pakai di `collections`: `Counter` untuk menghitung, dan `defaultdict` yang membuat nilai awal untuk kunci yang belum ada.

```python run
from collections import Counter, defaultdict

teks = "si kucing dan si topi dan si kelelawar"
hitung = Counter(teks.split())
print(hitung.most_common(2))

per_huruf = defaultdict(list)
for kata in ["ayam", "bebek", "angsa", "bangau", "cicak"]:
    per_huruf[kata[0]].append(kata)
print(dict(per_huruf))
```
```output
[('si', 3), ('dan', 2)]
{'a': ['ayam', 'angsa'], 'b': ['bebek', 'bangau'], 'c': ['cicak']}
```

## Set

`set` adalah kumpulan nilai **unik** tanpa urutan, dibangun di atas hashing yang sama dengan kunci dict. Set menjawab "apakah ini ada di dalamnya?" seketika dan bisa melakukan operasi yang kamu kenal dari matematika.

```python run
pengunjung = ["ana", "budi", "ana", "cici", "budi"]
unik = set(pengunjung)
print(len(pengunjung), len(unik), sorted(unik))

klub_python = {"ana", "budi", "dodi"}
klub_catur = {"budi", "cici", "dodi"}
print(sorted(klub_python & klub_catur))   # ada di keduanya
print(sorted(klub_python | klub_catur))   # ada di salah satu
print(sorted(klub_python - klub_catur))   # hanya di yang pertama
print("cici" in klub_catur)
```
```output
5 3 ['ana', 'budi', 'cici']
['budi', 'dodi']
['ana', 'budi', 'cici', 'dodi']
['ana']
True
```

Set tidak punya urutan, jadi contoh ini mengurutkannya sebelum dicetak. `{}` membuat **dict** kosong; set kosong ditulis `set()`. Pakai `frozenset` jika kamu butuh set yang immutable, misalnya sebagai kunci dictionary.

<!-- quiz -->
1. Apa yang dikembalikan `d.get("x", 0)` jika `"x"` bukan kunci?
   - [ ] Memunculkan `KeyError`
   - [x] `0`
   - [ ] `None`
   > `get` mengembalikan nilai bawaan yang kamu berikan. Tanpa nilai bawaan ia mengembalikan `None`; hanya `d["x"]` yang memunculkan error.
2. Mengapa tuple bisa menjadi kunci dictionary tetapi list tidak?
   - [ ] List terlalu lambat
   - [x] Kunci harus hashable, dan list bisa berubah setelah disimpan
   - [ ] Dictionary hanya menerima string dan tuple
   > Hash sebuah kunci harus tetap sama selama ia ada di dict. Nilai immutable menjamin hal itu.
3. Bagaimana menelusuri kunci dan nilai sekaligus?
   - [ ] `for k, v in d:`
   - [x] `for k, v in d.items():`
   - [ ] `for k, v in d.keys():`
   > Loop pada `d` itu sendiri hanya menghasilkan kunci. `.items()` menghasilkan pasangan `(kunci, nilai)`.
4. Apa hasil `{1, 2, 3} & {2, 3, 4}`?
   - [ ] `{1, 2, 3, 4}`
   - [x] `{2, 3}`
   - [ ] `{1}`
   > `&` adalah irisan: nilai yang ada di kedua set.
<!-- /quiz -->
