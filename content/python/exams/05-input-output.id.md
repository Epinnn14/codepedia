---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Bagaimana membaca tiga angka yang diberikan dalam satu baris, seperti `3 8 1`?
   - [ ] `a, b, c = int(input())`
   - [x] `a, b, c = map(int, input().split())`
   - [ ] `a = input(); b = input(); c = input()`
   > `split()` memotong baris menjadi bagian dan `map(int, ...)` mengonversi masing-masing; unpacking membagikannya.
2. Apa hasil `f"{3.14159:.2f}"`?
   - [x] `3.14`
   - [ ] `3.15`
   - [ ] `3.1`
   > `.2f` berarti format desimal tetap dengan dua angka di belakang koma, dibulatkan.
3. Bagaimana membaca setiap baris sampai input habis?
   - [ ] `while True: input()` saja
   - [x] `for line in sys.stdin:`
   - [ ] `input(all=True)`
   > Loop atas `sys.stdin` berhenti di akhir input. `input()` justru memunculkan `EOFError` di sana.
4. Apa hasil `print("a", "b", sep="-", end="!\n")`?
   - [ ] `a b!`
   - [x] `a-b!`
   - [ ] `a-b-!`
   > `sep` ada di antara argumen dan `end` setelah argumen terakhir.
<!-- /quiz -->

<!-- task -->
## Jumlah dan rata-rata

Baris pertama berisi `n`, baris kedua berisi `n` bilangan bulat dipisah spasi (n ≥ 1). Cetak jumlahnya di baris pertama dan rata-ratanya dengan dua desimal di baris kedua.

```text
input: 4             output: 20
       2 9 4 5               5.00
```

```python starter
n = int(input())
# tulis kodemu di sini
```

```python solution
n = int(input())
numbers = list(map(int, input().split()))
total = sum(numbers)
print(total)
print(f"{total / n:.2f}")
```

```tests
in:
4
2 9 4 5
out:
20
5.00
---
in:
1
7
out:
7
7.00
---
in:
3
1 2 2
out:
5
1.67
---
in:
5
-3 0 3 10 -10
out:
0
0.00
```

<!-- explain -->
**Teori.** Satu `input()` membaca satu baris, berapa pun angka di dalamnya. `split()` mengubahnya menjadi list string dan `map(int, ...)` mengonversi masing-masing. Pembagian `/` selalu menghasilkan float, yang ditampilkan `:.2f` dengan dua desimal.

**Praktik.** Membaca angka dengan `n` kali `input()` gagal di sini, karena semua angka ada di baris yang sama. Pakai `sum()` alih-alih loop manual, dan format hanya saat mencetak.
<!-- /task -->

<!-- task -->
## Struk

Setiap baris input berisi nama barang (satu kata) dan harga (bilangan bulat), dipisah spasi, sampai input habis. Cetak setiap barang sebagai satu baris dengan nama rata kiri dalam 10 karakter dan harga rata kanan dalam 8, lalu satu baris berisi 18 `-`, lalu `TOTAL` dengan perataan yang sama.

```text
input:  tea 4500        output: tea           4500
        bread 12000             bread        12000
                                ------------------
                                TOTAL        16500
```

```python starter
import sys

total = 0
for line in sys.stdin:
    # tulis kodemu di sini
    pass
```

```python solution
import sys

total = 0
for line in sys.stdin:
    name, price = line.split()
    price = int(price)
    total += price
    print(f"{name:<10}{price:>8}")
print("-" * 18)
print(f"{'TOTAL':<10}{total:>8}")
```

```tests
in:
tea 4500
bread 12000
out:
tea           4500
bread        12000
------------------
TOTAL        16500
---
in:
rice 72000
out:
rice         72000
------------------
TOTAL        72000
---
in:
a 1
b 2
c 3
out:
a                1
b                2
c                3
------------------
TOTAL            6
```

<!-- explain -->
**Teori.** Spesifikasi format mengatur lebar dan perataan: `:<10` mengisi spasi di kanan sampai 10 karakter, `:>8` mengisi di kiri sampai 8. Loop atas `sys.stdin` membaca baris sampai input habis.

**Praktik.** Simpan total berjalan sambil mencetak tiap baris, dan cetak totalnya setelah loop, bukan di dalamnya. Meratakan `TOTAL` dengan `:<10` yang sama menjaga kolom tetap lurus.
<!-- /task -->
