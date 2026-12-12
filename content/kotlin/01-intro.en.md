---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What Kotlin is for, fun main and println, string templates, compile errors, and exceptions that stop a program.
---

## What Kotlin is

Kotlin is a statically typed language from JetBrains that runs on the Java Virtual Machine (JVM), in browsers (Kotlin/JS and Wasm) and natively. It is the recommended language for Android apps, and it is used for back ends with Spring Boot and Ktor. Kotlin works with every Java library, but it is shorter and safer: types are inferred, `null` is part of the type system, and data classes, extension functions and coroutines are built in.

Kotlin does not run inside a browser tab yet, so on this page your program is sent to **JetBrains' compiler service** (the one behind play.kotlinlang.org), compiled for the JVM and run there. It needs an internet connection, and the server's working folder is read-only; the files lesson uses the temporary folder instead.

<!-- diagram: how-code-runs -->

## Your first program

A Kotlin program starts at `fun main()`. `println` prints a value and a newline, `print` prints without one. A string can contain **templates**: `$name` inserts a variable and `${expression}` inserts any expression. Statements need no semicolons.

```kotlin run
fun main() {
    println("hello what can we build now?")
    val year = 2026
    println("20 lessons in $year")
    println("next year is ${year + 1}")
    print("no newline, ")
    println("then one")
    println(listOf(3, 1, 2).sorted())
}
```
```output
hello what can we build now?
20 lessons in 2026
next year is 2027
no newline, then one
[1, 2, 3]
```

`val` declares a value that cannot be reassigned. `listOf(3, 1, 2).sorted()` shows that collections print readably without extra code.

## Comments and compile errors

`//` comments run to the end of the line, `/* … */` can span lines, and `/** … */` above a function is a KDoc comment that editors show as help. Kotlin is compiled before it runs: the compiler checks every type and refuses the program with the file, line, column and the problem. Nothing runs until it compiles.

```kotlin run
/** Adds 11% tax to a price in rupiah. */
fun withTax(price: Int): Int {
    return price + price * 11 / 100
}

fun main() {
    println("start")
    val total = withTax("12500")
    println(total)
}
```
```output
Main.kt:8:25: error: Argument type mismatch: actual type is 'String', but 'Int' was expected.
```

`withTax` expects an `Int`, and `"12500"` is a `String`, so the compiler stops at line 8. `start` is never printed.

## Exceptions

Some mistakes can only be found while the program runs: dividing an integer by zero, reading past the end of a list, converting `"abc"` to a number. Kotlin reports them by **throwing an exception**. If nothing catches it (lesson 13), the program stops and prints the exception's type, message and the line where it happened. Output printed before that point stays.

```kotlin run
fun main() {
    val prices = listOf(12500, 5000, 0)
    for (p in prices) {
        println("per item: ${100000 / p}")
    }
    println("never printed")
}
```
```output
per item: 8
per item: 20
Exception in thread "main" java.lang.ArithmeticException: / by zero
    at main (Main.kt:4)
```

The first two lines are printed, then `100000 / 0` throws an `ArithmeticException` and the program stops at line 4.

## How to read this course

Each lesson has short programs you can run and edit, and a quiz. At the end of each chapter, an exam has questions and coding tasks with tests; you pass with 100%, and every answer, right or wrong, comes with an explanation.

<!-- quiz -->
1. Where does a Kotlin program start?
   - [x] At `fun main()`
   - [ ] At the first line of the file
   - [ ] At `class Main`
   > main may also take args: Array<String>.
2. What does `println("sum ${2 + 3}")` print?
   - [x] sum 5
   - [ ] sum ${2 + 3}
   - [ ] sum 23
   > $name works for a plain variable.
3. A program has a type error on line 20. Do lines 1 to 19 run?
   - [x] No, nothing runs until it compiles
   - [ ] Yes
   - [ ] Only println lines
   > Exceptions are different: earlier output stays.
4. What does `val` mean?
   - [x] A value that cannot be reassigned
   - [ ] A variable that can change
   - [ ] A constant known at compile time
   > var can be reassigned; const val is compile-time.
<!-- /quiz -->
