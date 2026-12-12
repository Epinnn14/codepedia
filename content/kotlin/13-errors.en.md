---
title: Errors and exceptions
level: intermediate
minutes: 25
summary: try, catch and finally as expressions, throw, require and check, custom exception classes, runCatching and Result, and nullable returns instead of exceptions.
---

## try, catch, finally

Code that may fail goes in `try`; a matching `catch (e: SomeException)` handles it and `finally` always runs. In Kotlin `try` is an **expression**, so its value can be assigned. All exceptions are *unchecked*: the compiler does not force you to catch anything, so decide deliberately where to handle errors. Common ones are `ArithmeticException`, `NumberFormatException`, `IllegalArgumentException`, `IllegalStateException` and `NoSuchElementException`.

<!-- diagram: exception-flow -->

```kotlin run
fun perItem(total: Int, count: Int) = total / count

fun main() {
    for ((total, count) in listOf(100_000 to 4, 5_000 to 0)) {
        try {
            val share = perItem(total, count)
            println("share: $share")
        } catch (e: ArithmeticException) {
            println("cannot split: ${e.message}")
        } finally {
            println("checked $total/$count")
        }
    }
    val age = try { "abc".toInt() } catch (e: NumberFormatException) { -1 }
    println(age)
}
```
```output
share: 25000
checked 100000/4
cannot split: / by zero
checked 5000/0
-1
```

## Throwing and preconditions

`throw SomeException("message")` stops the function and unwinds until a matching `catch`. `require(condition) { "message" }` checks arguments (throws `IllegalArgumentException`) and `check(condition)` checks state (throws `IllegalStateException`); `error("message")` throws immediately. Define your own exceptions by extending `Exception` or a more specific class, so callers can catch exactly yours.

```kotlin run
class InsufficientFunds(val balance: Long, val wanted: Long) :
    Exception("insufficient funds: balance $balance, wanted $wanted")

fun withdraw(balance: Long, amount: Long): Long {
    require(amount > 0) { "amount must be positive, got $amount" }
    if (amount > balance) throw InsufficientFunds(balance, amount)
    return balance - amount
}

fun main() {
    for (amount in listOf(30L, 80L, -5L)) {
        try {
            val left = withdraw(50, amount)
            println("left $left")
        } catch (e: InsufficientFunds) {
            println("${e.message} (short by ${e.wanted - e.balance})")
        } catch (e: IllegalArgumentException) {
            println("bad input: ${e.message}")
        }
    }
}
```
```output
left 20
insufficient funds: balance 50, wanted 80 (short by 30)
bad input: amount must be positive, got -5
```

## Result and nullable returns

For failures that are an expected outcome, Kotlin code often avoids exceptions altogether: return `null` (`toIntOrNull`, `firstOrNull`), a sealed result type (lesson 12), or a `Result`. `runCatching { … }` runs a block and captures either its value or the exception, with `getOrNull`, `getOrElse`, `onSuccess`, `onFailure` and `map` to work with it. Keep a `cause` when you wrap an exception so the original is not lost.

```kotlin run
class ConfigError(message: String, cause: Throwable? = null) : Exception(message, cause)

fun parsePort(text: String): Int =
    try {
        text.trim().toInt().also { check(it in 1..65_535) { "port out of range: $it" } }
    } catch (e: NumberFormatException) {
        throw ConfigError("not a number: \"$text\"", e)
    }

fun main() {
    for (text in listOf("8080", "x80", "70000")) {
        val result = runCatching { parsePort(text) }
        result
            .onSuccess { println("port $it") }
            .onFailure { println("${it::class.simpleName}: ${it.message}${it.cause?.let { c -> " (cause ${c::class.simpleName})" } ?: ""}") }
    }
    println(runCatching { parsePort("x") }.getOrElse { 80 })
}
```
```output
port 8080
ConfigError: not a number: "x80" (cause NumberFormatException)
IllegalStateException: port out of range: 70000
80
```

<!-- quiz -->
1. Does Kotlin force you to catch exceptions a function may throw?
   - [x] No, all exceptions are unchecked
   - [ ] Yes, like Java checked exceptions
   - [ ] Only for IO
   > Decide where to handle them on purpose.
2. What does `require(amount > 0)` throw when amount is 0?
   - [x] IllegalArgumentException
   - [ ] IllegalStateException
   - [ ] Nothing
   > check() throws IllegalStateException.
3. What is `val x = try { "a".toInt() } catch (e: NumberFormatException) { 0 }`?
   - [x] 0
   - [ ] An exception
   - [ ] null
   > try is an expression.
4. What does `runCatching { … }` return?
   - [x] A Result holding the value or the exception
   - [ ] The value or null
   - [ ] Nothing, it rethrows
   > getOrNull() gives the value or null.
<!-- /quiz -->
