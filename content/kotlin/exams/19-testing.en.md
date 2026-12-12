---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. Which argument comes first in `assertEquals`?
   - [x] The expected value
   - [ ] The actual value
   - [ ] A message
   > Swapping them makes failures misleading.
2. How do you test that code throws?
   - [x] `assertFailsWith<SomeException> { … }`
   - [ ] `assertEquals(null, …)`
   - [ ] You cannot
   > It returns the exception for more checks.
3. Which command runs a Gradle project's tests?
   - [x] ./gradlew test
   - [ ] kotlin test
   - [ ] npm test
   > Tests live in src/test/kotlin.
<!-- /quiz -->

<!-- task -->
## Fix the bill splitter

`splitBill(total: Long, people: Int): List<Long>?` should return each person's share, where the first `total % people` people pay one more so the shares add up to the total, or `null` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the function so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.

```kotlin starter
fun splitBill(total: Long, people: Int): List<Long>? {
    // your code here
    if (people == 0) return null
    return List(people) { total / people }
}

fun runTests(): Int = listOf(
    splitBill(100, 4) == listOf(25L, 25L, 25L, 25L),
    splitBill(10, 3) == listOf(4L, 3L, 3L),
    splitBill(5, 0) == null,
).count { it }

fun main() {
    println("tests ${runTests()}/3")
}
```

```kotlin solution
fun splitBill(total: Long, people: Int): List<Long>? {
    if (people == 0) return null
    val base = total / people
    val extra = total % people
    return List(people) { i -> if (i < extra) base + 1 else base }
}

fun runTests(): Int = listOf(
    splitBill(100, 4) == listOf(25L, 25L, 25L, 25L),
    splitBill(10, 3) == listOf(4L, 3L, 3L),
    splitBill(5, 0) == null,
).count { it }

fun main() {
    println("tests ${runTests()}/3")
    for (line in generateSequence(::readlnOrNull)) {
        val (total, people) = line.split(" ")
        val shares = splitBill(total.toLong(), people.toInt())
        println(shares?.joinToString(" ") ?: "error: no people")
    }
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Theory.** The starter passed 2 of 3 tests: the failing case `splitBill(10, 3)` shows the remainder was lost (3 + 3 + 3 = 9). Spreading `total % people` extra units over the first people makes the shares add up. Lists compare by content with `==`, so the runner can compare whole results.

**Practice.** `List(people) { i -> … }` builds each share from its index.
<!-- /task -->

<!-- task -->
## Check helper

Write `class Checker` with `fun <T> check(name: String, got: T, want: T)` that prints `ok <name>` when the values are equal, or `FAIL <name>: got <got>, want <want>`, and counts passes and failures, plus `fun summary()` returning `<passed> passed, <failed> failed`. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it as a `Long`, call `check`, and finish with the summary.

```kotlin starter
class Checker {
    // your code here
    fun summary() = ""
}

fun main() {
    val checker = Checker()
    for (line in generateSequence(::readlnOrNull)) {
        val (name, expr, want) = line.split(" ")
    }
    println(checker.summary())
}
```

```kotlin solution
class Checker {
    private var passed = 0
    private var failed = 0

    fun <T> check(name: String, got: T, want: T) {
        if (got == want) {
            passed++
            println("ok $name")
        } else {
            failed++
            println("FAIL $name: got $got, want $want")
        }
    }

    fun summary() = "$passed passed, $failed failed"
}

val EXPR = Regex("""(-?\d+)([-+*])(-?\d+)""")

fun evaluate(expr: String): Long {
    val (a, op, b) = EXPR.matchEntire(expr)!!.destructured
    return when (op) {
        "+" -> a.toLong() + b.toLong()
        "-" -> a.toLong() - b.toLong()
        else -> a.toLong() * b.toLong()
    }
}

fun main() {
    val checker = Checker()
    for (line in generateSequence(::readlnOrNull)) {
        val (name, expr, want) = line.split(" ")
        checker.check(name, evaluate(expr), want.toLong())
    }
    println(checker.summary())
}
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Theory.** A check is useful only if a failure shows both values. `==` in a generic function calls `equals`, which compares numbers, strings and data classes by value. Keeping the counters as private properties of an object avoids global state.

**Practice.** `matchEntire(expr)!!.destructured` splits the expression into its three captured groups in one line; the first group's optional `-` reads `-3+1` correctly.
<!-- /task -->
