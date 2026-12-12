---
title: Variables and types
level: beginner
minutes: 20
summary: val and var, type inference, Int, Long, Double, Boolean, Char and String, nullable types, const val, converting with toInt and toIntOrNull, and overflow.
---

## val and var

`val` declares a read-only variable and `var` one that can be reassigned; prefer `val` and use `var` only when the value really changes. The type is usually **inferred** from the value, but can be written: `val count: Int = 3`. Basic types are `Int` (32-bit), `Long` (64-bit, written `3L`), `Double`, `Float`, `Boolean`, `Char` and `String`. Underscores make large numbers readable: `1_250_000`.

```kotlin run
fun main() {
    val name = "Sari"
    var count = 3
    count += 1
    val price = 12_500.50
    val big = 8_100_000_000L
    val initial = 'S'
    val active = true
    println("$name $count $price $big $initial $active")
    println("${count::class.simpleName} ${price::class.simpleName} ${big::class.simpleName}")
    println(Int.MAX_VALUE + 1)
    println(Int.MAX_VALUE.toLong() + 1)
}
```
```output
Sari 4 12500.5 8100000000 S true
Int Double Long
-2147483648
2147483648
```

`Int.MAX_VALUE + 1` silently wraps around to the smallest `Int`. Use `Long` when values can pass about 2.1 billion, such as money in rupiah multiplied by quantities.

## Null safety

A normal type cannot hold `null`: `val name: String = null` does not compile. Adding `?` makes it **nullable**: `String?`. The compiler then forces you to deal with `null` before using the value: `?.` calls a method only if the value is not `null`, `?:` (the Elvis operator) supplies a default, and a check such as `if (x != null)` makes `x` non-null inside the block (a **smart cast**).

```kotlin run
fun main() {
    val nickname: String? = null
    val city: String? = "Bandung"
    println(nickname?.length)
    println(nickname?.length ?: 0)
    println(city?.uppercase())
    if (city != null) {
        println(city.length) // smart cast: city is String here
    }
    val forced = city!!.length // !! throws if it is null
    println(forced)
    println(nickname!!.length)
}
```
```output
null
0
BANDUNG
7
7
Exception in thread "main" java.lang.NullPointerException
    at main (Main.kt:12)
```

`!!` says "I am sure this is not null" and throws a `NullPointerException` when you are wrong, as the last line shows. Reach for `?.`, `?:` and checks first.

## Constants and conversions

`const val` declares a compile-time constant at the top level or in an object; by convention it is written in `UPPER_SNAKE_CASE`. Kotlin never converts numbers implicitly: an `Int` is not a `Long` and not a `Double`, so you convert with `toLong()`, `toDouble()` and friends. Text becomes a number with `toInt()` (throws on bad input) or `toIntOrNull()` (returns `null`).

```kotlin run
const val TAX_RATE = 0.11
const val SHOP = "Warung Sari"

fun main() {
    val subtotal = 40_000
    println("$SHOP: tax ${subtotal * TAX_RATE}")
    val qty: Int = 3
    val total: Long = qty.toLong() * 3_000_000_000L
    println(total)
    println("42".toInt() + 1)
    println("4x".toIntOrNull())
    println("3.5".toDouble() * 2)
    println(7.9.toInt())
    println(7 / 2)
    println(7 / 2.0)
    println("12abc".toInt())
}
```
```output
Warung Sari: tax 4400.0
9000000000
43
null
7.0
7
3
3.5
Exception in thread "main" java.lang.NumberFormatException: For input string: "12abc"
```

<!-- quiz -->
1. Which keyword declares a variable that can be reassigned?
   - [x] var
   - [ ] val
   - [ ] const
   > Prefer val when the value does not change.
2. What does `val n: String? = null; n?.length ?: 0` give?
   - [x] 0
   - [ ] null
   - [ ] A NullPointerException
   > ?. gives null, ?: replaces it.
3. What is `"4x".toIntOrNull()`?
   - [x] null
   - [ ] 4
   - [ ] An exception
   > toInt() would throw NumberFormatException.
4. What happens with `Int.MAX_VALUE + 1`?
   - [x] It wraps around to a negative number
   - [ ] It becomes a Long
   - [ ] It throws
   > Use Long for large values.
<!-- /quiz -->
