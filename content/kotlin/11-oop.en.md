---
title: Classes and objects
level: intermediate
minutes: 30
summary: Classes with primary constructors, properties with val and var, private set, init blocks, methods and toString, data classes with copy and equals, objects and companion objects, and inheritance with open and override.
---

## Classes and properties

`class Account(val owner: String)` declares a class with a **primary constructor**; `val` and `var` in the parentheses create properties directly. Properties in the body can have a `private set`, so anyone can read them but only the class can change them. `init { }` blocks run during construction and are the place for checks like `require`. `toString()` decides how the object prints.

<!-- diagram: class-instances -->

```kotlin run
class Account(val owner: String) {
    var balance: Long = 0
        private set

    init {
        require(owner.isNotBlank()) { "owner must not be blank" }
    }

    fun deposit(amount: Long) {
        balance += amount
    }

    fun withdraw(amount: Long): Boolean {
        if (amount > balance) return false
        balance -= amount
        return true
    }

    override fun toString() = "$owner: $balance"
}

fun main() {
    val acc = Account("Sari")
    acc.deposit(100)
    println("${acc.withdraw(30)} ${acc.withdraw(500)}")
    println(acc)
    Account(" ")
}
```
```output
true false
Sari: 70
Exception in thread "main" java.lang.IllegalArgumentException: owner must not be blank
    at <init> (Main.kt:6)
```

`acc.balance = 0` outside the class would not compile because of `private set`. `require` throws an `IllegalArgumentException` with the given message when its condition is false.

## Data classes, objects and companions

A `data class` generates `equals`, `hashCode`, `toString`, `copy` and destructuring from its constructor properties, which is ideal for values. `object` declares a single instance (a singleton). A `companion object` inside a class holds members called on the class itself, such as factory functions and constants.

```kotlin run
data class Money(val amount: Long) : Comparable<Money> {
    operator fun plus(other: Money) = Money(amount + other.amount)
    operator fun times(n: Int) = Money(amount * n)
    override fun compareTo(other: Money) = amount.compareTo(other.amount)
    override fun toString() = "Rp%,d".format(amount).replace(',', '.')

    companion object {
        val ZERO = Money(0)
        fun of(text: String) = Money(text.toLong())
    }
}

object Shop {
    const val NAME = "Warung Sari"
    fun greet() = "Welcome to $NAME"
}

fun main() {
    val total = Money(12_500) * 3 + Money.of("1250000")
    println("$total ${Money.ZERO} ${Money(5) == Money(5)} ${listOf(Money(5), Money(2)).max()}")
    val (amount) = total
    println(amount)
    println(Shop.greet())
}
```
```output
Rp1.287.500 Rp0 true Rp5
1287500
Welcome to Warung Sari
```

`operator fun plus` lets `Money` use `+`, and implementing `Comparable` lets `max()` and `sorted()` work. Two data class objects with the same values are equal with `==`.

## Inheritance

Classes are **final** by default. Mark a class `open` to allow subclasses, and mark each overridable method `open` too; subclasses write `override`. `super.method()` calls the parent's version. `is` checks the type, including parents. Prefer composition and interfaces (lesson 12) when inheritance is not a natural "is a" relationship.

```kotlin run
open class Animal(protected val name: String) {
    open fun sound() = "a sound"
    open fun describe() = "$name makes ${sound()}"
}

open class Cat(name: String) : Animal(name) {
    override fun sound() = "meow"
}

class Kitten(name: String) : Cat(name) {
    override fun describe() = super.describe() + " (softly)"
}

fun main() {
    listOf(Animal("Ox"), Cat("Tom"), Kitten("Mimi")).forEach { println(it.describe()) }
    println(Kitten("x") is Animal)
}
```
```output
Ox makes a sound
Tom makes meow
Mimi makes meow (softly)
true
```

<!-- quiz -->
1. What does `var balance: Long = 0; private set` allow?
   - [x] Anyone can read it; only the class can change it
   - [ ] Nobody can read it
   - [ ] Anyone can change it
   > Encapsulation protects the rules.
2. What does a data class generate?
   - [x] equals, hashCode, toString, copy and componentN
   - [ ] Only toString
   - [ ] A database table
   > Only from primary constructor properties.
3. Can you subclass a Kotlin class that is not marked open?
   - [x] No, classes are final by default
   - [ ] Yes
   - [ ] Only data classes
   > Methods also need open to be overridden.
4. Where do factory functions and class-level constants usually go?
   - [x] In a companion object
   - [ ] In init
   - [ ] In toString
   > They are called on the class itself.
<!-- /quiz -->
