---
title: Conditionals
level: beginner
minutes: 20
summary: if and else as expressions, when with values, ranges, types and conditions, smart casts with is, exhaustive when over enums and sealed types, and early returns.
---

## if as an expression

`if (condition) … else if … else …` picks a branch, and because it is an **expression** its result can be assigned or returned directly. Conditions must be `Boolean`: an `Int` or a `String` is never treated as true or false. Returning early from a function keeps the main path flat.

```kotlin run
import kotlin.math.ceil

fun shippingFee(kg: Double, abroad: Boolean): Int {
    if (kg <= 0) return 0
    if (abroad) return 50_000 + ceil(kg).toInt() * 80_000
    return if (kg <= 1) 9_000 else 9_000 + ceil(kg - 1).toInt() * 4_000
}

fun main() {
    println("${shippingFee(0.5, false)} ${shippingFee(2.3, false)} ${shippingFee(9.5, true)}")
    val stock = 0
    val label = if (stock > 0) "in stock" else "sold out"
    println(label)
}
```
```output
9000 17000 850000
sold out
```

## when

`when` replaces `switch` and long `if` chains. With an argument it compares the value against each branch: constants, several values separated by commas, ranges with `in`, and types with `is`. Without an argument each branch is a condition. `when` is also an expression; when its result is used, an `else` branch is required unless the compiler can prove every case is covered.

```kotlin run
fun grade(score: Int): String = when (score) {
    in 85..100 -> "A"
    in 70..84 -> "B"
    in 55..69 -> "C"
    in 0..54 -> "D"
    else -> "invalid"
}

fun dayType(day: String) = when (day) {
    "sat", "sun" -> "weekend"
    "mon", "tue", "wed", "thu", "fri" -> "weekday"
    else -> "unknown"
}

fun describe(value: Any?): String = when (value) {
    null -> "nothing"
    is Int -> if (value < 0) "negative int" else "int, next is ${value + 1}"
    is String -> "text of length ${value.length}"
    is List<*> -> "list of ${value.size}"
    else -> "something else"
}

fun main() {
    println(listOf(90, 70, 54, 101).map(::grade))
    println("${dayType("sat")} ${dayType("tue")} ${dayType("holiday")}")
    println(listOf(null, 5, -2, "hi", listOf(1, 2), 2.5).map(::describe))
}
```
```output
[A, B, D, invalid]
weekend weekday unknown
[nothing, int, next is 6, negative int, text of length 2, list of 2, something else]
```

After `is Int ->` the compiler knows `value` is an `Int` in that branch, so `value + 1` works without a cast: a **smart cast**.

## Exhaustive when

When `when` covers an `enum` or a `sealed` type (lesson 12), the compiler checks that every case is handled, so no `else` is needed. Adding a new case later turns every incomplete `when` into a compile error, which is exactly what you want.

```kotlin run
enum class Size { SMALL, MEDIUM, LARGE }

fun price(size: Size): Int = when (size) {
    Size.SMALL -> 15_000
    Size.MEDIUM -> 20_000
    Size.LARGE -> 26_000
}

fun main() {
    for (s in Size.entries) println("$s ${price(s)}")
    println(Size.valueOf("LARGE").ordinal)
    val input = "huge"
    val size = Size.entries.find { it.name == input.uppercase() }
    println(size ?: "unknown size $input")
}
```
```output
SMALL 15000
MEDIUM 20000
LARGE 26000
2
unknown size huge
```

<!-- quiz -->
1. Can you write `if (count) …` when count is an Int?
   - [x] No, the condition must be a Boolean
   - [ ] Yes, 0 is false
   - [ ] Only for Long
   > Write if (count > 0).
2. What does `when (x) { in 1..5 -> … }` check?
   - [x] Whether x lies in the range 1 to 5
   - [ ] Whether x equals the range
   - [ ] Nothing
   > !in checks the opposite.
3. What is a smart cast?
   - [x] After an is check, the value is treated as that type automatically
   - [ ] A cast that never fails
   - [ ] A conversion between numbers
   > It also works after null checks.
4. Why does a `when` over an enum need no else?
   - [x] The compiler checks that every case is covered
   - [ ] else is never allowed
   - [ ] Enums cannot be compared
   > Sealed types work the same way.
<!-- /quiz -->
