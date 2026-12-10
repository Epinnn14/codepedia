---
title: String dan teks
level: beginner
minutes: 25
summary: Membuat string, indeks dan slicing, method yang dipakai sehari-hari, f-string untuk memformat, dan mengapa string tidak bisa diubah di tempat.
---

## Menulis string

String adalah deretan karakter. Pakai kutip tunggal atau ganda, mana saja yang tidak perlu escape; kutip tiga bisa membentang beberapa baris. Garis miring terbalik memulai *escape*: `\n` baris baru, `\t` tab, `\\` garis miring terbalik itu sendiri. String mentah `r"..."` membiarkan garis miring terbalik apa adanya, berguna untuk path Windows dan regular expression.

```python run
kutipan = "It's easy"
jawaban = 'Dia bilang "ya"'
puisi = """Mawar itu merah,
melati itu putih"""
print(kutipan)
print(jawaban)
print(puisi)
print("satu\tdua\ntiga")
print(r"C:\new\table")
```
```output
It's easy
Dia bilang "ya"
Mawar itu merah,
melati itu putih
satu	dua
tiga
C:\new\table
```

String Python adalah Unicode: `"Jakarta 🌏"`, `"Ðiếu"`, dan `"日本"` semuanya string biasa.

## Indeks dan slicing

Setiap karakter punya posisi, dihitung dari 0. Posisi negatif dihitung dari belakang. *Slice* `s[awal:akhir]` mengambil karakter dari `awal` sampai sebelum `akhir`; angka ketiga adalah langkahnya.

```python run
kata = "codepedia"
print(kata[0], kata[4], kata[-1])
print(kata[0:4], kata[4:], kata[:4], kata[-3:])
print(kata[::2], kata[::-1])
print(len(kata))
```
```output
c p a
code pedia code dia
cdpda aidepedoc
9
```

Slicing tidak pernah gagal karena posisi di luar jangkauan (`kata[5:100]` berhenti di akhir saja), tetapi indeks bisa gagal: `kata[20]` memunculkan `IndexError`.

## String tidak bisa diubah

String bersifat **immutable**. Method seperti `upper()` mengembalikan string *baru* dan membiarkan yang asli. Untuk "mengubah" string, kamu membuat string baru lalu menyimpannya.

```python run
nama = "ana"
nama.upper()
print(nama)          # tidak berubah
nama = nama.upper()
print(nama)
nama[0] = "E"
```
```output
ana
ANA
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    nama[0] = "E"
    ~~~~^^^
TypeError: 'str' object does not support item assignment
```

## Method sehari-hari

```python run
teks = "  Belajar Python, menulis Python  "
bersih = teks.strip()
print(bersih)
print(bersih.lower(), "|", bersih.upper())
print(bersih.replace("Python", "Go"))
print(bersih.count("Python"), bersih.find("menulis"), bersih.startswith("Belajar"))
kata = bersih.split(", ")
print(kata)
print(" + ".join(["a", "b", "c"]))
print("42".isdigit(), "abc".isalpha(), "halo dunia".title())
```
```output
Belajar Python, menulis Python
belajar python, menulis python | BELAJAR PYTHON, MENULIS PYTHON
Belajar Go, menulis Go
2 16 True
['Belajar Python', 'menulis Python']
a + b + c
True True Halo Dunia
```

`split` memecah string menjadi list potongan dan `join` merekatkan list kembali; pasangan ini akan sering kamu pakai saat membaca file dan input. `find` mengembalikan `-1` jika teksnya tidak ada.

## f-string

f-string (`f"..."`) menaruh nilai ekspresi apa pun di dalam `{}`. Setelah titik dua kamu bisa memberi *format spec*: lebar, perataan, jumlah desimal, pemisah ribuan.

```python run
nama, skor, total = "Rani", 47, 50
print(f"{nama} mendapat {skor}/{total}")
print(f"Itu {skor / total:.1%}")
print(f"{1234567.891:,.2f}")
print(f"[{nama:<8}] [{nama:>8}] [{nama:^8}]")
print(f"{7:03d} {255:x} {255:b}")
print(f"{skor = }")    # praktis untuk debugging
```
```output
Rani mendapat 47/50
Itu 94.0%
1,234,567.89
[Rani    ] [    Rani] [  Rani  ]
007 ff 11111111
skor = 47
```

f-string adalah cara modern memformat teks. Di kode lama kamu masih akan melihat `"Hai %s" % nama` dan `"Hai {}".format(nama)`; fungsinya sama.

## Menyusun teks dari potongan

Menggabung string dengan `+` di dalam loop membuat string baru setiap kali. Untuk banyak potongan, kumpulkan di sebuah list lalu `join` sekali di akhir; lebih jelas dan lebih cepat.

```python run
baris = []
for i in range(1, 4):
    baris.append(f"{i} x 7 = {i * 7}")
print("\n".join(baris))
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
```

<!-- quiz -->
1. Dengan `s = "python"`, apa hasil `s[1:4]`?
   - [ ] `pyt`
   - [x] `yth`
   - [ ] `ytho`
   > Slice dimulai di indeks 1 (`y`) dan berhenti sebelum indeks 4, jadi mengambil indeks 1, 2, dan 3.
2. Apa yang terjadi setelah `s = "hi"` lalu `s.upper()` di barisnya sendiri?
   - [x] Tidak ada yang berubah: `upper()` mengembalikan string baru yang lalu dibuang
   - [ ] `s` menjadi `"HI"`
   - [ ] Error, string tidak punya method `upper`
   > String bersifat immutable. Hasilnya harus disimpan: `s = s.upper()`.
3. f-string mana yang mencetak `3.14` dari `pi = 3.14159`?
   - [ ] `f"{pi:2}"`
   - [x] `f"{pi:.2f}"`
   - [ ] `f"{pi:.2%}"`
   > `.2f` berarti fixed-point dengan dua desimal. `.2%` akan mengalikan dengan 100 dan menambah tanda persen.
4. Bagaimana mengubah `"a,b,c"` menjadi `["a", "b", "c"]`?
   - [ ] `list("a,b,c")`
   - [ ] `"a,b,c".join(",")`
   - [x] `"a,b,c".split(",")`
   > `split` memotong di setiap pemisah. `list()` akan menghasilkan setiap karakter, termasuk komanya.
<!-- /quiz -->
