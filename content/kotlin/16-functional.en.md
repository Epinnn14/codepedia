---
title: Functional programming
level: advanced
minutes: 25
summary: Lambdas and function types, trailing lambdas and it, function references, higher-order functions, collection pipelines with map, filter, fold and groupBy, scope functions, and lazy sequences.
---

## Lambdas and function types

A lambda is written `{ x: Int -> x * 2 }`, and a variable can hold it with a **function type** such as `(Int) -> Int`. When a lambda has one parameter, `it` names it. If the last argument of a call is a lambda, it goes outside the parentheses: `list.map { it * 2 }`. `::name` refers to an existing function, and functions can take and return other functions.

```kotlin run
fun applyTwice(f: (Int) -> Int, x: Int) = f(f(x))

fun multiplier(factor: Int): (Int) -> Int = { x -> x * factor }

fun isLong(s: String) = s.length > 3

fun main() {
    val square: (Int) -> Int = { it * it }
    val rate = 0.11
    val withTax = { price: Int -> Math.round(price * (1 + rate)) }
    val triple = multiplier(3)
    println("${square(5)} ${withTax(10_000)} ${triple(4)}")
    println("${applyTwice(square, 3)} ${applyTwice(triple, 2)}")
    println(listOf("tea", "coffee", "milk").filter(::isLong))
    val addThenSquare = { x: Int -> x + 1 }.andThen(square)
    println(addThenSquare(4))
}

fun <A, B, C> ((A) -> B).andThen(next: (B) -> C): (A) -> C = { a -> next(this(a)) }
```
```output
25 11100 12
81 18
[coffee, milk]
25
```

`multiplier(3)` returns a lambda that **captures** `factor`. Composition is not built in, but a three-line generic extension adds it.

## Collection pipelines

Kotlin's collections come with dozens of functions that describe *what* happens: `filter` selects, `map` transforms, `sumOf`, `count`, `maxByOrNull` and `fold` reduce, `groupBy`, `partition` and `associate` organise, `distinct` and `sorted` clean up. Each step returns a new collection and leaves the original unchanged.

<!-- diagram: pipeline -->

```kotlin run
data class Order(val customer: String, val amount: Long, val status: String)

fun main() {
    val orders = listOf(
        Order("ana", 50_000, "paid"),
        Order("budi", 20_000, "cancelled"),
        Order("ana", 75_000, "paid"),
        Order("cici", 30_000, "paid"),
    )
    val (paid, other) = orders.partition { it.status == "paid" }
    println("paid total ${paid.sumOf { it.amount }}")
    println("cancelled ${other.count { it.status == "cancelled" }}")
    println("largest ${paid.maxByOrNull { it.amount }?.let { "${it.customer} ${it.amount}" } ?: "none"}")
    println("customers ${paid.map { it.customer }.distinct().sorted().joinToString(",")}")
    println(orders.fold(0L) { sum, o -> sum + o.amount })
    println(orders.groupBy { it.customer }.mapValues { (_, list) -> list.sumOf { it.amount } })
}
```
```output
paid total 155000
cancelled 1
largest ana 75000
customers ana,cici
175000
{ana=125000, budi=20000, cici=30000}
```

## Scope functions and sequences

`let`, `also`, `apply`, `run` and `with` run a block with an object: `?.let { }` runs only for non-null values, `apply { }` configures an object and returns it, `also { }` adds a side effect such as logging. Collections are **eager**: each step builds a full list. `asSequence()` (or `generateSequence`) makes a pipeline **lazy**, so elements flow through one at a time and infinite sequences work.

```kotlin run
fun main() {
    val name: String? = "sari"
    name?.let { println("Hello, ${it.replaceFirstChar(Char::uppercase)}") }
    val list = mutableListOf<Int>().apply {
        add(3)
        add(1)
    }.also { println("built $it") }
    println(list.sorted())

    val evenSquares = generateSequence(1) { it + 1 }.map { it * it }.filter { it % 2 == 0 }
    println(evenSquares.take(5).toList())
    val fib = generateSequence(0 to 1) { (a, b) -> b to a + b }.map { it.first }
    println(fib.take(10).toList())
}
```
```output
Hello, Sari
built [3, 1]
[1, 3]
[4, 16, 36, 64, 100]
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

<!-- quiz -->
1. What is `it` inside `list.map { it * 2 }`?
   - [x] The single parameter of the lambda
   - [ ] The list
   - [ ] A keyword for loops
   > Name it explicitly when the lambda grows.
2. What does `listOf(1, 2, 3).fold(0) { acc, x -> acc + x }` return?
   - [x] 6
   - [ ] [1, 3, 6]
   - [ ] 0
   > sum() does the same here.
3. When does `value?.let { … }` run its block?
   - [x] Only when value is not null
   - [ ] Always
   - [ ] Only when value is null
   > Inside, it is the non-null value.
4. Why can `generateSequence(1) { it + 1 }.take(5)` finish?
   - [x] Sequences are lazy and compute only what is asked for
   - [ ] Kotlin limits it automatically
   - [ ] It does not finish
   > A list could not be infinite.
<!-- /quiz -->
