---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Blok mana yang hanya berjalan jika blok `try` tidak memunculkan apa pun?
   - [ ] `except`
   - [x] `else`
   - [ ] `finally`
   > `else` berjalan saat berhasil, `finally` selalu berjalan, `except` berjalan saat ada error yang cocok.
2. Mengapa exception buatan sendiri sebaiknya mewarisi `Exception`?
   - [x] Agar `except Exception` dan class dasar milikmu bisa menangkapnya
   - [ ] Karena Python melarang class lain
   - [ ] Agar lebih cepat
   > Exception membentuk hierarki; mewarisi `Exception` (bukan `BaseException`) menaruh milikmu di tempat yang diharapkan penanganan error biasa.
3. Apa yang ditambahkan `raise ValueError("bad") from e`?
   - [ ] Menyembunyikan `e`
   - [x] Mencatat `e` sebagai penyebab, ditampilkan di traceback
   - [ ] Mengulang
   > Chaining menjaga error aslinya tetap terlihat sambil memberi pesan yang lebih jelas.
4. Apa salahnya `except:` polos di sekitar seluruh program?
   - [ ] Tidak ada
   - [x] Ia juga menelan bug bahkan Ctrl+C, menyembunyikan masalah sebenarnya
   - [ ] Error sintaks
   > Tangkap exception spesifik yang bisa kamu tangani dan biarkan sisanya terlihat.
<!-- /quiz -->

<!-- task -->
## Membaca angka dengan aman

Baca baris sampai input habis. Setiap baris seharusnya berisi bilangan bulat. Cetak jumlah angka yang valid di baris pertama dan banyaknya baris tidak valid di baris kedua. Pakai `try`/`except ValueError`, bukan pemeriksaan string. Baris kosong dihitung tidak valid.

```python starter
import sys

total = 0
bad = 0
for line in sys.stdin:
    # tulis kodemu di sini
    pass
print(total)
print(bad)
```

```python solution
import sys

total = 0
bad = 0
for line in sys.stdin:
    try:
        total += int(line)
    except ValueError:
        bad += 1
print(total)
print(bad)
```

```tests
in:
10
20
abc
-5
out:
25
1
---
in:
x
y
out:
0
2
---
in:
7

3.5
 8 
out:
15
2
---
in:
100
out:
100
0
```

<!-- explain -->
**Teori.** `int()` memunculkan `ValueError` untuk teks yang bukan bilangan bulat, termasuk `3.5` dan baris kosong, dan ia mengabaikan spasi di sekitarnya serta karakter baris baru. EAFP ("lebih mudah minta maaf daripada minta izin") berarti mencoba konversinya lalu menangani kegagalannya.

**Praktik.** Buat blok `try` sekecil mungkin: hanya baris yang bisa gagal. Tangkap `ValueError` secara spesifik, agar bug sungguhan seperti salah ketik nama variabel tetap terlihat.
<!-- /task -->

<!-- task -->
## Kalkulator aman

Setiap baris berisi `a op b` dengan bilangan bulat dan `op` salah satu dari `+ - * /`. Cetak hasil setiap baris (untuk `/` cetak hasil float dengan dua desimal). Alih-alih crash, cetak `error: division by zero` untuk pembagi nol, `error: bad number` jika a atau b bukan bilangan bulat, dan `error: unknown operator` untuk operator lain.

```python starter
import sys


def calc(a: int, op: str, b: int):
    # tulis kodemu di sini
    return 0


for line in sys.stdin:
    x, op, y = line.split()
    print(calc(int(x), op, int(y)))
```

```python solution
import sys


class UnknownOperator(Exception):
    pass


def calc(a: int, op: str, b: int) -> str:
    if op == "+":
        return str(a + b)
    if op == "-":
        return str(a - b)
    if op == "*":
        return str(a * b)
    if op == "/":
        return f"{a / b:.2f}"
    raise UnknownOperator(op)


for line in sys.stdin:
    x, op, y = line.split()
    try:
        print(calc(int(x), op, int(y)))
    except ZeroDivisionError:
        print("error: division by zero")
    except ValueError:
        print("error: bad number")
    except UnknownOperator:
        print("error: unknown operator")
```

```tests
in:
6 * 7
7 / 2
out:
42
3.50
---
in:
1 / 0
out:
error: division by zero
---
in:
two + 2
5 % 2
9 - 12
out:
error: bad number
error: unknown operator
-3
---
in:
10 / 4
0 - 0
out:
2.50
0
```

<!-- explain -->
**Teori.** Kegagalan yang berbeda memunculkan jenis exception berbeda: `ZeroDivisionError` dari `/`, `ValueError` dari `int()`. Exception buatan sendiri (`UnknownOperator`) memberi nama pada kasus error milikmu sehingga pemanggil bisa menangkapnya. Beberapa klausa `except` menangani setiap kasus secara berbeda.

**Praktik.** Biarkan `calc` melaporkan masalah dengan memunculkan exception, lalu tentukan cara mencetaknya di satu tempat (loop-nya). Perhatikan bahwa `int(x)` dijalankan sebelum `calc` dipanggil, jadi `ValueError` berasal dari konversi; letakkan di dalam `try`.
<!-- /task -->
