---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `-7 % 3` in Kotlin?
   - [x] -1
   - [ ] 2
   - [ ] 1
   > (-7).mod(3) gives 2.
2. What does `"a" == "a"` compare?
   - [x] Values, with equals
   - [ ] References only
   - [ ] Lengths
   > === compares references.
3. What does `x ?: 0` give when x is null?
   - [x] 0
   - [ ] null
   - [ ] An exception
   > This is the Elvis operator.
<!-- /quiz -->

<!-- task -->
## Time split

Read a number of seconds (0 or more, fits in an Int). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.

```kotlin starter
fun main() {
    val total = readln().toInt()
    // your code here
}
```

```kotlin solution
fun main() {
    val total = readln().toInt()
    val hours = total / 3600
    val minutes = total % 3600 / 60
    val seconds = total % 60
    println("%d:%02d:%02d".format(hours, minutes, seconds))
}
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Theory.** `/` on integers gives the whole quotient and `%` the remainder. `total % 3600` is what is left after whole hours, and dividing that by 60 gives the minutes; `/` and `%` have the same precedence and run left to right.

**Practice.** `%02d` pads an integer to two digits with a leading zero.
<!-- /task -->

<!-- task -->
## Safe add

Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in a `UByte` (at most `UByte.MAX_VALUE`), otherwise `a+b=overflow`.

```kotlin starter
fun main() {
    while (true) {
        val line = readlnOrNull() ?: break
        val (a, b) = line.split(" ").map { it.toInt() }
        // your code here
    }
}
```

```kotlin solution
fun main() {
    while (true) {
        val line = readlnOrNull() ?: break
        val (a, b) = line.split(" ").map { it.toInt() }
        val sum = a + b
        if (sum > UByte.MAX_VALUE.toInt()) {
            println("$a+$b=overflow")
        } else {
            println("$a+$b=$sum ${if (sum % 2 == 0) "even" else "odd"}")
        }
    }
}
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Theory.** The numbers are added as `Int`, so the sum itself never overflows; comparing it with `UByte.MAX_VALUE.toInt()` (255) decides whether it would fit in one unsigned byte. Converting `256.toUByte()` would silently wrap to 0, which is why the check comes first.

**Practice.** Because `if` is an expression, the parity word is chosen inside the template.
<!-- /task -->
