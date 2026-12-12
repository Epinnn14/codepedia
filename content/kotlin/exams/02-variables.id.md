---
title: Ujian: Variabel dan tipe
---

<!-- quiz -->
1. Apa tipe `val n = 3_000_000_000`?
   - [x] Long, karena tidak muat di Int
   - [ ] Int
   - [ ] Double
   > Literal yang muat tetap Int.
2. Bisakah variabel bertipe `String` menyimpan null?
   - [x] Tidak, hanya String? yang bisa
   - [ ] Ya
   - [ ] Hanya di dalam fungsi
   > ? membuat sebuah tipe nullable.
3. Apakah `val x: Long = 5; val y: Int = x` bisa dikompilasi?
   - [x] Tidak, bilangan tidak pernah diubah secara implisit
   - [ ] Ya
   - [ ] Hanya dengan var
   > Tulis x.toInt().
<!-- /quiz -->

<!-- task -->
## Total belanja

Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah), dan `total <s + t>`. Subtotal bisa melebihi 4 miliar.

```kotlin starter
fun main() {
    val price = readln().toLong()
    val qty = readln().toInt()
    // tulis kodemu di sini
}
```

```kotlin solution
fun main() {
    val price = readln().toLong()
    val qty = readln().toInt()
    val subtotal = price * qty
    val tax = subtotal * 11 / 100
    println("subtotal $subtotal")
    println("tax $tax")
    println("total ${subtotal + tax}")
}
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
**Teori.** `Int` menampung sampai sekitar 2,1 miliar, jadi harga dibaca sebagai `Long`; `price * qty` lalu dihitung sebagai `Long` karena salah satu sisinya `Long`. Pembagian bilangan bulat membuang pecahan, yang berarti membulatkan ke bawah untuk bilangan positif.

**Praktik.** Kalikan sebelum membagi (`subtotal * 11 / 100`) agar pecahan hanya dibuang sekali.
<!-- /task -->

<!-- task -->
## Tukar dan jelaskan

Baca dua bilangan bulat `a` dan `b` (boleh negatif) ke dalam `var`. Tukar keduanya lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata>` dengan rata-rata satu angka di belakang koma.

```kotlin starter
fun main() {
    var a = readln().toInt()
    var b = readln().toInt()
    // tulis kodemu di sini
    println("a=$a b=$b")
}
```

```kotlin solution
fun main() {
    var a = readln().toInt()
    var b = readln().toInt()
    a = b.also { b = a }
    println("a=$a b=$b")
    println("sum=${a + b} average=%.1f".format((a + b) / 2.0))
}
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
**Teori.** `a = b.also { b = a }` mengevaluasi `b` lebih dulu, menjalankan bloknya (yang mengisi `b` dengan `a` lama), lalu memberikan nilai yang diingat itu ke `a`: pertukaran tanpa variabel sementara. Membagi dengan `2.0` membuatnya pembagian `Double`; `(a + b) / 2` akan membuang `.5`.

**Praktik.** `"%.1f".format(…)` mencetak tepat satu angka di belakang titik, jadi `3` menjadi `3.0`.
<!-- /task -->
