---
title: Operator dan ekspresi
level: beginner
minutes: 20
summary: Aritmetika dengan Int dan Double, pembagian bilangan bulat dan %, floorDiv dan mod, perbandingan, == dibanding ===, operator logika, operator Elvis, range dengan .. dan until, serta if sebagai ekspresi.
---

## Aritmetika

Dengan dua bilangan bulat, `/` memotong ke arah nol dan `%` mengikuti tanda sisi kiri, seperti di Java dan C: `-7 / 2` adalah `-3` dan `-7 % 2` adalah `-1`. `floorDiv` dan `mod` justru membulatkan ke bawah. Dengan `Double` di salah satu sisi hasilnya `Double`. Tidak ada `**`; pakai `Math.pow` atau `pow` dari `kotlin.math`.

```kotlin run
import kotlin.math.pow

fun main() {
    println("${7 + 2} ${7 - 2} ${7 * 2}")
    println("${7 / 2} ${-7 / 2} ${7 % 3} ${-7 % 3} ${(-7).floorDiv(2)} ${(-7).mod(3)}")
    println("${7 / 2.0} ${2.0.pow(10)} ${0.1 + 0.2} ${1.0 / 0}")
    val seconds = 3725
    println("%d:%02d:%02d".format(seconds / 3600, seconds % 3600 / 60, seconds % 60))
}
```
```output
9 5 14
3 -3 1 -1 -4 2
3.5 1024.0 0.30000000000000004 Infinity
1:02:05
```

`0.1 + 0.2` tidak persis `0.3`, seperti di setiap bahasa dengan floating point biner; simpan uang dalam rupiah bulat sebagai `Long`. `"%d:%02d".format(…)` memformat seperti `printf` di C.

## Perbandingan dan kesetaraan

`==` membandingkan **nilai** (ia memanggil `equals`), jadi dua string dengan teks yang sama dianggap sama. `===` memeriksa apakah dua referensi menunjuk ke **objek yang sama**. `<`, `>`, `<=`, `>=` bekerja pada bilangan, string, dan apa pun yang `Comparable`, dan `compareTo` mengembalikan bilangan negatif, nol, atau positif. `&&`, `||`, dan `!` adalah operator logika; `&&` dan `||` berhenti lebih awal.

```kotlin run
fun main() {
    val a = "kopi"
    val b = StringBuilder("ko").append("pi").toString()
    println("${a == b} ${a === b}")
    println("${1.compareTo(2)} ${"b".compareTo("a")} ${"apple" < "banana"}")
    val age = 20
    val member = false
    println("${age >= 18 && !member} ${age < 13 || member}")
    println(1 == 1.0.toInt())
}
```
```output
true false
-1 1 true
true false
true
```

Kotlin tidak membolehkan membandingkan `Int` dengan `Double` memakai `==` (tidak bisa dikompilasi), yang menghindari satu golongan bug; ubah salah satu sisinya dulu.

## Range, if sebagai ekspresi, dan operator Elvis

`1..5` adalah range yang mencakup 5, `1 until 5` (atau `1..<5`) tidak mencakupnya, `downTo` menghitung mundur, dan `step` melompati. `in` menguji keanggotaan. `if` adalah **ekspresi** yang mengembalikan nilai, jadi tidak ada operator ternary terpisah. `a ?: b` memberi `a` kecuali nilainya `null`. Assignment gabungan `+=`, `-=`, `*=`, serta `++`/`--` bekerja pada `var`.

```kotlin run
fun main() {
    val settings = mapOf("theme" to "dark")
    val theme = settings["theme"] ?: "light"
    val lang = settings["lang"] ?: "id"
    println("$theme $lang")

    val stock = 0
    val label = if (stock > 0) "in stock" else "sold out"
    println(label)

    println((1..5).toList())
    println((1 until 5).toList())
    println((10 downTo 1 step 3).toList())
    println("${5 in 1..5} ${'k' in 'a'..'z'}")

    var total = 10_000
    total += 2_500
    total *= 2
    var i = 5
    println("$total ${i++} $i ${++i}")
}
```
```output
dark id
sold out
[1, 2, 3, 4, 5]
[1, 2, 3, 4]
[10, 7, 4, 1]
true true
25000 5 6 7
```

<!-- quiz -->
1. Berapa `-7 / 2` di Kotlin?
   - [x] -3
   - [ ] -4
   - [ ] -3.5
   > (-7).floorDiv(2) memberi -4.
2. Apa yang diperiksa `===`?
   - [x] Apakah dua referensi menunjuk ke objek yang sama
   - [ ] Kesetaraan nilai
   - [ ] Kesetaraan tipe
   > == membandingkan nilai.
3. Bagaimana menulis "a jika positif, selain itu b" di Kotlin?
   - [x] `if (x > 0) a else b`
   - [ ] `x > 0 ? a : b`
   - [ ] `a if x > 0 else b`
   > if adalah ekspresi.
4. Apa yang dikembalikan `(1 until 4).toList()`?
   - [x] [1, 2, 3]
   - [ ] [1, 2, 3, 4]
   - [ ] [0, 1, 2, 3]
   > 1..4 mencakup 4.
<!-- /quiz -->
