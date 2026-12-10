---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Apa itu Python, bagaimana kodemu menjadi program yang berjalan, dan fungsi print yang akan kamu pakai di setiap pelajaran.
---

## Apa itu Python

Python adalah bahasa pemrograman serbaguna yang dibuat oleh Guido van Rossum dan pertama dirilis tahun 1991. Tujuan desainnya adalah kode yang terbaca hampir seperti bahasa Inggris: simbolnya sedikit, blok kode ditandai dengan indentasi (bukan kurung kurawal), dan pustaka standarnya sudah membawa alat untuk file, tanggal, matematika, JSON, jaringan, dan banyak lagi.

Python dipakai di back end web (Django, FastAPI), analisis data dan machine learning (pandas, NumPy, PyTorch), skrip dan otomasi, sains, dan banyak kursus pemrograman pertama. Seluruh jilid ini memakai Python 3; Python 2 sudah tidak didukung sejak 2020.

## Bagaimana kodemu dijalankan

<!-- diagram: how-code-runs -->

Setiap bahasa mengubah kode sumber menjadi program yang berjalan dengan cara berbeda. C, Rust, dan Go **mengompilasi** seluruh program menjadi kode mesin sebelum dijalankan. Python terasa **diinterpretasi**: kamu memberinya sebuah file dan ia langsung berjalan. Sebenarnya CPython (Python standar) lebih dulu mengompilasi file-mu menjadi *bytecode*, yaitu daftar instruksi yang ringkas, lalu sebuah mesin virtual menjalankan bytecode itu satu instruksi demi satu instruksi. Langkah kompilasi itu tidak pernah terlihat, karena itulah siklus ubah, jalankan, ubah lagi terasa sangat langsung.

Di situs ini Python-mu berjalan di CPython 3.14 yang dikompilasi ke WebAssembly (Pyodide), di dalam browser-mu. Tidak ada yang dikirim ke server.

## Program pertamamu

Program adalah daftar instruksi yang dijalankan dari atas ke bawah. Fungsi `print` menulis satu baris teks ke layar. Tekan **Jalankan**, lalu ubah teksnya dan jalankan lagi.

```python run title="halo.py"
print("Halo, dunia!")
print("Python menjalankan baris-baris ini dari atas ke bawah.")
```
```output
Halo, dunia!
Python menjalankan baris-baris ini dari atas ke bawah.
```

Teks di dalam tanda kutip disebut *string*. Kutip tunggal dan ganda artinya sama di Python: `'hai'` dan `"hai"` bernilai sama.

## print bisa menerima beberapa nilai

`print` menerima nilai sebanyak apa pun, dipisahkan koma. Ia menaruh spasi di antaranya dan baris baru di akhir. Argumen kata kunci `sep` dan `end` mengubah keduanya.

```python run
print("Jawaban:", 42)
print(2026, 12, 10, sep="-")
print("tanpa baris baru", end=" ")
print("jadi ini melanjutkan baris yang sama")
```
```output
Jawaban: 42
2026-12-10
tanpa baris baru jadi ini melanjutkan baris yang sama
```

Angka tidak perlu tanda kutip. `print(2 + 3)` mencetak `5`, karena Python menghitung ekspresinya dulu sebelum mencetak.

## Komentar

Semua yang ada setelah `#` pada satu baris adalah *komentar*: Python mengabaikannya. Komentar menjelaskan **mengapa** kode melakukan sesuatu; kodenya sendiri sudah menunjukkan *apa* yang dilakukan.

```python run
# Seluruh baris ini adalah komentar.
print("Komentar tidak ikut dicetak")  # yang ini ada di akhir baris
```
```output
Komentar tidak ikut dicetak
```

## Ketika ada yang salah

Kesalahan adalah bagian dari pemrograman, dan pesan error Python memberi tahu apa yang salah dan di mana. Di sini `Print` ditulis dengan huruf P besar. Python membedakan huruf besar dan kecil, jadi ia tidak mengenal nama itu. Jalankan, lalu baca baris terakhir pesannya lebih dulu: baris itu menyebut jenis error-nya.

```python run
print("Baris ini berjalan")
Print("Yang ini tidak")
```
```output
Baris ini berjalan
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    Print("Yang ini tidak")
    ^^^^^
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

*Traceback* menunjukkan file, nomor baris, dan baris itu sendiri, dengan tanda di bawah bagian yang gagal. Perhatikan bahwa baris pertama tetap berjalan: Python berhenti pada error pertama yang ia temui saat menjalankan program.

## Menjalankan Python di komputermu sendiri

Pasang Python 3 dari [python.org](https://www.python.org/downloads/) (di macOS dan Linux biasanya sudah ada). Simpan kodemu di file seperti `halo.py` dan jalankan dari terminal:

```bash
python3 halo.py
```

Di Windows perintahnya biasanya `py halo.py`. Mengetik `python3` saja membuka *REPL* interaktif, tempat setiap baris langsung dijalankan begitu kamu menekan Enter; berguna untuk percobaan cepat.

<!-- quiz -->
1. Apa yang dicetak oleh `print("a", "b", sep="")`?
   - [ ] `a b`
   - [x] `ab`
   - [ ] `a,b`
   > `sep` adalah teks yang ditaruh di antara nilai-nilai. String kosong berarti tidak ada apa pun di antaranya.
2. Bagaimana CPython menjalankan sebuah file `.py`?
   - [ ] Mengompilasinya dulu menjadi kode mesin untuk prosesormu
   - [x] Mengompilasinya menjadi bytecode, lalu mesin virtual menjalankan bytecode itu
   - [ ] Mengirimnya ke server yang menjalankannya
   > Langkah bytecode itu tersembunyi dan cepat, sehingga terasa seperti interpretasi. Kompilasi ke kode mesin asli adalah yang dilakukan C, Rust, dan Go.
3. Sebuah program gagal dengan `NameError: name 'pritn' is not defined`. Apa penyebab paling mungkin?
   - [ ] Tanda kutipnya salah
   - [x] Ada nama yang salah ketik, sehingga Python tidak mengenalnya
   - [ ] Python belum terpasang
   > `NameError` berarti Python menemukan nama yang tidak pernah didefinisikan. Salah ketik dan huruf besar-kecil yang keliru adalah penyebab yang paling sering.
4. Apa yang dilakukan Python terhadap `# print("hai")`?
   - [ ] Mencetak `hai`
   - [ ] Memunculkan error
   - [x] Tidak ada, baris itu adalah komentar
   > Semua setelah `#` diabaikan, jadi baris yang dijadikan komentar tidak pernah berjalan. Mengomentari kode adalah cara umum untuk mematikannya sebentar.
<!-- /quiz -->
