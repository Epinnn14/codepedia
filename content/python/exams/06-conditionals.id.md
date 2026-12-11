---
title: Ujian: Percabangan
---

<!-- quiz -->
1. Nilai mana yang dianggap salah dalam `if`?
   - [ ] Hanya `False`
   - [x] `False`, `None`, `0`, `""`, dan koleksi kosong
   - [ ] Semua string
   > Python menganggap nol, kosong, dan `None` sebagai salah; selain itu benar. Itulah sebabnya `if items:` memeriksa list yang tidak kosong.
2. Dalam rangkaian `if` / `elif`, berapa cabang yang dijalankan?
   - [ ] Setiap cabang yang kondisinya benar
   - [x] Paling banyak satu: yang pertama benar
   - [ ] Selalu tepat satu
   > Python memeriksa kondisi berurutan dan hanya menjalankan yang pertama benar. Tanpa `else`, bisa saja tidak ada yang dijalankan.
3. Apa hasil `"pass" if score >= 60 else "fail"` untuk `score = 60`?
   - [x] `"pass"`
   - [ ] `"fail"`
   - [ ] Error sintaks
   > Ekspresi kondisional memilih nilai pertama ketika kondisinya benar; 60 >= 60 bernilai benar.
4. Di `match command:`, apa yang dicocokkan `case _:`?
   - [ ] Hanya string kosong
   - [x] Apa pun yang tidak cocok dengan case sebelumnya
   - [ ] Hanya garis bawah
   > `_` adalah pola wildcard, seperti `else` terakhir.
<!-- /quiz -->

<!-- task -->
## Nilai huruf

Baca skor dari 0 sampai 100 lalu cetak nilai hurufnya: `A` untuk 85 ke atas, `B` untuk 70 sampai 84, `C` untuk 55 sampai 69, `D` untuk 40 sampai 54, dan `E` di bawah 40. Jika angkanya di luar 0 sampai 100, cetak `invalid`.

```python starter
score = int(input())
# tulis kodemu di sini
```

```python solution
score = int(input())
if not 0 <= score <= 100:
    print("invalid")
elif score >= 85:
    print("A")
elif score >= 70:
    print("B")
elif score >= 55:
    print("C")
elif score >= 40:
    print("D")
else:
    print("E")
```

```tests
in:
85
out:
A
---
in:
84
out:
B
---
in:
55
out:
C
---
in:
40
out:
D
---
in:
0
out:
E
---
in:
101
out:
invalid
---
in:
-5
out:
invalid
```

<!-- explain -->
**Teori.** Rangkaian `if`/`elif` berhenti di kondisi pertama yang benar, jadi setelah `score >= 85` gagal kamu sudah tahu skornya di bawah 85; tes berikutnya cukup `score >= 70`. Perbandingan berantai seperti `0 <= score <= 100` terbaca seperti matematika.

**Praktik.** Periksa kasus tidak valid lebih dulu (guard), lalu mulai dari nilai tertinggi ke bawah. Batas-batasnya adalah tempat kesalahan bersembunyi: uji 84, 85, 55, dan 40, persis yang dilakukan tes.
<!-- /task -->

<!-- task -->
## Jenis segitiga

Baca tiga panjang sisi (bilangan bulat) dalam satu baris. Cetak `not a triangle` jika tidak bisa membentuk segitiga (jumlah dua sisi mana pun harus lebih besar dari sisi ketiga), selain itu `equilateral` (semua sama), `isosceles` (tepat dua sama), atau `scalene` (semua berbeda).

```python starter
a, b, c = map(int, input().split())
# tulis kodemu di sini
```

```python solution
a, b, c = map(int, input().split())
if a + b <= c or a + c <= b or b + c <= a:
    print("not a triangle")
elif a == b == c:
    print("equilateral")
elif a == b or b == c or a == c:
    print("isosceles")
else:
    print("scalene")
```

```tests
in:
3 3 3
out:
equilateral
---
in:
5 5 8
out:
isosceles
---
in:
3 4 5
out:
scalene
---
in:
1 2 3
out:
not a triangle
---
in:
8 5 5
out:
isosceles
---
in:
10 1 1
out:
not a triangle
```

<!-- explain -->
**Teori.** Urutan penting dalam rangkaian `elif`: "equilateral" harus diperiksa sebelum "isosceles", karena tiga sisi sama juga punya dua sisi sama. `a == b == c` adalah perbandingan berantai yang berarti `a == b and b == c`.

**Praktik.** Tolak input yang mustahil lebih dulu. `1 2 3` tampak wajar tetapi rata: 1 + 2 tidak lebih besar dari 3. Mengurutkan sisi (`a, b, c = sorted(...)`) membuatmu cukup memeriksa `a + b <= c`.
<!-- /task -->
