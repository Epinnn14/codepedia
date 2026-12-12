---
title: Exam: Interfaces, sealed types and generics
---

<!-- quiz -->
1. Can an interface provide a method body?
   - [x] Yes, as a default implementation
   - [ ] No
   - [ ] Only for abstract classes
   > Implementing classes may override it.
2. What does `fun <T : Comparable<T>> largest(items: List<T>)` allow inside?
   - [x] Comparing items with < and >
   - [ ] Adding items with +
   - [ ] Nothing more
   > The upper bound promises compareTo.
3. How do Kotlin strings "Ada" and "ada" compare?
   - [x] By character codes, so "ada" is larger
   - [ ] Equal
   - [ ] By length
   > compareTo(other, ignoreCase = true) ignores case.
<!-- /quiz -->

<!-- task -->
## Priced items

Write `interface Priced` with `val price: Long`, `val label: String` and a default `fun line() = "<label>: <price>"`. Implement it in `class Food(name, cost)` (label is the name) and `class Ticket(event, seats, each)` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them in a `List<Priced>`, print each `line()`, then `total <sum>`.

```kotlin starter
interface Priced {
    // your code here
}

fun main() {
    val items = mutableListOf<Priced>()
    for (line in generateSequence(::readlnOrNull)) {
        val p = line.split(" ")
    }
}
```

```kotlin solution
interface Priced {
    val price: Long
    val label: String
    fun line() = "$label: $price"
}

class Food(name: String, cost: Long) : Priced {
    override val label = name
    override val price = cost
}

class Ticket(private val event: String, private val seats: Int, private val each: Long) : Priced {
    override val label get() = "$event x$seats"
    override val price get() = seats * each
}

fun main() {
    val items = mutableListOf<Priced>()
    for (line in generateSequence(::readlnOrNull)) {
        val p = line.split(" ")
        items += if (p[0] == "food") Food(p[1], p[2].toLong()) else Ticket(p[1], p[2].toInt(), p[3].toLong())
    }
    items.forEach { println(it.line()) }
    println("total ${items.sumOf { it.price }}")
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Theory.** The interface declares two abstract properties and a default `line()` written only in terms of them. `Food` stores its values, while `Ticket` computes them with getters, yet code holding a `List<Priced>` treats both the same. New kinds of item need no change to `line()` or the total.

**Practice.** `override val price get() = …` computes the value on each read, so it stays consistent with `seats` and `each`.
<!-- /task -->

<!-- task -->
## Generic largest

Write `fun <T : Comparable<T>> largest(items: List<T>): T?` returning the largest element (the first one on ties) or `null` for an empty list, without using `max`. The input has three lines: integers, then decimals, then words (any may be empty). Print `largest: <value>` or `largest: none` for each line.

```kotlin starter
fun <T : Comparable<T>> largest(items: List<T>): T? {
    // your code here
    return null
}

fun words() = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }

fun main() {
    val ints = words().map { it.toInt() }
    val doubles = words().map { it.toDouble() }
    val texts = words()
}
```

```kotlin solution
fun <T : Comparable<T>> largest(items: List<T>): T? {
    var best: T? = null
    for (item in items) {
        if (best == null || item > best) best = item
    }
    return best
}

fun words() = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }

fun main() {
    val ints = words().map { it.toInt() }
    val doubles = words().map { it.toDouble() }
    val texts = words()
    for (best in listOf(largest(ints), largest(doubles), largest(texts))) {
        println("largest: ${best ?: "none"}")
    }
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Theory.** The upper bound `T : Comparable<T>` is what allows `item > best` inside the generic function; `Int`, `Double` and `String` all qualify. Strings compare by character codes, so `ada` is larger than `Ada`. Replacing only when strictly greater keeps the first element on ties, and the nullable return type covers the empty list.

**Practice.** `best ?: "none"` prints the fallback only for `null`.
<!-- /task -->
