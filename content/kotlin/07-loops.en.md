---
title: Loops
level: beginner
minutes: 20
summary: for over ranges and collections, withIndex, repeat, while and do-while, break and continue with labels, and collection functions as loops.
---

## for

Kotlin's `for` iterates over anything iterable: ranges (`1..n`, `0 until n`, `n downTo 1 step 2`), lists, maps and strings. `withIndex()` or `forEachIndexed` gives the position too, and `repeat(n) { }` runs a block n times. There is no C-style `for (i = 0; …; i++)`.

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

## while and do-while

`while (condition)` repeats while the condition is true and may run zero times; `do { … } while (condition)` always runs at least once. Use them when the number of iterations is not known in advance.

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

## break, continue and labels

`continue` skips to the next iteration and `break` leaves the loop. A **label** such as `outer@` before a loop lets `break@outer` leave several nested loops at once. Inside `forEach { }` a plain `return@forEach` only skips the current element; for real early exits, a `for` loop or `find`, `any` and `first` are clearer.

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
1. Which loop prints 0, 1, 2?
   - [x] `for (i in 0 until 3)`
   - [ ] `for (i in 0..3)`
   - [ ] `for (i in 1..3)`
   > 0..3 also includes 3.
2. What does `break@outer` do?
   - [x] Leaves the loop labelled outer@
   - [ ] Breaks the program
   - [ ] Skips one iteration
   > continue@outer also exists.
3. How many times does `do { } while (false)` run its body?
   - [x] Once
   - [ ] Zero times
   - [ ] Forever
   > The condition is checked after the body.
4. How do you get index and value in a for loop?
   - [x] `for ((i, v) in list.withIndex())`
   - [ ] `for (i, v in list)`
   - [ ] `for (v in list) i++`
   > withIndex gives IndexedValue pairs.
<!-- /quiz -->
