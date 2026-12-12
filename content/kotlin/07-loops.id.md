---
title: Perulangan
level: beginner
minutes: 20
summary: for atas range dan koleksi, withIndex, repeat, while dan do-while, break dan continue dengan label, dan fungsi koleksi sebagai pengganti loop.
---

## for

`for` di Kotlin beriterasi atas apa pun yang bisa diiterasi: range (`1..n`, `0 until n`, `n downTo 1 step 2`), list, map, dan string. `withIndex()` atau `forEachIndexed` juga memberi posisinya, dan `repeat(n) { }` menjalankan sebuah blok sebanyak n kali. Tidak ada `for (i = 0; …; i++)` gaya C.

```kotlin run
fun main() {
    for (row in 1..3) {
        for (col in 1..3) print("%4d".format(row * col))
        println()
    }
    for (i in 10 downTo 1 step 3) print("$i ")
    println()
    val prices = mapOf("tea" to 5000, "cake" to 18000)
    for ((item, price) in prices) println("$item costs $price")
    for ((i, letter) in listOf("a", "b", "c").withIndex()) print("$i:$letter ")
    println()
    repeat(3) { print("hip ") }
    println("hooray")
}
```
```output
   1   2   3
   2   4   6
   3   6   9
10 7 4 1 
tea costs 5000
cake costs 18000
0:a 1:b 2:c 
hip hip hip hooray
```

## while dan do-while

`while (kondisi)` mengulang selama kondisinya true dan bisa berjalan nol kali; `do { … } while (kondisi)` selalu berjalan setidaknya sekali. Pakai keduanya ketika jumlah iterasi tidak diketahui sebelumnya.

```kotlin run
fun main() {
    var n = 27L
    var steps = 0
    while (n != 1L) {
        n = if (n % 2 == 0L) n / 2 else 3 * n + 1
        steps++
    }
    println("collatz steps: $steps")

    var tries = 0
    do {
        tries++
    } while (tries < 0)
    println("do-while ran $tries time")
}
```
```output
collatz steps: 111
do-while ran 1 time
```

## break, continue, dan label

`continue` melompat ke iterasi berikutnya dan `break` keluar dari loop. **Label** seperti `outer@` di depan loop membuat `break@outer` bisa keluar dari beberapa loop bersarang sekaligus. Di dalam `forEach { }`, `return@forEach` biasa hanya melewati elemen saat ini; untuk keluar lebih awal yang sungguhan, loop `for` atau `find`, `any`, dan `first` lebih jelas.

```kotlin run
fun main() {
    val grid = listOf(listOf(3, 8, 1), listOf(9, 4, 7), listOf(2, 6, 5))
    val target = 4
    outer@ for ((r, row) in grid.withIndex()) {
        for ((c, value) in row.withIndex()) {
            if (value == target) {
                println("found $target at row $r, column $c")
                break@outer
            }
        }
    }

    val odd = mutableListOf<Int>()
    for (n in 1..10) {
        if (n % 2 == 0) continue
        if (n > 7) break
        odd += n
    }
    println(odd)
    println((1..10).filter { it % 2 == 1 }.takeWhile { it <= 7 })
}
```
```output
found 4 at row 1, column 1
[1, 3, 5, 7]
[1, 3, 5, 7]
```

<!-- quiz -->
1. Loop mana yang mencetak 0, 1, 2?
   - [x] `for (i in 0 until 3)`
   - [ ] `for (i in 0..3)`
   - [ ] `for (i in 1..3)`
   > 0..3 juga mencakup 3.
2. Apa yang dilakukan `break@outer`?
   - [x] Keluar dari loop yang diberi label outer@
   - [ ] Menghentikan program
   - [ ] Melewati satu iterasi
   > continue@outer juga ada.
3. Berapa kali `do { } while (false)` menjalankan isinya?
   - [x] Sekali
   - [ ] Nol kali
   - [ ] Selamanya
   > Kondisinya diperiksa setelah isinya.
4. Bagaimana mendapatkan indeks dan nilai di loop for?
   - [x] `for ((i, v) in list.withIndex())`
   - [ ] `for (i, v in list)`
   - [ ] `for (v in list) i++`
   > withIndex memberi pasangan IndexedValue.
<!-- /quiz -->
