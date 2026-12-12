---
title: Packages, visibility and Gradle
level: intermediate
minutes: 25
summary: Packages and imports, import aliases, top-level declarations, visibility with private, internal, protected and public, objects as namespaces, and dependencies with Gradle.
---

## Packages and imports

Each file can start with `package com.warung.billing`; everything in it belongs to that package. `import com.warung.billing.Invoice` brings a name in, `import … as Alias` renames it to avoid clashes, and `import kotlin.math.*` imports everything from a package. Functions, properties and classes can live directly at the **top level** of a file; there is no need to wrap helpers in a class.

```kotlin run
import kotlin.math.PI
import kotlin.math.roundToInt
import java.time.LocalDate as Date

val VAT_RATE = 0.11 // a top-level property

fun vat(amount: Long): Long = (amount * VAT_RATE).toLong()

fun main() {
    println("${vat(100_000)} ${(PI * 100).roundToInt()} ${Date.of(2026, 12, 12).dayOfWeek}")
}
```
```output
11000 314 SATURDAY
```

## Visibility

Declarations are `public` by default. `private` limits a top-level declaration to its **file** and a member to its class; `protected` adds subclasses; `internal` means visible inside the same **module** (a Gradle module, compiled together). Keep helpers `private` so the public surface of a file or class stays small. An `object` groups related functions under one name.

```kotlin run
object Temperature {
    fun cToF(c: Double) = round1(c * 9 / 5 + 32)
    fun fToC(f: Double) = round1((f - 32) * 5 / 9)

    private fun round1(x: Double) = Math.round(x * 10) / 10.0
}

class Inventory {
    private val stock = sortedMapOf<String, Int>()
    internal var changes = 0
        private set

    fun add(item: String, qty: Int) {
        stock[item] = (stock[item] ?: 0) + qty
        changes++
    }

    fun report() = stock.entries.joinToString(" ") { "${it.key}:${it.value}" }
}

fun main() {
    println("${Temperature.cToF(36.6)} ${Temperature.fToC(98.6)}")
    val inv = Inventory()
    inv.add("tea", 2)
    inv.add("rice", 5)
    println("${inv.report()} after ${inv.changes} changes")
    // println(Temperature.round1(2.345)) // does not compile: round1 is private
}
```
```output
97.9 37.0
rice:5 tea:2 after 2 changes
```

The commented-out last line would not compile: `round1` is private to `Temperature`, and the compiler reports "Cannot access 'round1': it is private". `Math.round(x * 10) / 10.0` rounds halves up, like school rounding for positive numbers.

## Gradle and dependencies

Kotlin projects are built with **Gradle** using a Kotlin script, `build.gradle.kts`. Libraries come from Maven Central and are listed under `dependencies`; Gradle downloads them and builds the project with `./gradlew build`, runs it with `./gradlew run` and tests with `./gradlew test`. Large projects split into several Gradle modules, which is where `internal` matters.

```kotlin
plugins {
    kotlin("jvm") version "2.2.0"
    application
}

repositories { mavenCentral() }

dependencies {
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:1.10.2")
    testImplementation(kotlin("test"))
}

application { mainClass.set("com.warung.MainKt") }
```

<!-- quiz -->
1. What does `private` on a top-level function mean?
   - [x] Visible only in the same file
   - [ ] Visible only in the same class
   - [ ] Visible everywhere
   > internal widens it to the module.
2. What does `import java.time.LocalDate as Date` do?
   - [x] Lets the file refer to LocalDate as Date
   - [ ] Creates a new class
   - [ ] Copies the file
   > Aliases avoid name clashes.
3. Where are a Kotlin project's dependencies declared?
   - [x] In build.gradle.kts
   - [ ] In package.json
   - [ ] At the top of each file
   > Gradle downloads them from Maven Central.
4. Do helper functions need to live inside a class?
   - [x] No, they can be top-level declarations
   - [ ] Yes
   - [ ] Only in an object
   > Unlike Java, Kotlin has top-level functions.
<!-- /quiz -->
