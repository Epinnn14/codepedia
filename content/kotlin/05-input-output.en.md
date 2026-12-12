---
title: Input and output
level: beginner
minutes: 20
summary: Reading lines with readln and readlnOrNull, generateSequence over lines, split and toIntOrNull, format for aligned output, System.err, and buildString for long output.
---

## Reading input

`readln()` returns the next line of standard input without its newline and throws at the end of input; `readlnOrNull()` returns `null` there instead, so `while (true) { val line = readlnOrNull() ?: break … }` reads every line. `generateSequence(::readlnOrNull)` turns the lines into a sequence you can process with `map` and `filter`. `split(" ")` gives words, and `toInt()` or `toIntOrNull()` converts them.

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

`val (name, age) = list` is a **destructuring declaration**: it takes the first two elements. The last line shows the danger of hiding bad input: `?: 0.0` turns `x` into zero and the sum looks fine.

## Validating input

For line-oriented input, check every line and report problems instead of crashing or guessing. `toIntOrNull()` returns `null` for anything that is not a whole number (it accepts a leading `-` or `+` but no spaces), so `?:` or an `if` handles both cases in one place.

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

`when` without an argument works like an `if`/`else if` chain (lesson 6). Note that `"2147483648"` does not fit an `Int`, so `toIntOrNull` returns `null`; use `toLongOrNull` for larger numbers.

## Writing output

`println` and `print` write to standard output; `System.err.println` writes to standard error, which stays visible when output is redirected. `"%-8s%3d %8d".format(…)` builds aligned columns: a number is the width and `-` left-aligns. For long output, `buildString` or `joinToString("\n")` collects the lines and prints once.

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
1. What does `readlnOrNull()` return at the end of input?
   - [x] null
   - [ ] An empty string
   - [ ] It throws
   > readln() throws instead.
2. What is `" 5".toIntOrNull()`?
   - [x] null
   - [ ] 5
   - [ ] 0
   > Spaces are not allowed; trim first.
3. What does `val (a, b) = "x y".split(" ")` do?
   - [x] Puts "x" in a and "y" in b
   - [ ] Creates a pair
   - [ ] A syntax error
   > It uses component1() and component2().
4. Where should error messages for the user go?
   - [x] System.err
   - [ ] println
   - [ ] A comment
   > They stay visible when output is redirected.
<!-- /quiz -->
