---
title: Idioms and style
level: advanced
minutes: 25
summary: val over var, data classes and copy, null safety with ?. ?: and let, when and sealed types, extension functions, named and default arguments, scope functions used sparingly, naming conventions, and ktlint.
---

## Kotlin in a few rules

- `val` by default, read-only collections by default; `var` and `Mutable…` only where state really changes.
- Data classes for values, `copy` to "change" them; sealed types and `when` for closed sets of cases.
- `?.`, `?:` and `?.let` instead of `!!` and nested null checks.
- Default and named arguments instead of overloads and builders.
- Collection functions over index loops; extension functions for small helpers that read naturally.

```kotlin run
enum class CupSize(val price: Int) { SMALL(15_000), MEDIUM(20_000), LARGE(26_000) }

data class Coffee(val size: CupSize = CupSize.MEDIUM, val extraShot: Boolean = false, val note: String? = null) {
    val price get() = size.price + if (extraShot) 6_000 else 0
}

data class Address(val city: String)
data class Customer(val name: String, val address: Address?)

fun main() {
    val order = Coffee(extraShot = true)
    val big = order.copy(size = CupSize.LARGE)
    println("${order.size} ${order.price} | ${big.size} ${big.price}")
    println(order.note ?: "no note")
    val guest: Customer? = null
    println(guest?.address?.city ?: "unknown city")
    Customer("Sari", Address("Bandung")).address?.let { println("ship to ${it.city}") }
}
```
```output
MEDIUM 26000 | LARGE 32000
no note
unknown city
ship to Bandung
```

## Before and after

The same logic written two ways: the first uses nullable strings, `!!` and nested `if`s; the second uses a sealed interface, `when` and an extension function.

```kotlin run
// Before
fun labelOld(status: String?, customer: String?): String {
    if (status != null) {
        if (status == "paid") {
            return "Lunas: " + customer!!
        } else {
            if (status == "pending") return "Menunggu"
        }
    }
    return "Tidak dikenal"
}

// After
sealed interface Status {
    data class Paid(val customer: String) : Status
    data object Pending : Status
}

fun Status?.label(): String = when (this) {
    is Status.Paid -> "Lunas: $customer"
    Status.Pending -> "Menunggu"
    null -> "Tidak dikenal"
}

fun main() {
    println("${labelOld("paid", "Sari")} | ${Status.Paid("Sari").label()}")
    println("${labelOld(null, null)} | ${null.label()}")
    println(Status.Pending.label())

    val numbers = listOf(4, 7, 10, 3)
    var total = 0
    for (i in 0 until numbers.size) if (numbers[i] % 2 == 0) total += numbers[i] // index loop
    println("$total ${numbers.filter { it % 2 == 0 }.sum()}")                     // idiomatic
}
```
```output
Lunas: Sari | Lunas: Sari
Tidak dikenal | Tidak dikenal
Menunggu
14 14
```

## Naming and tools

- `PascalCase` for classes and objects, `camelCase` for functions, properties and variables, `UPPER_SNAKE_CASE` for `const val` and enum entries in many codebases; packages in lower case.
- Four-space indentation, trailing commas in multi-line lists, expression bodies for one-line functions.
- Let **ktlint** or the IntelliJ formatter settle formatting, and **detekt** report code smells, in CI.
- Scope functions (`let`, `apply`, `also`, `run`, `with`) are useful, but chaining several makes code hard to read; prefer a plain local variable when in doubt.

<!-- quiz -->
1. Which should be your default for local variables?
   - [x] val
   - [ ] var
   - [ ] lateinit var
   > Use var only when the value changes.
2. What is a better choice than `customer!!`?
   - [x] `?.`, `?:` or a type that cannot be null
   - [ ] Two `!!`
   - [ ] A try/catch around it
   > !! throws NullPointerException.
3. How do you "change" a field of a data class value?
   - [x] `value.copy(field = new)`
   - [ ] `value.field = new` on a val property
   - [ ] You cannot
   > copy returns a new object.
4. Which naming fits a Kotlin function?
   - [x] `totalPrice`
   - [ ] `TotalPrice`
   - [ ] `total_price`
   > Classes use PascalCase.
<!-- /quiz -->
