---
title: Angka di dalam komputer
minutes: 30
summary: Biner dan heksadesimal, bit dan operasi bitwise, aritmetika modular dan di mana ia muncul (jam, hashing, digit pemeriksa), faktor persekutuan terbesar, bilangan prima, dan kenapa 0.1 + 0.2 bukan 0.3.
---

## Biner dan heksadesimal

Komputer menyimpan angka dalam **biner**, basis 2: setiap digit adalah **bit**, 0 atau 1, dan setiap posisi bernilai dua kali posisi di kanannya. **Heksadesimal**, basis 16, menulis empat bit sebagai satu digit (0 sampai 9, lalu a sampai f), karena itulah warna, alamat memori, dan hash ditulis dalam hex.

```python run
n = 202
print(bin(n), hex(n), oct(n))
print(int("11001010", 2), int("ca", 16))
print(f"{n:08b}")                 # 8 bit, diisi nol di depan
print(2 ** 8, 2 ** 16, 2 ** 32)   # berapa nilai yang muat dalam 8, 16, dan 32 bit
```
```output
0b11001010 0xca 0o312
202 202
11001010
256 65536 4294967296
```

## Operasi bitwise

Operator bitwise bekerja pada setiap bit: `&` (and), `|` (or), `^` (xor), `<<` dan `>>` (geser). Operator ini menyimpan beberapa tanda ya/tidak dalam satu angka, seperti izin file.

```python run
READ, WRITE, RUN = 0b100, 0b010, 0b001
perms = READ | WRITE              # 0b110 = 6
print(perms, bool(perms & WRITE), bool(perms & RUN))
print(5 << 1, 20 >> 2)            # menggeser menggandakan dan membagi dua
print(0b1010 ^ 0b0110)            # xor: bit yang berbeda
```
```output
6 True False
10 5
12
```

## Aritmetika modular

`a % n` adalah sisa pembagian dengan n, dan aritmetika "mod n" berputar seperti jam: pukul 10 ditambah 5 jam adalah pukul 3. Ini ada di mana-mana: hari dalam seminggu, hash table memilih bucket, warna yang berselang-seling, dan digit pemeriksa yang menangkap salah ketik.

```python run
print((10 + 5) % 12)                    # waktu di jam
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print(days[(0 + 100) % 7])              # 100 hari setelah hari Senin
print((17 * 3) % 5, ((17 % 5) * (3 % 5)) % 5)       # kecilkan dulu, jawabannya sama
print(pow(3, 200, 1000))                # 3**200 mod 1000, tanpa angka raksasa
```
```output
3
Wed
1 1
1
```

Dua baris terakhir menunjukkan kenapa mod sangat berguna: kamu bisa mengecilkan angka di setiap langkah dan jawabannya tetap sama, sehingga angkanya tetap kecil. Enkripsi modern dibangun di atas aritmetika seperti ini.

## FPB dan bilangan prima

**Faktor persekutuan terbesar** gcd(a, b) adalah angka terbesar yang membagi keduanya. Algoritma Euclid, berumur lebih dari 2 000 tahun, masih dipakai untuk menghitungnya: ganti (a, b) dengan (b, a mod b) sampai b bernilai 0.

```python run
import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

print(gcd(84, 36), math.gcd(84, 36))

def primes_up_to(n):
    is_prime = [True] * (n + 1)
    is_prime[0:2] = [False, False]
    for p in range(2, int(n ** 0.5) + 1):
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False
    return [i for i, ok in enumerate(is_prime) if ok]

print(primes_up_to(50))
```
```output
12 12
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
```

**Saringan Eratosthenes** mencoret kelipatan setiap bilangan prima; yang tersisa adalah bilangan prima.

## Kenapa 0.1 + 0.2 bukan 0.3

Desimal disimpan sebagai pecahan biner dengan jumlah bit tetap, dan 0.1 tidak punya bentuk biner yang tepat, sama seperti 1/3 tidak punya bentuk desimal yang tepat. Muncul kesalahan kecil:

```python run
from decimal import Decimal
import math

print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(Decimal("0.1") + Decimal("0.2"))
print(round(2.675, 2))   # 2.675 tersimpan sedikit di bawah 2.675
```
```output
0.30000000000000004 False
True
0.3
2.67
```

Bandingkan float dengan `math.isclose`, jangan `==`. Untuk uang, simpan satuan utuh (sen atau rupiah) sebagai integer, atau pakai `Decimal`.

<!-- quiz -->
1. Berapa nilai biner `1011` dalam desimal?
   - [x] 11
   - [ ] 13
   - [ ] 1011
   > 8 + 0 + 2 + 1 = 11.
2. Berapa `(23 + 15) % 24`, dibaca sebagai jam?
   - [ ] 38
   - [x] 14
   - [ ] 15
   > Pukul 23:00 ditambah 15 jam adalah pukul 14:00 keesokan harinya.
3. Bagaimana uang sebaiknya disimpan dalam program?
   - [ ] Sebagai float, misalnya 19.99
   - [x] Sebagai bilangan bulat dari satuan terkecil, atau sebagai Decimal
   - [ ] Sebagai teks
   > Float tidak bisa menyimpan kebanyakan desimal dengan tepat, dan kesalahannya menumpuk.
4. Apa yang dihitung algoritma Euclid?
   - [ ] Apakah sebuah angka prima
   - [x] Faktor persekutuan terbesar dari dua angka
   - [ ] Akar kuadrat
   > Ia mengulang (a, b) → (b, a mod b) sampai sisanya 0.
<!-- /quiz -->
