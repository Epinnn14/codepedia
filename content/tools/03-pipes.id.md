---
title: Pipe dan alat pengolah teks
minutes: 30
summary: Standard input, output, dan error, mengalihkan dengan > dan >>, menyambung program-program kecil dengan pipe, serta alat teks grep, sort, uniq, wc, dan cut untuk menjawab pertanyaan tentang data dan log.
---

## Tiga aliran

Setiap program mendapat tiga **aliran** (stream): membaca **standard input** (stdin, keyboard secara bawaan), menulis hasil ke **standard output** (stdout), dan menulis masalah ke **standard error** (stderr). Kedua output tampil di layar kecuali kamu mengirimnya ke tempat lain.

<!-- diagram: shell-pipe -->

## Mengalihkan output ke file

```bash
grep ERROR server.log > errors.txt     # > : tulis stdout ke file (menggantinya)
grep WARN server.log >> errors.txt     # >> : tambahkan di akhir
python3 app.py 2> problems.txt         # 2> : stderr ke file
python3 app.py > out.txt 2>&1          # keduanya ke satu file
```

`>` diam-diam mengganti isi file, jadi pakai `>>` kalau maksudmu menambah.

## Pipe: output satu program menjadi input program berikutnya

**Pipe** `|` menyambungkan stdout satu perintah ke stdin perintah berikutnya. Alat-alat kecil yang masing-masing mengerjakan satu hal dengan baik bisa digabung menjadi jawaban:

```bash
cat sales.csv | grep Jakarta | wc -l
```

Ini membaca file, menyimpan baris yang menyebut Jakarta, lalu menghitungnya. Alat-alat yang paling sering kamu pakai:

| Alat | Fungsinya |
| --- | --- |
| `grep kata` | menyimpan baris yang berisi kata (`-i` abaikan huruf besar, `-v` baris lainnya, `-c` hitung) |
| `sort` | mengurutkan baris (`-n` sebagai angka, `-r` terbalik) |
| `uniq` | menggabungkan baris berulang yang bersebelahan (`-c` dengan hitungan); urutkan dulu |
| `wc -l` | menghitung baris |
| `cut -d, -f2` | menyimpan kolom ke-2 setiap baris, dipisah `,` |
| `head`, `tail` | baris-baris pertama atau terakhir |

## Pertanyaan tentang data

Berapa penjualan per kota? Ambil kolom kota, urutkan agar kota yang sama bersebelahan, lalu hitung:

```bash
cut -d, -f2 sales.csv | sort | uniq -c
```

Error mana yang paling sering terjadi di log? `grep ERROR server.log | sort | uniq -c | sort -rn | head` adalah pola yang akan kamu pakai bertahun-tahun. Coba di terminal latihan; file-filenya ada di `project/data`:

<!-- diagram: shell-sim-pipes -->

## Hal yang sama di Python

Pipe itu "baca baris, ubah, tulis baris", dan Python bisa melakukan hal yang sama ketika tugasnya terlalu besar untuk satu baris. Di sini data penjualan berupa string, bukan file:

```python run
sales = """date,city,product,qty
2025-07-01,Bandung,coffee,3
2025-07-01,Jakarta,tea,5
2025-07-02,Jakarta,coffee,2
2025-07-02,Surabaya,chips,7"""

from collections import Counter
cities = [line.split(",")[1] for line in sales.splitlines()[1:]]
for city, n in sorted(Counter(cities).items()):
    print(f"{n:7} {city}")
```
```output
      1 Bandung
      2 Jakarta
      1 Surabaya
```

Pakai shell untuk pertanyaan cepat dan bersih-bersih sekali jalan; tulis script ketika akan dijalankan lagi atau butuh logika sungguhan.

<!-- quiz -->
1. Apa yang dilakukan `|` di `grep ERROR server.log | wc -l`?
   - [x] Mengirim output grep sebagai input wc
   - [ ] Menjalankan kedua perintah bersamaan pada file
   - [ ] Menyimpan output ke file
   > Pipe menyambungkan stdout perintah kiri ke stdin perintah kanan.
2. Apa beda `>` dan `>>`?
   - [ ] Tidak ada
   - [x] `>` mengganti isi file; `>>` menambah di akhir
   - [ ] `>>` menulis error
   > Tertukar keduanya adalah cara klasik kehilangan isi file.
3. Kenapa `sort` dipakai sebelum `uniq -c`?
   - [x] uniq hanya menggabungkan baris berulang yang bersebelahan
   - [ ] uniq butuh angka
   - [ ] sort membuang duplikat
   > Mengurutkan menaruh baris yang sama berdampingan, sehingga uniq bisa menghitungnya.
4. Ke mana pesan error pergi secara bawaan?
   - [ ] Ke stdout
   - [x] Ke stderr, yang tetap tampil di layar walaupun stdout dialihkan
   - [ ] Ke file log
   > Karena itu `> out.txt` tetap menampilkan error; `2>` mengalihkannya.
<!-- /quiz -->
