---
title: Ujian: Variabel, nilai, dan tipe
---

<!-- quiz -->
1. Apa tipe `var x = 2.5;`?
   - [x] double
   - [ ] float
   - [ ] decimal
   > 2.5f adalah float, 2.5m adalah decimal.
2. Tipe mana yang sebaiknya menyimpan jumlah uang?
   - [x] decimal
   - [ ] double
   - [ ] float
   > decimal menyimpan pecahan basis 10 secara tepat.
3. Apa yang disyaratkan `const int Max = 10;`?
   - [x] Nilai yang diketahui saat kompilasi
   - [ ] Tidak ada, nilai apa pun boleh
   - [ ] Class statis
   > Pakai readonly untuk nilai yang dihitung saat berjalan.
<!-- /quiz -->

<!-- task -->
## Total belanja

Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah), dan `total <s + t>`. Subtotal bisa melebihi 2 miliar.

```csharp starter
long price = long.Parse(Console.ReadLine()!);
int qty = int.Parse(Console.ReadLine()!);
// tulis kodemu di sini
```

```csharp solution
long price = long.Parse(Console.ReadLine()!);
int qty = int.Parse(Console.ReadLine()!);
long subtotal = price * qty;
long tax = subtotal * 11 / 100;
Console.WriteLine($"subtotal {subtotal}");
Console.WriteLine($"tax {tax}");
Console.WriteLine($"total {subtotal + tax}");
```

```tests
in:
12500
3
out:
subtotal 37500
tax 4125
total 41625
---
in:
999
1
out:
subtotal 999
tax 109
total 1108
---
in:
3000000000
4
out:
subtotal 12000000000
tax 1320000000
total 13320000000
```

<!-- explain -->
**Teori.** `int` menampung sampai sekitar 2,1 miliar; `long` menampung nilai 64-bit. `price * qty` dihitung sebagai `long` karena salah satu operandnya `long`, jadi 3.000.000.000 × 4 tidak meluap. Pembagian bilangan bulat membuang pecahan, yang berarti membulatkan ke bawah untuk bilangan positif.

**Praktik.** Kalikan sebelum membagi (`subtotal * 11 / 100`) agar pecahan hanya dibuang sekali di akhir.
<!-- /task -->

<!-- task -->
## Tukar dan jelaskan

Baca dua bilangan bulat `a` dan `b` (boleh negatif). Tukar keduanya dengan assignment tuple lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata>` dengan rata-rata satu angka di belakang koma.

```csharp starter
int a = int.Parse(Console.ReadLine()!);
int b = int.Parse(Console.ReadLine()!);
// tulis kodemu di sini
Console.WriteLine($"a={a} b={b}");
```

```csharp solution
int a = int.Parse(Console.ReadLine()!);
int b = int.Parse(Console.ReadLine()!);
(a, b) = (b, a);
Console.WriteLine($"a={a} b={b}");
double average = (a + b) / 2.0;
Console.WriteLine($"sum={a + b} average={average:F1}");
```

```tests
in:
3
8
out:
a=8 b=3
sum=11 average=5.5
---
in:
-4
10
out:
a=10 b=-4
sum=6 average=3.0
---
in:
7
-7
out:
a=-7 b=7
sum=0 average=0.0
```

<!-- explain -->
**Teori.** `(a, b) = (b, a);` membangun tuple dari nilai lama lalu memberikannya, jadi tidak butuh variabel sementara. Membagi dengan `2.0` membuat pembagiannya bertipe `double`; `(a + b) / 2` akan membuang `.5`.

**Praktik.** Penentu format `:F1` di string interpolasi mencetak tepat satu angka di belakang titik, jadi `3` menjadi `3.0`.
<!-- /task -->
