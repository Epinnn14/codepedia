---
title: Operators and expressions
level: beginner
minutes: 20
summary: Arithmetic with Int and Double, integer division and %, floorDiv and mod, comparison, == versus ===, logical operators, the Elvis operator, ranges with .. and until, and if as an expression.
---

## Arithmetic

With two integers, `/` truncates towards zero and `%` has the sign of the left side, as in Java and C: `-7 / 2` is `-3` and `-7 % 2` is `-1`. `floorDiv` and `mod` round down instead. With a `Double` on either side the result is a `Double`. There is no `**`; use `Math.pow` or `Int.pow` from `kotlin.math`.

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

`0.1 + 0.2` is not exactly `0.3`, as in every language with binary floating point; keep money in whole rupiah as `Long`. `"%d:%02d".format(…)` formats like C's `printf`.

## Comparison and equality

`==` compares **values** (it calls `equals`), so two strings with the same text are equal. `===` checks whether two references point at the **same object**. `<`, `>`, `<=`, `>=` work on numbers, strings and anything `Comparable`, and `compareTo` returns a negative number, zero or a positive number. `&&`, `||` and `!` are the logical operators; `&&` and `||` stop early.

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

Kotlin does not let you compare an `Int` with a `Double` using `==` (it does not compile), which avoids a whole class of bugs; convert one side first.

## Ranges, if-expressions and the Elvis operator

`1..5` is a range including 5, `1 until 5` (or `1..<5`) excludes it, `downTo` counts down and `step` skips. `in` tests membership. `if` is an **expression** that returns a value, so there is no separate ternary operator. `a ?: b` gives `a` unless it is `null`. Compound assignments `+=`, `-=`, `*=` and `++`/`--` work on `var`s.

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
1. What is `-7 / 2` in Kotlin?
   - [x] -3
   - [ ] -4
   - [ ] -3.5
   > (-7).floorDiv(2) gives -4.
2. What does `===` check?
   - [x] Whether two references point at the same object
   - [ ] Value equality
   - [ ] Type equality
   > == compares values.
3. How do you write "a if positive, otherwise b" in Kotlin?
   - [x] `if (x > 0) a else b`
   - [ ] `x > 0 ? a : b`
   - [ ] `a if x > 0 else b`
   > if is an expression.
4. What does `(1 until 4).toList()` return?
   - [x] [1, 2, 3]
   - [ ] [1, 2, 3, 4]
   - [ ] [0, 1, 2, 3]
   > 1..4 includes 4.
<!-- /quiz -->
