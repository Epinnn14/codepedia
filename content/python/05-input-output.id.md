---
title: Input dan output
level: beginner
minutes: 20
summary: Membaca ketikan pengguna dengan input(), mengubahnya menjadi angka, membaca banyak baris dari standard input, dan menulis hasil serta error ke tempat yang tepat.
---

## Standard input dan output

Program berkomunikasi dengan dunia luar lewat tiga *stream*: **standard input** (yang diketik pengguna, atau file yang dialirkan masuk), **standard output** (hasil normal), dan **standard error** (peringatan dan error). `print` menulis ke standard output; `input` membaca satu baris dari standard input.

Di situs ini kotak **Input** di bawah contoh adalah standard input: setiap baris di dalamnya adalah satu baris yang bisa dibaca program. Baris yang dibaca dengan `input()` juga muncul di output, seperti di terminal saat kamu mengetiknya.

## Membaca satu baris dengan input()

`input(pertanyaan)` mencetak pertanyaannya, menunggu satu baris, lalu mengembalikannya sebagai **string**, tanpa baris baru di akhirnya.

```python run stdin="Sari\n"
nama = input("Siapa namamu? ")
print(f"Senang berkenalan, {nama}!")
print(f"Namamu terdiri dari {len(nama)} huruf.")
```
```output
Siapa namamu? Sari
Senang berkenalan, Sari!
Namamu terdiri dari 4 huruf.
```

Ganti nama di kotak Input lalu jalankan lagi.

## Angka dari input

`input` selalu memberi teks, walaupun pengguna mengetik angka. Ubah dengan `int()` atau `float()` sebelum berhitung; kalau tidak, `+` akan menyambung string, bukan menjumlahkan angka.

```python run stdin="12\n30\n"
a = input("Angka pertama: ")
b = input("Angka kedua: ")
print("Sebagai teks:", a + b)
print("Sebagai angka:", int(a) + int(b))
```
```output
Angka pertama: 12
Angka kedua: 30
Sebagai teks: 1230
Sebagai angka: 42
```

## Beberapa nilai dalam satu baris

Jika satu baris berisi beberapa nilai, `split()` memotongnya di spasi dan `map` mengonversi setiap potongan. Unpacking memasukkan potongan-potongan itu ke beberapa nama sekaligus.

```python run stdin="1.5 2 4\n"
panjang, lebar, tinggi = map(float, input().split())
print(f"Volume: {panjang * lebar * tinggi} meter kubik")
```
```output
1.5 2 4
Volume: 12.0 meter kubik
```

Jika jumlah nilai di baris itu berbeda dengan jumlah nama, Python memunculkan `ValueError`, tanda bahwa inputnya tidak seperti yang kamu harapkan.

## Membaca sampai input habis

Program pengolah data sering membaca setiap baris sampai input habis. `sys.stdin` bisa di-loop baris demi baris; setiap baris masih diakhiri `\n`, jadi `strip()` dulu.

```python run stdin="apel 3\npisang 5\nceri 12\n"
import sys

total = 0
for baris in sys.stdin:
    buah, jumlah = baris.split()
    total += int(jumlah)
    print(f"{buah:<8}{jumlah:>4}")
print(f"{'total':<8}{total:>4}")
```
```output
apel       3
pisang     5
ceri      12
total     20
```

Pola ini, baca, pecah, ubah, kumpulkan, adalah inti dari banyak sekali alat baris perintah. Di komputermu sendiri kamu bisa menjalankannya dengan `python3 hitung.py < buah.txt`.

## Output lebih detail

`print` mengubah setiap nilai menjadi teks dengan `str()`. Untuk mengatur tata letak, pakai format spec f-string (lihat [String dan teks](#/python/strings)). Untuk peringatan dan error, tulis ke **standard error** agar tidak tercampur dengan hasil asli program ketika output dialihkan ke file.

```python run
import sys

print("hasil: 42")
print("peringatan: memakai pengaturan bawaan", file=sys.stderr)
nilai = [3, 1, 2]
print(*nilai)              # * menyebar list menjadi argumen terpisah
print(*nilai, sep=", ")
```
```output
hasil: 42
3 1 2
3, 1, 2
peringatan: memakai pengaturan bawaan
```

Perhatikan bahwa peringatannya muncul di akhir. Standard output dan standard error adalah stream terpisah; situs ini menampilkan error setelah output normal, sedangkan terminal bisa menyelangnya secara berbeda.

## Ketika tidak ada input

`input()` memunculkan `EOFError` jika input sudah habis. Kosongkan kotak Input dan jalankan contoh ini: program meminta satu baris yang tidak ada.

```python run
jawab = input("Lanjut? ")
print("Kamu menjawab", jawab)
```
```output
Lanjut? Traceback (most recent call last):
  File "main.py", line 1, in <module>
    jawab = input("Lanjut? ")
EOFError: EOF when reading a line
```

Kamu akan belajar menanganinya dengan rapi memakai `try` dan `except` di [Error dan exception](#/python/errors).

<!-- quiz -->
1. Pengguna mengetik `5` untuk `x = input()`. Berapa `x * 2`?
   - [ ] `10`
   - [x] `"55"`
   - [ ] Error
   > `input` mengembalikan string `"5"`, dan mengalikan string dengan 2 mengulanginya. Ubah dulu dengan `int(x)`.
2. Bagaimana membaca dua bilangan bulat pada baris `"3 4"`?
   - [x] `a, b = map(int, input().split())`
   - [ ] `a, b = int(input())`
   - [ ] `a, b = input().split(int)`
   > `split()` menghasilkan `["3", "4"]` dan `map(int, …)` mengonversi setiap potongan sebelum di-unpack.
3. Ke mana sebaiknya program mencetak pesan error seperti `file tidak ditemukan`?
   - [ ] Standard input
   - [ ] Standard output
   - [x] Standard error, dengan `print(..., file=sys.stderr)`
   > Memisahkan error di stream sendiri berarti `python3 alat.py > hasil.txt` hanya menyimpan hasil yang sebenarnya.
4. Apa yang kamu dapat di setiap langkah `for baris in sys.stdin:`?
   - [ ] Satu kata
   - [x] Satu baris, masih diakhiri baris baru
   - [ ] Seluruh input sekaligus
   > Mengiterasi stream teks menghasilkan baris lengkap dengan `"\n"`, karena itu contohnya memanggil `split()` atau `strip()`.
<!-- /quiz -->
