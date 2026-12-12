---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. Does the Kotlin compiler force you to catch exceptions?
   - [x] No, all exceptions are unchecked
   - [ ] Yes, like Java
   - [ ] Only IOException
   > Choose where to handle them.
2. What does `check(stack.isNotEmpty())` throw when the stack is empty?
   - [x] IllegalStateException
   - [ ] IllegalArgumentException
   - [ ] Nothing
   > require throws IllegalArgumentException.
3. What is `runCatching { "x".toInt() }.getOrNull()`?
   - [x] null
   - [ ] 0
   - [ ] An exception
   > The failure is captured in the Result.
<!-- /quiz -->

<!-- task -->
## Config validator

Each line is `key=value`. Write `fun parseLine(line: String): Pair<String, Int>` that throws a custom `ConfigException` with the message `missing '='`, `empty key` or `bad number` (the value must be a whole number from 0 to 65535). Trim spaces around key and value. Catch the exception per line and print `<key> = <value>` or `line <n>: <message>`.

```kotlin starter
class ConfigException(message: String) : Exception(message)

fun parseLine(line: String): Pair<String, Int> {
    // your code here
    return "" to 0
}

fun main() {
    for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
    }
}
```

```kotlin solution
class ConfigException(message: String) : Exception(message)

fun parseLine(line: String): Pair<String, Int> {
    if ('=' !in line) throw ConfigException("missing '='")
    val key = line.substringBefore('=').trim()
    val value = line.substringAfter('=').trim()
    if (key.isEmpty()) throw ConfigException("empty key")
    val number = value.toIntOrNull()?.takeIf { it in 0..65_535 } ?: throw ConfigException("bad number")
    return key to number
}

fun main() {
    for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
        try {
            val (key, value) = parseLine(line)
            println("$key = $value")
        } catch (e: ConfigException) {
            println("line ${i + 1}: ${e.message}")
        }
    }
}
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Theory.** A custom exception class lets the caller catch exactly the errors this parser reports, while other exceptions, which would be bugs, still surface. `throw` is an expression, so `?: throw …` turns "not a valid number" into an exception in one line; `takeIf` returns `null` when the range check fails. `substringBefore`/`substringAfter` split at the first `=`.

**Practice.** The `try` sits inside the loop, so one bad line does not stop the rest.
<!-- /task -->

<!-- task -->
## Safe division chain

Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn with integer division. Write `fun chain(words: List<String>): Long` that converts every word with `toLong()` first (throwing `NumberFormatException` for a bad word) and lets a zero divisor throw `ArithmeticException`. Print the result, `invalid` or `undefined`.

```kotlin starter
fun chain(words: List<String>): Long {
    // your code here
    return 0
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val words = line.trim().split(" ")
    }
}
```

```kotlin solution
fun chain(words: List<String>): Long {
    val nums = words.map { it.toLong() }
    return nums.drop(1).fold(nums.first()) { value, d -> value / d }
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val words = line.trim().split(" ")
        val result = try {
            chain(words).toString()
        } catch (e: NumberFormatException) {
            "invalid"
        } catch (e: ArithmeticException) {
            "undefined"
        }
        println(result)
    }
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Theory.** `toLong()` throws `NumberFormatException` for text that is not a number, and dividing a `Long` by zero throws `ArithmeticException`; separate `catch` blocks handle each. Converting every word with `map` before dividing means a bad word is reported even when a zero comes first. Because `try` is an expression, its value is assigned directly.

**Practice.** `fold` starts from the first number and divides by each remaining one.
<!-- /task -->
