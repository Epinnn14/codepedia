---
title: Testing and debugging
level: advanced
minutes: 25
summary: Unit tests with kotlin.test and JUnit 5, assertEquals and assertFailsWith, parameterised tests, a small check helper, require and check as runtime assertions, and debugging tools.
---

## Unit tests

Kotlin projects test with **kotlin.test** on top of JUnit 5 (or Kotest). A test is a function annotated `@Test` in `src/test/kotlin`; `assertEquals(expected, actual)` compares and prints both values on failure, and `assertFailsWith<SomeException> { … }` checks that code throws. `./gradlew test` runs them all.

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith

class PricesTest {
    @Test
    fun tenPercent() = assertEquals(45_000, discount(50_000, 10))

    @Test
    fun manyCases() {
        for ((price, percent, expected) in listOf(Triple(1000, 0, 1000), Triple(999, 50, 500))) {
            assertEquals(expected, discount(price, percent), "discount($price, $percent)")
        }
    }

    @Test
    fun negativePercentThrows() {
        assertFailsWith<IllegalArgumentException> { discount(100, -5) }
    }
}
```

```text
$ ./gradlew test
BUILD SUCCESSFUL: 3 tests completed, 0 failed
```

## A check helper

The core of a test framework is small: compare, and on failure print both values. Kotlin's reified type parameters are not needed for this; a generic function with `==` is enough.

```kotlin run
fun discount(price: Int, percent: Int): Int = price - price * percent / 100

fun initials(name: String) = name.split(" ").filter { it.isNotEmpty() }.joinToString("") { "${it[0]}." }

var run = 0
var failed = 0

fun <T> check(name: String, got: T, want: T) {
    run++
    if (got != want) {
        failed++
        println("FAIL $name: got $got, want $want")
    }
}

fun main() {
    check("10% off", discount(50_000, 10), 45_000)
    check("half of 999", discount(999, 50), 499)
    check("initials", initials("budi santoso"), "B.S.")
    check("one word", initials("Ana"), "A.")
    println("$run run, $failed failed")
}
```
```output
FAIL half of 999: got 500, want 499
FAIL initials: got b.s., want B.S.
4 run, 2 failed
```

Two checks fail for different reasons. `discount(999, 50)` is `500`, because `999 * 50 / 100` rounds the **discount** down to 499, so the expectation was wrong. `initials("budi santoso")` copies the letters as they are, so the **code** needs `uppercaseChar()`. Printing both values tells you which to fix.

## Runtime assertions and debugging

- `require` checks arguments and `check` checks state while the program runs; both are always on, unlike Java's `assert`.
- IntelliJ IDEA and Android Studio have breakpoints, a coroutine-aware debugger and evaluate-expression.
- Read a stack trace from the top: the exception and message, then the first line in your own code.
- **detekt** and **ktlint** find style problems and common bugs before the code runs.

```kotlin run
fun average(values: List<Int>): Double {
    require(values.isNotEmpty()) { "average needs at least one value" }
    return values.average()
}

class Stack {
    private val items = ArrayDeque<Int>()
    fun push(x: Int) = items.addLast(x)
    fun pop(): Int {
        check(items.isNotEmpty()) { "pop on an empty stack" }
        return items.removeLast()
    }
}

fun main() {
    println(average(listOf(2, 4, 9)))
    val s = Stack()
    s.push(1)
    println(s.pop())
    println(runCatching { s.pop() }.exceptionOrNull())
    println(average(emptyList()))
}
```
```output
5.0
1
java.lang.IllegalStateException: pop on an empty stack
Exception in thread "main" java.lang.IllegalArgumentException: average needs at least one value
    at average (Main.kt:2)
```

<!-- quiz -->
1. What is the order of arguments in `assertEquals`?
   - [x] Expected first, then actual
   - [ ] Actual first
   - [ ] It does not matter
   > Swapping them makes failure messages misleading.
2. How do you test that code throws IllegalArgumentException?
   - [x] `assertFailsWith<IllegalArgumentException> { … }`
   - [ ] try/catch and println
   - [ ] You cannot
   > It also returns the exception.
3. Are `require` and `check` turned off in production?
   - [x] No, they always run
   - [ ] Yes
   - [ ] Only check
   > Java's assert needs -ea to run.
4. A check fails. What can be wrong?
   - [x] The code or the expectation
   - [ ] Only the code
   - [ ] Only the compiler
   > Read both values to decide.
<!-- /quiz -->
