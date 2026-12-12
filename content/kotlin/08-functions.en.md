---
title: Functions
level: beginner
minutes: 25
summary: Declaring functions, expression bodies, default and named arguments, vararg, Unit and Nothing, extension functions, local and recursive functions, and tailrec.
---

## Declaring functions

`fun name(param: Type): ReturnType { … }` declares a function; parameter types are required. A one-expression function can use `=`: `fun square(x: Int) = x * x`, and the return type is inferred. Parameters can have **default values**, callers can pass **named arguments** in any order, and `vararg` accepts any number of values. A function that returns nothing useful returns `Unit`.

```kotlin run
fun greet(name: String, greeting: String = "Hello", title: String? = null): String {
    val who = if (title == null) name else "$title $name"
    return "$greeting, $who!"
}

fun average(vararg values: Double): Double = if (values.isEmpty()) 0.0 else values.sum() / values.size

fun square(x: Int) = x * x

fun main() {
    println(greet("Sari"))
    println(greet("Budi", title = "Pak"))
    println(greet(greeting = "Hi", name = "Cici"))
    println("${average(3.0, 9.0, 4.0)} ${average()} ${average(*doubleArrayOf(1.0, 2.5))} ${square(7)}")
}
```
```output
Hello, Sari!
Hello, Pak Budi!
Hi, Cici!
5.333333333333333 0.0 1.75 49
```

`*array` spreads an array into a `vararg`. Named arguments make calls with several values of the same type readable and safe.

## Passing values and extension functions

Arguments are passed as **references to objects**, and parameters are read-only (`val`). A function can change a mutable object the caller passed (`cart.add(…)`), but cannot reassign the caller's variable. **Extension functions** add a method to an existing type without changing it: `fun String.initials() = …` can then be called as `"budi santoso".initials()`.

<!-- diagram: call-stack -->

```kotlin run
fun addItem(cart: MutableList<String>, item: String) {
    cart.add(item) // the caller sees this
}

fun String.initials(): String =
    split(" ").filter { it.isNotEmpty() }.joinToString("") { "${it[0].uppercaseChar()}." }

fun Int.isEvenNumber() = this % 2 == 0

fun main() {
    val cart = mutableListOf("rice")
    addItem(cart, "tea")
    println(cart)
    println("budi  santoso".initials())
    println("${4.isEvenNumber()} ${7.isEvenNumber()}")
}
```
```output
[rice, tea]
B.S.
true false
```

Inside an extension function, `this` (often left out) is the value it was called on.

## Recursion, local functions and Nothing

A function can call itself; each call gets its own frame on the call stack, and a base case stops it. When the recursive call is the very last action, `tailrec` lets the compiler turn it into a loop, so it cannot overflow the stack. Functions can be declared inside other functions to keep helpers private. A function that never returns normally, such as one that always throws, has the return type `Nothing`.

```kotlin run
fun factorial(n: Int): Long = if (n <= 1) 1 else n * factorial(n - 1)

tailrec fun sumTo(n: Long, acc: Long = 0): Long = if (n == 0L) acc else sumTo(n - 1, acc + n)

fun fail(message: String): Nothing = throw IllegalArgumentException(message)

fun digitSum(n: Int): Int {
    fun step(x: Int): Int = if (x < 10) x else x % 10 + step(x / 10)
    return if (n < 0) fail("negative: $n") else step(n)
}

fun main() {
    println("${factorial(5)} ${factorial(20)}")
    println(sumTo(1_000_000))
    println(digitSum(98765))
    println(digitSum(-1))
}
```
```output
120 2432902008176640000
500000500000
35
Exception in thread "main" java.lang.IllegalArgumentException: negative: -1
    at fail (Main.kt:5)
```

<!-- quiz -->
1. How do you call `fun greet(name: String, greeting: String = "Hi")` with another greeting?
   - [x] `greet("Sari", greeting = "Halo")`
   - [ ] `greet("Sari", greeting: "Halo")`
   - [ ] `greet(greeting -> "Halo")`
   > Named arguments use =.
2. What is an extension function?
   - [x] A function called like a method on an existing type, without changing it
   - [ ] A function that extends a class
   - [ ] A longer function
   > Much of the standard library is extensions.
3. Can a function reassign the caller's variable passed to it?
   - [x] No, parameters are read-only
   - [ ] Yes
   - [ ] Only with var
   > It can change a mutable object, though.
4. What does `tailrec` do?
   - [x] Turns tail recursion into a loop so the stack cannot overflow
   - [ ] Makes recursion faster by caching
   - [ ] Nothing
   > The recursive call must be the last action.
<!-- /quiz -->
