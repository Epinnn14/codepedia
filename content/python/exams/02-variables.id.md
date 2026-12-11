---
title: Ujian: Variabel, nilai, dan tipe
---

<!-- quiz -->
1. Setelah `x = 5` lalu `x = x + 2`, berapa nilai `x`?
   - [ ] 5
   - [x] 7
   - [ ] Error: `x` tidak boleh ada di kedua sisi
   > Sisi kanan dihitung dulu dengan nilai lama (5 + 2), lalu nama `x` diikat ke hasilnya.
2. Apa `type(input())` ketika pengguna mengetik `42`?
   - [ ] `int`
   - [x] `str`
   - [ ] `float`
   > `input()` selalu mengembalikan string. Ubah dengan `int(...)` atau `float(...)` sebelum berhitung.
3. Apa yang dilakukan `int("3.7")`?
   - [ ] Mengembalikan 3
   - [ ] Mengembalikan 4
   - [x] Memunculkan `ValueError`
   > `int()` pada string hanya menerima teks bilangan bulat. Pakai `int(float("3.7"))` untuk mendapat 3, atau `round(float(...))` untuk 4.
4. Nama mana yang mengikuti gaya Python untuk variabel?
   - [ ] `TotalHarga`
   - [x] `total_harga`
   - [ ] `total-harga`
   > Variabel memakai `snake_case`. `CapWords` untuk class, dan `-` tidak boleh dipakai di nama karena artinya minus.
<!-- /quiz -->

<!-- task -->
## Persegi panjang

Baca lebar dan tinggi sebuah persegi panjang (dua bilangan bulat, satu per baris). Cetak luasnya di baris pertama dan kelilingnya di baris kedua.

```text
input:  4      output: 12
        3              14
```

```python starter
width = input()
height = input()
# tulis kodemu di sini
```

```python solution
width = int(input())
height = int(input())
print(width * height)
print(2 * (width + height))
```

```tests
in:
4
3
out:
12
14
---
in:
10
10
out:
100
40
---
in:
1
250
out:
250
502
---
in:
0
7
out:
0
14
```

<!-- explain -->
**Teori.** `input()` menghasilkan teks, jadi `"4" * "3"` error dan `"4" + "3"` menjadi `"43"`. Mengonversi dengan `int()` mengubah teks menjadi angka yang bisa dihitung.

**Praktik.** Konversi sedini mungkin (`width = int(input())`), sehingga semua baris berikutnya bekerja dengan angka. Kurung penting pada keliling: `2 * width + height` tidak sama dengan `2 * (width + height)`.
<!-- /task -->

<!-- task -->
## Celsius ke Fahrenheit

Baca suhu dalam derajat Celsius (bisa berdesimal) lalu cetak dalam Fahrenheit dengan tepat satu angka desimal. Rumusnya `F = C × 9 / 5 + 32`.

```text
input: 36.6     output: 97.9
```

```python starter
celsius = input()
# tulis kodemu di sini
```

```python solution
celsius = float(input())
fahrenheit = celsius * 9 / 5 + 32
print(f"{fahrenheit:.1f}")
```

```tests
in:
36.6
out:
97.9
---
in:
100
out:
212.0
---
in:
-40
out:
-40.0
---
in:
0
out:
32.0
```

<!-- explain -->
**Teori.** `float()` menerima `100` maupun `36.6`. Float disimpan dalam biner, sehingga hasilnya bisa seperti `97.88000000000001`; format `:.1f` membulatkan ke satu desimal untuk tampilan tanpa mengubah nilainya.

**Praktik.** Pakai `float`, bukan `int`: `int("36.6")` memunculkan `ValueError`. Tes mengharapkan `212.0`, bukan `212`, dan itulah yang dihasilkan `:.1f`.
<!-- /task -->
