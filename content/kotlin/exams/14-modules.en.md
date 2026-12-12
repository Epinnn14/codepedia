---
title: Exam: Packages, visibility and Gradle
---

<!-- quiz -->
1. Where is a `private` top-level function visible?
   - [x] Only in its file
   - [ ] In its package
   - [ ] Everywhere
   > internal means the whole module.
2. What does an `object` declaration create?
   - [x] A single instance, usable by its name
   - [ ] A class you instantiate with new
   - [ ] An interface
   > Good for grouping helpers.
3. Which file declares a Gradle project's dependencies?
   - [x] build.gradle.kts
   - [ ] settings.json
   - [ ] Main.kt
   > Libraries come from Maven Central.
<!-- /quiz -->

<!-- task -->
## Temperature module

Write `object Temperature` with `cToF`, `fToC` and `cToK` (all `Double -> Double`) and a `private fun round1` used by all three to round to one decimal (halves up). Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.

```kotlin starter
object Temperature {
    // your code here
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val (value, conversion) = line.split(" ")
    }
}
```

```kotlin solution
object Temperature {
    fun cToF(c: Double) = round1(c * 9 / 5 + 32)
    fun fToC(f: Double) = round1((f - 32) * 5 / 9)
    fun cToK(c: Double) = round1(c + 273.15)

    private fun round1(x: Double) = Math.round(x * 10) / 10.0
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val (value, conversion) = line.split(" ")
        val x = value.toDouble()
        val result = when (conversion) {
            "C>F" -> Temperature.cToF(x)
            "F>C" -> Temperature.fToC(x)
            "C>K" -> Temperature.cToK(x)
            else -> null
        }
        println(result?.let { "%.1f".format(it) } ?: "unsupported")
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Theory.** An `object` groups related functions under one name, much like a module, and `private fun round1` keeps the helper out of its public surface: callers cannot depend on it. `Math.round(x * 10) / 10.0` rounds to one decimal with halves going up.

**Practice.** `when … else -> null` plus `?.let … ?: "unsupported"` handles the unknown conversion without a separate flag.
<!-- /task -->

<!-- task -->
## Inventory class

Write `class Inventory` with a `private val stock = sortedMapOf<String, Int>()` and public `fun add(item: String, qty: Int)`, `fun take(item: String, qty: Int): Boolean` (false and no change if not enough) and `fun report(): String` (`item:qty` pairs joined by spaces, sorted, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.

```kotlin starter
class Inventory {
    // your code here
    fun report(): String = "empty"
}

fun main() {
    val inventory = Inventory()
    for (line in generateSequence(::readlnOrNull)) {
        val (command, item, qty) = line.split(" ")
    }
    println(inventory.report())
}
```

```kotlin solution
class Inventory {
    private val stock = sortedMapOf<String, Int>()

    fun add(item: String, qty: Int) {
        stock[item] = (stock[item] ?: 0) + qty
    }

    fun take(item: String, qty: Int): Boolean {
        val have = stock[item] ?: 0
        if (have < qty) return false
        if (have == qty) stock.remove(item) else stock[item] = have - qty
        return true
    }

    fun report(): String =
        if (stock.isEmpty()) "empty" else stock.entries.joinToString(" ") { "${it.key}:${it.value}" }
}

fun main() {
    val inventory = Inventory()
    for (line in generateSequence(::readlnOrNull)) {
        val (command, item, qty) = line.split(" ")
        if (command == "add") inventory.add(item, qty.toInt())
        else if (!inventory.take(item, qty.toInt())) println("no")
    }
    println(inventory.report())
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Theory.** The map is `private`, so the only way to change stock is through `add` and `take`, which keep the rule "never below zero". Removing an item when it reaches zero means `report` never filters. `sortedMapOf` keeps keys in order, so the report is sorted for free.

**Practice.** `stock[item] ?: 0` reads a missing item as zero without a separate check.
<!-- /task -->
