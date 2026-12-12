---
title: Exam: Idioms and style
---

<!-- quiz -->
1. Which should be the default for variables and collections?
   - [x] val and read-only collections
   - [ ] var and mutable collections
   - [ ] lateinit var
   > Mutability where state really changes.
2. How do you "change" one field of a data class value?
   - [x] `value.copy(field = x)`
   - [ ] Assign to a val
   - [ ] Use a setter
   > copy returns a new object.
3. What replaces overloads for optional parameters in Kotlin?
   - [x] Default and named arguments
   - [ ] Builders only
   - [ ] vararg
   > Callers name what they change.
<!-- /quiz -->

<!-- task -->
## Refactor to idioms

The starter works but is written like Java 1.4 (index loop, a magic sentinel for the maximum, string concatenation). Rewrite `fun summary(nums: List<Long>): String` with collection functions and a template. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that are whole numbers, and print the summary.

```kotlin starter
fun summary(nums: List<Long>): String {
    // your code here
    var sum = 0L
    var max = -999_999_999_999L
    var evens = 0
    for (i in 0 until nums.size) {
        sum = sum + nums[i]
        if (nums[i] > max) max = nums[i]
        if (nums[i] % 2 == 0L) evens = evens + 1
    }
    val maxText = if (max == -999_999_999_999L) "-" else max.toString()
    return "count=" + nums.size + " sum=" + sum + " max=" + maxText + " evens=" + evens
}

fun main() {
    val nums = mutableListOf<Long>()
    for (line in generateSequence(::readlnOrNull)) {
        val value = line.trim().toLongOrNull()
        if (value != null) nums.add(value)
    }
    println(summary(nums))
}
```

```kotlin solution
fun summary(nums: List<Long>): String =
    "count=${nums.size} sum=${nums.sum()} max=${nums.maxOrNull() ?: "-"} evens=${nums.count { it % 2 == 0L }}"

fun main() {
    val nums = generateSequence(::readlnOrNull).mapNotNull { it.trim().toLongOrNull() }.toList()
    println(summary(nums))
}
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Theory.** The sentinel `-999_999_999_999` is a bug waiting to happen: a list that really contains that number would print `-`. `maxOrNull()` returns `null` for an empty list and `?: "-"` states the real condition. `sum()`, `count { }` and `mapNotNull` (map and drop `null`s) each name what the old loop did by hand.

**Practice.** One template replaces a chain of `+` and keeps the output format in one place.
<!-- /task -->

<!-- task -->
## Orders with defaults

Define `data class Order(val item: String = "unknown", val qty: Int = 1, val express: Boolean = false, val note: String? = null)` with a `toString()` returning `<qty>x <item>`, followed by ` (express)` when express is true, then ` - <note>` when a note is present. Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); start from `Order()` and apply each valid pair with `copy`. Unknown keys and bad values (`qty` must be an integer, `express` must be `true` or `false`) are ignored.

```kotlin starter
data class Order(val item: String = "unknown") {
    // your code here
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        var order = Order()
        println(order)
    }
}
```

```kotlin solution
data class Order(val item: String = "unknown", val qty: Int = 1, val express: Boolean = false, val note: String? = null) {
    override fun toString() = buildString {
        append("${qty}x $item")
        if (express) append(" (express)")
        note?.let { append(" - $it") }
    }
}

fun Order.apply(key: String, value: String): Order = when (key) {
    "item" -> copy(item = value)
    "note" -> copy(note = value)
    "qty" -> value.toIntOrNull()?.let { copy(qty = it) } ?: this
    "express" -> value.toBooleanStrictOrNull()?.let { copy(express = it) } ?: this
    else -> this
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val order = line.split(" ").filter { '=' in it }.fold(Order()) { o, pair ->
            o.apply(pair.substringBefore('='), pair.substringAfter('='))
        }
        println(order)
    }
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Theory.** Default parameter values put the defaults in one place, and `copy(field = …)` "changes" an immutable data class by building a new one. `toIntOrNull()` and `toBooleanStrictOrNull()` return `null` for bad values, so `?.let { copy(…) } ?: this` keeps the order unchanged in that case. `fold` threads the order through every pair.

**Practice.** An extension function (`Order.apply`) keeps the parsing rule next to the type without changing the class.
<!-- /task -->
