---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Apa yang dilakukan `readln()` di akhir input?
   - [x] Melempar exception
   - [ ] Mengembalikan null
   - [ ] Mengembalikan ""
   > readlnOrNull() mengembalikan null.
2. Berapa `"12abc".toIntOrNull()`?
   - [x] null
   - [ ] 12
   - [ ] 0
   > toInt() akan melempar exception.
3. Apa hasil `"%-6s|".format("ab")`?
   - [x] "ab    |"
   - [ ] "    ab|"
   - [ ] "ab|"
   > - meratakan ke kiri.
<!-- /quiz -->

<!-- task -->
## Tabel struk

Setiap baris input berisi `nama jumlah harga`. Cetak satu baris per barang: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3 kolom, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8 kolom. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 kolom diikuti total keseluruhan rata kanan dalam 8 kolom.

```kotlin starter
fun main() {
    var grand = 0L
    for (line in generateSequence(::readlnOrNull)) {
        val (name, qty, price) = line.split(" ")
        // tulis kodemu di sini
    }
    println("-".repeat(20))
}
```

```kotlin solution
fun main() {
    var grand = 0L
    for (line in generateSequence(::readlnOrNull)) {
        val (name, qty, price) = line.split(" ")
        val total = qty.toLong() * price.toLong()
        grand += total
        println("%-8s%3d %8d".format(name, qty.toInt(), total))
    }
    println("-".repeat(20))
    println("%-12s%8d".format("TOTAL", grand))
}
```

```tests
in:
tea 2 5000
cake 1 18000
out:
tea       2    10000
cake      1    18000
--------------------
TOTAL          28000
---
in:
rice 10 12500
out:
rice     10   125000
--------------------
TOTAL         125000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1        1
b         2        4
c         3        9
--------------------
TOTAL             14
```

<!-- explain -->
**Teori.** Di string format, bilangan setelah `%` adalah lebar minimum: `%8d` menambah spasi di kiri (rata kanan) dan `%-8s` di kanan (rata kiri). Nilai yang lebih panjang dicetak utuh. `val (name, qty, price) = …` membongkar ketiga kata itu.

**Praktik.** Menyimpan total berjalan `grand` sambil mencetak setiap baris menghindari pembacaan kedua kalinya.
<!-- /task -->

<!-- task -->
## Pemeriksa baris

Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` jika bukan bilangan bulat yang bersih (hanya angka, boleh diawali `-`; tanpa spasi, tanpa `+`). Lalu cetak `sum <s>` dari bilangan yang valid.

```kotlin starter
val CLEAN_INT = Regex("""-?\d+""")

fun main() {
    var sum = 0L
    for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
        val n = i + 1
        // tulis kodemu di sini
    }
    println("sum $sum")
}
```

```kotlin solution
val CLEAN_INT = Regex("""-?\d+""")

fun main() {
    var sum = 0L
    for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
        val n = i + 1
        val value = if (CLEAN_INT.matches(line)) line.toIntOrNull() else null
        when {
            line.isEmpty() -> println("$n: empty")
            value == null -> println("$n: bad \"$line\"")
            else -> {
                sum += value
                println("$n: ok $value")
            }
        }
    }
    println("sum $sum")
}
```

```tests
in:
21
12abc

-4
out:
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
---
in:
x
out:
1: bad "x"
sum 0
---
in:
 5
5 
+7
out:
1: bad " 5"
2: bad "5 "
3: bad "+7"
sum 0
```

<!-- explain -->
**Teori.** `toIntOrNull()` menerima `+` di depan, yang dilarang soal ini, jadi regular expression `-?\d+` memutuskan lebih dulu; `matches` mensyaratkan **seluruh** baris cocok, jadi spasi juga ditolak. `toIntOrNull()` lalu tetap menjaga dari bilangan yang terlalu besar untuk `Int`. Raw string (`"""…"""`) mempertahankan backslash di `\d` tanpa escape.

**Praktik.** `when` tanpa argumen mengurutkan ketiga kasus dari yang paling spesifik sampai yang umum.
<!-- /task -->
