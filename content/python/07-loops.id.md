---
title: Perulangan
level: beginner
minutes: 25
summary: Mengulang pekerjaan dengan for dan while, menghitung dengan range, enumerate dan zip, berhenti lebih awal dengan break dan continue, dan klausa else pada loop.
---

## for: sekali untuk tiap item

Loop `for` menjalankan bloknya sekali untuk setiap item dari sebuah *urutan*: list, string, rentang angka, baris-baris file. Variabel loop berisi tiap item secara bergiliran.

```python run
for buah in ["mangga", "durian", "salak"]:
    print("Aku suka", buah)

for huruf in "Go!":
    print(huruf)
```
```output
Aku suka mangga
Aku suka durian
Aku suka salak
G
o
!
```

## Menghitung dengan range

`range(stop)` menghasilkan `0, 1, …, stop - 1`. `range(start, stop)` mulai dari tempat lain, dan argumen ketiga menentukan langkahnya, boleh negatif. Seperti slice, nilai stop tidak pernah ikut, jadi `range(5)` berjalan lima kali.

```python run
for i in range(5):
    print(i, end=" ")
print()
for i in range(2, 11, 2):
    print(i, end=" ")
print()
for i in range(3, 0, -1):
    print(i, end="... ")
print("meluncur!")
```
```output
0 1 2 3 4 
2 4 6 8 10 
3... 2... 1... meluncur!
```

## while: selama kondisinya benar

`while` mengulang selama kondisinya benar, jadi sesuatu di dalam loop harus pada akhirnya membuatnya salah. Pakai `while` ketika kamu tidak tahu sebelumnya berapa putaran yang dibutuhkan.

```python run
saldo = 1_000_000
tahun = 0
while saldo < 2_000_000:
    saldo *= 1.06      # bunga 6% per tahun
    tahun += 1
print(f"Menjadi dua kali lipat setelah {tahun} tahun: {saldo:,.0f}")
```
```output
Menjadi dua kali lipat setelah 12 tahun: 2,012,196
```

Kondisi yang tidak pernah menjadi salah menghasilkan *loop tak berujung*. Di situs ini tombol Hentikan (dan batas 30 detik) mengakhirinya; di terminal tekan Ctrl+C.

## break dan continue

`break` langsung keluar dari loop. `continue` melewati sisa putaran ini dan lanjut ke item berikutnya.

```python run stdin="12\n-3\n7\nstop\n20\n"
total = 0
while True:
    isian = input("Angka (atau stop): ")
    if isian == "stop":
        break
    n = int(isian)
    if n < 0:
        print("  angka negatif diabaikan")
        continue
    total += n
print("Total:", total)
```
```output
Angka (atau stop): 12
Angka (atau stop): -3
  angka negatif diabaikan
Angka (atau stop): 7
Angka (atau stop): stop
Total: 19
```

`while True` dengan `break` di dalamnya adalah cara biasa menulis "ulangi sampai …" di Python, yang tidak punya loop `do … while`. Angka `20` setelah `stop` tidak pernah dibaca.

## enumerate dan zip

Jika kamu butuh posisi sekaligus itemnya, pakai `enumerate` daripada menghitung sendiri. Untuk menelusuri dua urutan berdampingan, pakai `zip`.

```python run
podium = ["Aisyah", "Budi", "Citra"]
for posisi, nama in enumerate(podium, start=1):
    print(posisi, nama)

harga = [12000, 8500, 23000]
for nama, h in zip(podium, harga):
    print(f"{nama} membayar {h:,}")
```
```output
1 Aisyah
2 Budi
3 Citra
Aisyah membayar 12,000
Budi membayar 8,500
Citra membayar 23,000
```

`zip` berhenti pada urutan yang lebih pendek. Menulis `for i in range(len(podium)):` lalu `podium[i]` memang berjalan, tetapi `enumerate` menyatakan maksudmu dan menghindari kesalahan selisih satu.

## Loop bersarang

Loop di dalam loop menjalankan loop dalam sampai selesai untuk setiap putaran loop luar.

```python run
for baris in range(1, 4):
    teks = ""
    for kolom in range(1, 4):
        teks += f"{baris * kolom:4}"
    print(teks)
```
```output
   1   2   3
   2   4   6
   3   6   9
```

`break` hanya keluar dari loop terdalam. Untuk berhenti dari beberapa tingkat sekaligus, taruh loop-nya di dalam fungsi lalu `return` (lihat [Fungsi](#/python/functions)).

## Klausa else pada loop

Loop `for` atau `while` boleh punya blok `else`. Blok itu berjalan ketika loop selesai dengan normal, dan dilewati ketika loop berakhir karena `break`. Ini menjawab "apakah pencariannya tidak menemukan apa-apa?" tanpa variabel penanda tambahan.

```python run
for n in [7, 11, 15, 21]:
    if n % 5 == 0:
        print("kelipatan 5 pertama:", n)
        break
else:
    print("tidak ada kelipatan 5")

for n in [7, 11, 13]:
    if n % 5 == 0:
        print("kelipatan 5 pertama:", n)
        break
else:
    print("tidak ada kelipatan 5")
```
```output
kelipatan 5 pertama: 15
tidak ada kelipatan 5
```

<!-- quiz -->
1. Berapa kali `for i in range(2, 8):` berjalan?
   - [ ] 7
   - [x] 6
   - [ ] 8
   > Ia menghasilkan 2, 3, 4, 5, 6, 7: nilai stop 8 tidak ikut.
2. Apa yang dilakukan `continue` di dalam loop?
   - [ ] Keluar dari loop
   - [x] Melewati sisa putaran ini dan memulai putaran berikutnya
   - [ ] Memulai ulang loop dari item pertama
   > `break` keluar dari loop; `continue` hanya melompat ke item berikutnya.
3. Kapan blok `else` milik loop dijalankan?
   - [ ] Ketika badan loop memunculkan error
   - [ ] Hanya ketika loop tidak pernah berjalan
   - [x] Ketika loop selesai tanpa `break`
   > `else` itu milik loop: ia berjalan kecuali `break` mengakhiri loop lebih awal.
4. Cara paling "Pythonic" mencetak tiap item beserta nomornya mulai dari 1?
   - [ ] `for i in range(len(xs)): print(i + 1, xs[i])`
   - [x] `for i, x in enumerate(xs, start=1): print(i, x)`
   - [ ] `for x in xs: print(xs.index(x) + 1, x)`
   > `enumerate` memberi posisi dan item sekaligus. `index` lambat dan salah ketika ada item yang sama.
<!-- /quiz -->
