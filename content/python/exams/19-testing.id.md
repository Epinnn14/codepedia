---
title: Ujian: Pengujian
---

<!-- quiz -->
1. Sebuah tes gagal. Apa yang pasti kamu ketahui?
   - [ ] Kodenya salah
   - [x] Kode dan tesnya tidak sepakat
   - [ ] Tesnya salah
   > Kedua sisi bisa salah; baca nilai yang diharapkan dan yang sebenarnya lalu putuskan.
2. Mengapa `assert` tidak boleh dipakai memvalidasi input pengguna di program sungguhan?
   - [ ] Lambat
   - [x] Python melewati assert saat dijalankan dengan `-O`
   - [ ] Tidak bisa membandingkan string
   > Munculkan `ValueError` untuk input yang salah; simpan `assert` untuk pemeriksaan saat pengembangan dan di tes.
3. Apa yang dilakukan `pytest.mark.parametrize`?
   - [x] Menjalankan satu fungsi tes dengan banyak set input
   - [ ] Membuat tes berjalan paralel
   - [ ] Melewati tes
   > Setiap set parameter menjadi kasus tes tersendiri dengan hasil lolos atau gagalnya sendiri.
4. Apa yang sebaiknya di-mock dalam unit test?
   - [ ] Semua yang dipanggil fungsi
   - [x] Hal di luar kendalimu: jaringan, jam, keacakan
   - [ ] Tidak pernah apa pun
   > Mock batas-batasnya agar hasilnya bisa diulang, tetapi biarkan logika milikmu tetap asli.
<!-- /quiz -->

<!-- task -->
## Buat tesnya lolos

Kode awal berisi fungsi `slugify(title)` yang punya bug, ditambah tes yang ditulis dengan `assert`. Slug adalah judul dalam huruf kecil, dengan setiap rangkaian karakter yang bukan huruf atau angka diganti satu `-`, dan tanpa `-` di awal atau akhir. Perbaiki fungsinya agar semua tes lolos; program lalu mencetak `all tests pass` dan slug dari baris input.

```python starter
import re


def slugify(title):
    # tulis kodemu di sini
    return title.lower().replace(" ", "-")


assert slugify("Hello World") == "hello-world"
assert slugify("  Python 3.14: what's new?  ") == "python-3-14-what-s-new"
assert slugify("a--b") == "a-b"
assert slugify("!!!") == ""
print("all tests pass")
print(slugify(input()))
```

```python solution
import re


def slugify(title):
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower())
    return slug.strip("-")


assert slugify("Hello World") == "hello-world"
assert slugify("  Python 3.14: what's new?  ") == "python-3-14-what-s-new"
assert slugify("a--b") == "a-b"
assert slugify("!!!") == ""
print("all tests pass")
print(slugify(input()))
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
?! ?!
out:
all tests pass
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Teori.** Tes yang ditulis sebagai baris `assert` menjelaskan perilaku yang diharapkan dengan tepat; setiap assert yang gagal menunjuk kasus yang belum ditangani kode. Kasus tepian (spasi di awal, tanda baca, pemisah berulang, tidak ada yang tersisa) adalah tempat versi satu baris aslinya gagal.

**Praktik.** Regular expression `[^a-z0-9]+` mencocokkan satu atau lebih karakter yang bukan huruf kecil atau angka, dan `re.sub` mengganti setiap rangkaian dengan satu `-`; `strip("-")` membuang tanda strip di kedua ujung. Perhatikan bahwa `é` tidak termasuk `a-z`, jadi ia menjadi pemisah; mendukung huruf beraksen adalah kebutuhan baru dengan tes baru.
<!-- /task -->

<!-- task -->
## Menguji dengan jam palsu

`greeting(now)` harus mengembalikan `Good morning` dari 05:00 sampai 11:59, `Good afternoon` dari 12:00 sampai 17:59, dan `Good evening` selain itu. Fungsi ini menerima waktu sekarang sebagai parameter (`datetime.time`), sehingga bisa diuji tanpa jam sungguhan. Implementasikan. Program membaca waktu sebagai `HH:MM`, satu per baris, lalu mencetak salam untuk masing-masing.

```python starter
import sys
from datetime import time


def greeting(now: time) -> str:
    # tulis kodemu di sini
    return ""


for line in sys.stdin:
    print(greeting(time.fromisoformat(line.strip())))
```

```python solution
import sys
from datetime import time


def greeting(now: time) -> str:
    if time(5, 0) <= now < time(12, 0):
        return "Good morning"
    if time(12, 0) <= now < time(18, 0):
        return "Good afternoon"
    return "Good evening"


for line in sys.stdin:
    print(greeting(time.fromisoformat(line.strip())))
```

```tests
in:
07:30
out:
Good morning
---
in:
11:59
12:00
17:59
18:00
out:
Good morning
Good afternoon
Good afternoon
Good evening
---
in:
04:59
05:00
00:00
out:
Good evening
Good morning
Good evening
```

<!-- explain -->
**Teori.** Fungsi yang membaca jam sendiri memberi jawaban berbeda setiap kali dijalankan, sehingga tidak bisa diuji dengan andal. Mengoper waktu sebagai parameter (dependency injection) membuat hasilnya hanya bergantung pada input, yang bisa dikendalikan oleh tes.

**Praktik.** Tulis rentangnya sebagai interval setengah terbuka (`awal <= now < akhir`), sehingga 11:59 dan 12:00 berada di sisi yang benar tanpa celah atau tumpang tindih. Objek `datetime.time` dibandingkan menurut urutan waktu, sehingga kodenya tetap mudah dibaca.
<!-- /task -->
