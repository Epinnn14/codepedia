---
title: Input dan output
level: beginner
minutes: 20
summary: Membaca baris dengan readln dan readlnOrNull, generateSequence atas baris, split dan toIntOrNull, format untuk output yang rata, System.err, dan buildString untuk output panjang.
---

## Membaca input

`readln()` mengembalikan baris berikutnya dari standard input tanpa baris barunya dan melempar exception di akhir input; `readlnOrNull()` justru mengembalikan `null` di sana, jadi `while (true) { val line = readlnOrNull() ?: break … }` membaca setiap baris. `generateSequence(::readlnOrNull)` mengubah baris-baris itu menjadi sequence yang bisa diolah dengan `map` dan `filter`. `split(" ")` memberi kata, dan `toInt()` atau `toIntOrNull()` mengubahnya.

```kotlin run stdin="Sari 24\n1.5 2.25\n3 x\n"
fun main() {
    val (name, age) = readln().split(" ")
    println("$name will be ${age.toInt() + 1} next year")

    for (line in generateSequence(::readlnOrNull)) {
        val numbers = line.split(" ").map { it.toDoubleOrNull() ?: 0.0 }
        println("sum ${numbers.sum()}")
    }
}
```
```output
Sari will be 25 next year
sum 3.75
sum 3.0
```

`val (name, age) = list` adalah **destructuring declaration**: ia mengambil dua elemen pertama. Baris terakhir menunjukkan bahayanya menyembunyikan input yang buruk: `?: 0.0` mengubah `x` menjadi nol dan jumlahnya tampak baik-baik saja.

## Memvalidasi input

Untuk input per baris, periksa setiap baris dan laporkan masalahnya alih-alih crash atau menebak. `toIntOrNull()` mengembalikan `null` untuk apa pun yang bukan bilangan bulat (ia menerima `-` atau `+` di depan tetapi tidak menerima spasi), jadi `?:` atau `if` menangani kedua kasus di satu tempat.

```kotlin run stdin="21\n12abc\n\n-4\n"
fun main() {
    var n = 0
    var sum = 0L
    while (true) {
        val line = readlnOrNull() ?: break
        n++
        val value = line.toIntOrNull()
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
    println(listOf(" 5", "+7", "1_000", "2147483648").map { it.toIntOrNull() })
}
```
```output
1: ok 21
2: bad "12abc"
3: empty
4: ok -4
sum 17
[null, 7, null, null]
```

`when` tanpa argumen bekerja seperti rantai `if`/`else if` (pelajaran 6). Perhatikan bahwa `"2147483648"` tidak muat di `Int`, jadi `toIntOrNull` mengembalikan `null`; pakai `toLongOrNull` untuk bilangan yang lebih besar.

## Menulis output

`println` dan `print` menulis ke standard output; `System.err.println` menulis ke standard error, yang tetap terlihat ketika output dialihkan. `"%-8s%3d %8d".format(…)` membangun kolom yang rata: bilangan adalah lebarnya dan `-` meratakan ke kiri. Untuk output panjang, `buildString` atau `joinToString("\n")` mengumpulkan baris lalu mencetaknya sekali.

```kotlin run
fun main() {
    val items = listOf(Triple("tea", 2, 5000), Triple("cake", 1, 18000), Triple("rice", 10, 12500))
    val rows = items.map { (name, qty, price) -> "%-8s%3d %8d".format(name, qty, qty * price) }
    val grand = items.sumOf { (_, qty, price) -> qty * price }
    println(rows.joinToString("\n"))
    println("-".repeat(20))
    println("%-12s%8d".format("TOTAL", grand))
    System.err.println("report printed")
}
```
```output
tea       2    10000
cake      1    18000
rice     10   125000
--------------------
TOTAL         153000
report printed
```

<!-- quiz -->
1. Apa yang dikembalikan `readlnOrNull()` di akhir input?
   - [x] null
   - [ ] String kosong
   - [ ] Ia melempar exception
   > readln() justru melempar exception.
2. Berapa `" 5".toIntOrNull()`?
   - [x] null
   - [ ] 5
   - [ ] 0
   > Spasi tidak diizinkan; trim dulu.
3. Apa yang dilakukan `val (a, b) = "x y".split(" ")`?
   - [x] Menaruh "x" di a dan "y" di b
   - [ ] Membuat pair
   - [ ] Error sintaks
   > Ia memakai component1() dan component2().
4. Ke mana pesan error untuk pengguna sebaiknya ditulis?
   - [x] System.err
   - [ ] println
   - [ ] Komentar
   > Pesannya tetap terlihat ketika output dialihkan.
<!-- /quiz -->
