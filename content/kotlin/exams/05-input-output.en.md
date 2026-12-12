---
title: Exam: Input and output
---

<!-- quiz -->
1. What does `readln()` do at the end of input?
   - [x] Throws an exception
   - [ ] Returns null
   - [ ] Returns ""
   > readlnOrNull() returns null.
2. What is `"12abc".toIntOrNull()`?
   - [x] null
   - [ ] 12
   - [ ] 0
   > toInt() would throw.
3. What does `"%-6s|".format("ab")` produce?
   - [x] "ab    |"
   - [ ] "    ab|"
   - [ ] "ab|"
   > - left-aligns.
<!-- /quiz -->

<!-- task -->
## Receipt table

Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.

```kotlin starter
fun main() {
    var grand = 0L
    for (line in generateSequence(::readlnOrNull)) {
        val (name, qty, price) = line.split(" ")
        // your code here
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
**Theory.** In a format string the number after `%` is a minimum width: `%8d` pads on the left (right-aligned) and `%-8s` on the right (left-aligned). Longer values are printed in full. `val (name, qty, price) = …` destructures the three words.

**Practice.** Keeping a running `grand` total while printing each row avoids a second pass.
<!-- /task -->

<!-- task -->
## Line checker

Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (only digits, with an optional leading `-`; no spaces, no `+`). Then print `sum <s>` of the valid numbers.

```kotlin starter
val CLEAN_INT = Regex("""-?\d+""")

fun main() {
    var sum = 0L
    for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
        val n = i + 1
        // your code here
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
**Theory.** `toIntOrNull()` accepts a leading `+`, which this task forbids, so the regular expression `-?\d+` decides first; `matches` requires the **whole** line to fit, so spaces are rejected too. `toIntOrNull()` then still guards against numbers too large for an `Int`. A raw string (`"""…"""`) keeps the backslash in `\d` without escaping.

**Practice.** `when` without an argument orders the three cases from most specific to the general one.
<!-- /task -->
