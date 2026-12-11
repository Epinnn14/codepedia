---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Apa yang dikembalikan fungsi tanpa `return`?
   - [ ] `0`
   - [x] `None`
   - [ ] Error
   > Setiap fungsi mengembalikan sesuatu; tanpa `return`, nilainya `None`.
2. Pada `def f(a, b=2)`, `f(5)` membuat `b` bernilai berapa?
   - [ ] 5
   - [x] 2
   - [ ] `None`
   > `b` tetap bernilai bawaan 2 karena hanya `a` yang dioper.
3. Variabel yang diberi nilai di dalam fungsi adalah…
   - [ ] Global di mana-mana
   - [x] Lokal untuk panggilan itu
   - [ ] Dipakai bersama semua fungsi
   > Penugasan di dalam fungsi membuat nama lokal yang hilang ketika panggilan selesai.
4. Apa yang wajib dimiliki setiap fungsi rekursif?
   - [ ] Loop
   - [x] Kasus dasar yang menghentikan panggilan
   - [ ] Variabel global
   > Tanpa kasus dasar panggilan tidak pernah berhenti dan Python memunculkan `RecursionError`.
<!-- /quiz -->

<!-- task -->
## Bilangan prima sampai n

Tulis fungsi `is_prime(n)` yang mengembalikan `True` jika `n` prima. Lalu baca `n` dan cetak semua bilangan prima dari 2 sampai `n` dalam satu baris, dipisah spasi (cetak baris kosong jika tidak ada).

```python starter
def is_prime(n):
    # tulis kodemu di sini
    return False


n = int(input())
print(" ".join(str(k) for k in range(2, n + 1) if is_prime(k)))
```

```python solution
def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


n = int(input())
print(" ".join(str(k) for k in range(2, n + 1) if is_prime(k)))
```

```tests
in:
10
out:
2 3 5 7
---
in:
2
out:
2
---
in:
1
out:

---
in:
30
out:
2 3 5 7 11 13 17 19 23 29
---
in:
97
out:
2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
```

<!-- explain -->
**Teori.** Fungsi membungkus satu tugas di balik sebuah nama, sehingga kode utama terbaca seperti kalimat. `return` langsung mengakhiri fungsi, sehingga keluar lebih awal (`return False` pada pembagi pertama) terasa wajar.

**Praktik.** Cukup coba pembagi sampai akar kuadrat (`d * d <= n`): jika `n` punya faktor lebih besar dari itu, ia pasti juga punya faktor yang lebih kecil. Tangani 0 dan 1 lebih dulu, karena keduanya bukan prima.
<!-- /task -->

<!-- task -->
## Faktor persekutuan terbesar

Tulis fungsi **rekursif** `gcd(a, b)` dengan aturan Euclid: `gcd(a, 0) = a` dan `gcd(a, b) = gcd(b, a % b)`. Baca dua bilangan bulat tidak negatif dalam satu baris lalu cetak faktor persekutuan terbesarnya.

```python starter
def gcd(a, b):
    # tulis kodemu di sini
    return a


a, b = map(int, input().split())
print(gcd(a, b))
```

```python solution
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)


a, b = map(int, input().split())
print(gcd(a, b))
```

```tests
in:
48 18
out:
6
---
in:
17 5
out:
1
---
in:
0 9
out:
9
---
in:
100 0
out:
100
---
in:
1071 462
out:
21
```

<!-- explain -->
**Teori.** Fungsi rekursif memanggil dirinya sendiri pada masalah yang lebih kecil dan butuh kasus dasar. Setiap panggilan punya frame sendiri dengan `a` dan `b` miliknya; `a % b` mengecilkan angkanya dengan cepat, sehingga input besar pun hanya butuh sedikit panggilan.

**Praktik.** Letakkan kasus dasar (`b == 0`) di awal. Kembalikan hasil panggilan rekursifnya (`return gcd(...)`); memanggil tanpa `return` membuang jawabannya dan fungsi mengembalikan `None`.
<!-- /task -->
