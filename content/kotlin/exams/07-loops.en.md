---
title: Exam: Loops
---

<!-- quiz -->
1. How many times does `for (i in 1..10 step 3)` run?
   - [x] 4
   - [ ] 3
   - [ ] 10
   > i is 1, 4, 7 and 10.
2. What does `repeat(3) { … }` do?
   - [x] Runs the block 3 times
   - [ ] Repeats a string
   - [ ] Loops forever
   > The block receives the index 0, 1, 2.
3. What does `continue` do?
   - [x] Skips to the next iteration
   - [ ] Leaves the loop
   - [ ] Restarts the loop
   > break leaves the loop.
<!-- /quiz -->

<!-- task -->
## Multiplication table

Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.

```kotlin starter
fun main() {
    val n = readln().toInt()
    // your code here
}
```

```kotlin solution
fun main() {
    val n = readln().toInt()
    for (row in 1..n) {
        println((1..n).joinToString("") { col -> "%4d".format(row * col) })
    }
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Theory.** The `for` loop walks the rows and `(1..n).joinToString` builds the cells of one row, so the inner work runs n × n times. Building a row as one string and printing it once keeps cells and newlines together.

**Practice.** `"%4d"` right-aligns each product so the columns line up.
<!-- /task -->

<!-- task -->
## Collatz steps

Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`. Values can grow beyond 2 billion.

```kotlin starter
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val start = line.toLong()
        // your code here
    }
}
```

```kotlin solution
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val start = line.toLong()
        var n = start
        var peak = start
        var steps = 0
        while (n != 1L) {
            n = if (n % 2 == 0L) n / 2 else 3 * n + 1
            peak = maxOf(peak, n)
            steps++
        }
        println("$start: $steps steps, peak $peak")
    }
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Theory.** A `while` loop fits when the number of iterations is unknown; the condition is checked first, so a start of 1 runs zero steps. `Long` keeps `3n + 1` from overflowing, and comparing with `1L` keeps both sides `Long`.

**Practice.** `maxOf(peak, n)` updates the peak on every step without storing the sequence.
<!-- /task -->
