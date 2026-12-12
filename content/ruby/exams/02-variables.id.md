---
title: Ujian: Variabel dan tipe
---

<!-- quiz -->
1. Apa `(2**70).class`?
   - [x] Integer
   - [ ] Float
   - [ ] Error luapan
   > Integer membesar sesuai kebutuhan.
2. Apa yang dilakukan `Integer("3.5")`?
   - [x] Me-raise ArgumentError
   - [ ] Mengembalikan 3
   - [ ] Mengembalikan 4
   > "3.5".to_i akan mengembalikan 3.
3. Apa itu `:paid`?
   - [x] Symbol, sebuah nama yang immutable
   - [ ] String
   - [ ] Konstanta
   > Symbol sering dipakai sebagai key hash.
<!-- /quiz -->

<!-- task -->
## Total belanja

Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah), dan `total <s + t>`. Subtotal bisa melebihi 4 miliar. Jaga setiap nilai tetap Integer.

```ruby starter
price = gets.to_i
qty = gets.to_i
# tulis kodemu di sini
```

```ruby solution
price = gets.to_i
qty = gets.to_i
subtotal = price * qty
tax = subtotal * 11 / 100
puts "subtotal #{subtotal}", "tax #{tax}", "total #{subtotal + tax}"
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
**Teori.** Integer Ruby tidak punya batas ukuran, jadi 12 miliar tetap tepat. `subtotal * 0.11` akan menjadi Float dan bisa tercetak sebagai `1320000000.0000002`; `subtotal * 11 / 100` tetap Integer, dan `/` pada bilangan bulat membulatkan ke bawah.

**Praktik.** `gets.to_i` mengabaikan baris baru di akhir, jadi tidak butuh `chomp` untuk bilangan.
<!-- /task -->

<!-- task -->
## Tukar dan jelaskan

Baca dua bilangan bulat `a` dan `b` (boleh negatif). Tukar keduanya dengan parallel assignment lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata>` dengan rata-rata satu angka di belakang koma.

```ruby starter
a = gets.to_i
b = gets.to_i
# tulis kodemu di sini
puts "a=#{a} b=#{b}"
```

```ruby solution
a = gets.to_i
b = gets.to_i
a, b = b, a
puts "a=#{a} b=#{b}"
puts format("sum=%d average=%.1f", a + b, (a + b) / 2.0)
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
**Teori.** `a, b = b, a` mengevaluasi sisi kanan lebih dulu lalu mengisi keduanya, jadi tidak butuh variabel sementara. Membagi dengan `2.0` membuatnya pembagian Float; `(a + b) / 2` akan menjadi pembagian bilangan bulat, yang juga membulatkan **ke bawah** untuk bilangan negatif.

**Praktik.** `%.1f` mencetak tepat satu angka di belakang titik, jadi `3` menjadi `3.0`.
<!-- /task -->
