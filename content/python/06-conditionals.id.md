---
title: Percabangan
level: beginner
minutes: 20
summary: if, elif, dan else, bagaimana indentasi menandai blok, kondisi truthy, ekspresi kondisional satu baris, dan memilih dari banyak kasus dengan match.
---

## if, elif, else

`if` menjalankan sebuah blok hanya jika kondisinya benar. `elif` ("else if") mencoba kondisi lain, dan `else` menangkap sisanya. Python memeriksanya dari atas ke bawah dan **hanya menjalankan blok pertama** yang kondisinya terpenuhi.

```python run stdin="74\n"
nilai = int(input("Nilai: "))

if nilai >= 85:
    huruf = "A"
elif nilai >= 70:
    huruf = "B"
elif nilai >= 55:
    huruf = "C"
else:
    huruf = "D"

print("Huruf:", huruf)
```
```output
Nilai: 74
Huruf: B
```

Coba 90, 55, dan 10 di kotak Input. Nilai 90 juga `>= 70`, tetapi `elif` itu tidak pernah diperiksa karena cabang pertama sudah cocok.

## Indentasi adalah sintaksnya

Titik dua di akhir `if nilai >= 85:` membuka sebuah blok, dan bloknya adalah semua baris berikutnya yang menjorok lebih dalam. Kebanyakan bahasa memakai kurung kurawal untuk ini; di Python indentasi *adalah* strukturnya, jadi harus konsisten. Kebiasaannya empat spasi.

```python run
suhu = 31
if suhu > 30:
    print("Hari yang panas")
    print("Minum air")      # masih di dalam if
print("Selesai")            # kembali ke tingkat luar: selalu dijalankan
```
```output
Hari yang panas
Minum air
Selesai
```

Mencampur tingkat indentasi secara tidak sengaja adalah error yang dilaporkan Python sebelum apa pun dijalankan:

```python run
if True:
    print("satu")
      print("dua")
```
```output
  File "main.py", line 3
    print("dua")
IndentationError: unexpected indent
```

## Kondisi bernilai truthy atau falsy

Kondisi tidak harus berupa `bool`. Python menanyakan apakah nilainya *truthy*: string kosong, list kosong, `0`, dan `None` dianggap salah. Ini membuat pemeriksaan "ada isinya atau tidak?" menjadi singkat.

```python run
keranjang = []
nama = "Dimas"
if not keranjang:
    print("Keranjangmu kosong")
if nama:
    print("Halo,", nama)
```
```output
Keranjangmu kosong
Halo, Dimas
```

## Menggabung dan bersarang

Gabungkan kondisi dengan `and`, `or`, dan `not` (lihat [Operator dan ekspresi](#/python/operators)). `if` yang bersarang dalam sulit dibaca; seringkali satu kondisi gabungan, atau keluar lebih awal dari fungsi, lebih jelas.

```python run
umur, punya_tiket = 19, True
if umur >= 18 and punya_tiket:
    print("Silakan masuk")
elif umur >= 18:
    print("Silakan beli tiket")
else:
    print("Khusus dewasa")
```
```output
Silakan masuk
```

## Ekspresi kondisional

Untuk memilih di antara dua *nilai*, Python punya bentuk satu baris: `nilai_jika_benar if kondisi else nilai_jika_salah`.

```python run
jumlah = 1
print(f"{jumlah} {'barang' if jumlah == 1 else 'barang-barang'}")
n = -4
tanda = "negatif" if n < 0 else "nol atau positif"
print(tanda)
```
```output
1 barang
negatif
```

Pakai untuk pilihan yang pendek; untuk hal yang punya efek samping atau beberapa langkah, `if` biasa lebih jelas.

## match: banyak kasus

`match` (Python 3.10 ke atas) membandingkan satu nilai dengan beberapa *pola*. `case _` menangkap sisanya. Pola bisa mencocokkan beberapa literal dengan `|`, membongkar urutan, dan menambah penjaga (guard) dengan `if`.

```python run
def jelaskan(perintah):
    match perintah.split():
        case ["keluar" | "selesai"]:
            return "Sampai jumpa"
        case ["tambah", barang]:
            return f"Menambah {barang}"
        case ["tambah", *barang]:
            return f"Menambah {len(barang)} barang"
        case ["gerak", arah] if arah in ("kiri", "kanan"):
            return f"Bergerak ke {arah}"
        case _:
            return "Perintah tidak dikenal"

for p in ["tambah susu", "tambah telur roti", "gerak kiri", "gerak atas", "selesai"]:
    print(f"{p!r:20} -> {jelaskan(p)}")
```
```output
'tambah susu'        -> Menambah susu
'tambah telur roti'  -> Menambah 2 barang
'gerak kiri'         -> Bergerak ke kiri
'gerak atas'         -> Perintah tidak dikenal
'selesai'            -> Sampai jumpa
```

`match` adalah *structural pattern matching*, lebih kuat daripada `switch` di C atau Java: ia melihat bentuk datanya, bukan hanya kesamaan nilai. Untuk sekadar memetakan nilai ke hasil, dictionary sering sudah cukup (lihat [Map, dictionary, dan set](#/python/maps-sets)).

<!-- quiz -->
1. Dengan `x = 15`, apa yang dicetak? `if x > 10: print("A")` lalu `elif x > 5: print("B")`
   - [x] `A`
   - [ ] `A` dan `B`
   - [ ] `B`
   > Hanya cabang benar yang pertama yang dijalankan; `elif` dilewati begitu ada cabang yang cocok.
2. Apa yang menentukan baris mana yang termasuk blok `if` di Python?
   - [ ] Kurung kurawal
   - [x] Indentasi setelah titik dua
   - [ ] Kata kunci penutup `end`
   > Bloknya adalah rangkaian baris yang menjorok lebih dalam dari baris `if`. Karena itu indentasi harus konsisten.
3. Nilai mana yang membuat `if nilai:` melewati bloknya?
   - [ ] `"0"`
   - [ ] `[0]`
   - [x] `0.0`
   > Nol dari tipe angka apa pun bernilai falsy. `"0"` dan `[0]` tidak kosong, jadi bernilai truthy.
4. Di `match`, apa fungsi `case _:`?
   - [ ] Hanya cocok dengan `None`
   - [x] Cocok dengan apa pun yang tidak cocok dengan kasus-kasus di atasnya
   - [ ] Cocok dengan karakter garis bawah
   > `_` adalah pola wildcard. Letakkan di akhir, seperti `else`.
<!-- /quiz -->
