---
title: Interfaces, sealed types and generics
level: intermediate
minutes: 30
summary: Interfaces with abstract and default members, polymorphism, abstract classes, sealed interfaces with exhaustive when, generic functions and classes, and upper bounds.
---

## Interfaces

An `interface` lists members a class promises to have; it can also provide **default implementations** and abstract properties. A class implements any number of interfaces, and code that accepts the interface works with all of them. An `abstract class` can hold state and constructor parameters as well, but a class extends only one.

```kotlin run
import kotlin.math.PI

interface Shape {
    val name: String
    fun area(): Double
    fun describe() = "%s %.2f".format(name, area()) // default implementation
}

class Circle(private val r: Double) : Shape {
    override val name = "circle"
    override fun area() = PI * r * r
}

class Rect(private val w: Double, private val h: Double) : Shape {
    override val name = "rect"
    override fun area() = w * h
}

fun totalArea(shapes: List<Shape>) = shapes.sumOf { it.area() }

fun main() {
    val shapes = listOf(Circle(1.0), Rect(2.0, 3.0))
    shapes.forEach { println(it.describe()) }
    println("total %.2f".format(totalArea(shapes)))
}
```
```output
circle 3.14
rect 6.00
total 9.14
```

## Sealed types

A `sealed interface` (or `sealed class`) has a closed set of subtypes, all known to the compiler. A `when` over it needs no `else`, and adding a new subtype turns every incomplete `when` into a compile error. This is the usual way to model "one of these shapes" results: success or failure, or the events a screen can receive.

```kotlin run
sealed interface Payment {
    data class Cash(val amount: Long) : Payment
    data class Card(val amount: Long, val last4: String) : Payment
    data object Free : Payment
}

fun receipt(p: Payment): String = when (p) {
    is Payment.Cash -> "cash ${p.amount}"
    is Payment.Card -> "card *${p.last4} ${p.amount}"
    Payment.Free -> "free"
}

fun main() {
    listOf(Payment.Cash(50_000), Payment.Card(120_000, "4321"), Payment.Free).forEach { println(receipt(it)) }
}
```
```output
cash 50000
card *4321 120000
free
```

## Generics

Type parameters make functions and classes work for many types: `fun <T> firstOrDefault(items: List<T>, default: T): T`. An **upper bound** such as `<T : Comparable<T>>` restricts `T` to types that can be compared, which is what lets the function call `>`. Generic classes such as `class Box<T>(val value: T)` work the same way.

```kotlin run
fun <T : Comparable<T>> largest(items: List<T>): T? {
    var best: T? = null
    for (item in items) {
        if (best == null || item > best) best = item
    }
    return best
}

class Box<T>(val value: T) {
    fun <R> map(f: (T) -> R): Box<R> = Box(f(value))
    override fun toString() = "Box($value)"
}

fun main() {
    println("${largest(listOf(3, 9, 4))} ${largest(listOf(1.5, 0.5))} ${largest(listOf("pear", "apple"))} ${largest(emptyList<Int>())}")
    println(Box(21).map { it * 2 }.map { "answer $it" })
}
```
```output
9 1.5 pear null
Box(answer 42)
```

<!-- quiz -->
1. Can a Kotlin interface contain method bodies?
   - [x] Yes, default implementations
   - [ ] No
   - [ ] Only static ones
   > It cannot hold state in fields.
2. Why does a `when` over a sealed interface need no else?
   - [x] All subtypes are known to the compiler
   - [ ] else is forbidden
   - [ ] Sealed types cannot be compared
   > A new subtype makes incomplete whens fail to compile.
3. What does `<T : Comparable<T>>` mean?
   - [x] T must be a type that can compare itself
   - [ ] T is a subclass of Comparable only at run time
   - [ ] Nothing
   > This is an upper bound.
4. How many interfaces can a class implement?
   - [x] Any number
   - [ ] One
   - [ ] Two
   > But it extends at most one class.
<!-- /quiz -->
