---
title: Exam: Functional programming
---

<!-- quiz -->
1. What is the type of `{ x: Int -> x * 2 }`?
   - [x] (Int) -> Int
   - [ ] Int
   - [ ] Unit
   > Function types are written (params) -> result.
2. What does `list.partition { it > 2 }` return?
   - [x] A pair: matching and non-matching elements
   - [ ] A filtered list
   - [ ] A Boolean
   > Destructure it with val (a, b) = …
3. What does `maxByOrNull { it.amount }` return for an empty list?
   - [x] null
   - [ ] An exception
   - [ ] 0
   > maxBy would throw.
<!-- /quiz -->

<!-- task -->
## Order pipeline

Each line is `customer amount status`. Using collection functions (no index loops over the orders), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.

```kotlin starter
data class Order(val customer: String, val amount: Long, val status: String)

fun main() {
    val orders = generateSequence(::readlnOrNull).map { line ->
        val (c, a, s) = line.split(" ")
        Order(c, a.toLong(), s)
    }.toList()
    // your code here
}
```

```kotlin solution
data class Order(val customer: String, val amount: Long, val status: String)

fun main() {
    val orders = generateSequence(::readlnOrNull).map { line ->
        val (c, a, s) = line.split(" ")
        Order(c, a.toLong(), s)
    }.toList()
    val paid = orders.filter { it.status == "paid" }
    val largest = paid.maxByOrNull { it.amount }
    val names = paid.map { it.customer }.distinct().sorted()
    println("paid total ${paid.sumOf { it.amount }}")
    println("cancelled ${orders.count { it.status == "cancelled" }}")
    println(largest?.let { "largest ${it.customer} ${it.amount}" } ?: "largest none")
    println("customers ${if (names.isEmpty()) "none" else names.joinToString(",")}")
}
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Theory.** Each function names one step: `filter` selects, `map` extracts, `distinct` and `sorted` clean up, `sumOf` and `count` reduce. `maxByOrNull` returns the first element with the largest key, or `null` for an empty list, so the "none" case is visible in the type.

**Practice.** A data class turns each line into named fields, so the pipeline reads `it.amount` instead of `parts[1]`.
<!-- /task -->

<!-- task -->
## Function composer

The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build a list of `Pair<String, (Long) -> Long>` from the valid steps (lambdas capturing N), printing `skip <step>` for unknown or malformed steps, which are left out. Then apply the functions in order, printing `<step> -> <value>` after each, and finally `result <value>`.

```kotlin starter
fun main() {
    var x = readln().toLong()
    val steps = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }
    val pipeline = mutableListOf<Pair<String, (Long) -> Long>>()
    // your code here
    println("result $x")
}
```

```kotlin solution
fun build(step: String): ((Long) -> Long)? {
    val parts = step.split(":")
    val n = parts.getOrNull(1)?.toLongOrNull()
    return when {
        step == "neg" -> { v -> -v }
        step == "sq" -> { v -> v * v }
        parts.size == 2 && n != null && parts[0] == "add" -> { v -> v + n }
        parts.size == 2 && n != null && parts[0] == "mul" -> { v -> v * n }
        else -> null
    }
}

fun main() {
    var x = readln().toLong()
    val steps = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }
    val pipeline = mutableListOf<Pair<String, (Long) -> Long>>()
    for (step in steps) {
        val fn = build(step)
        if (fn == null) println("skip $step") else pipeline += step to fn
    }
    for ((name, fn) in pipeline) {
        x = fn(x)
        println("$name -> $x")
    }
    println("result $x")
}
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Theory.** `(Long) -> Long` is a function type, and the lambda `{ v -> v + n }` **captures** `n`, so each step remembers its own number after `build` returns. Returning `null` for an invalid step keeps parsing in one place, and the nullable function type `((Long) -> Long)?` documents that.

**Practice.** Storing the step name next to the function in a `Pair` lets the second loop print what it applies.
<!-- /task -->
