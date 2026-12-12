---
title: Package, visibilitas, dan Gradle
level: intermediate
minutes: 25
summary: Package dan import, alias import, deklarasi tingkat atas, visibilitas dengan private, internal, protected, dan public, object sebagai namespace, dan dependensi dengan Gradle.
---

## Package dan import

Setiap file bisa diawali `package com.warung.billing`; semua isinya menjadi milik package itu. `import com.warung.billing.Invoice` membawa sebuah nama, `import … as Alias` menggantinya untuk menghindari bentrok, dan `import kotlin.math.*` mengimpor semuanya dari sebuah package. Fungsi, property, dan class bisa tinggal langsung di **tingkat atas** sebuah file; tidak perlu membungkus fungsi bantu di dalam class.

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

## Visibilitas

Deklarasi bersifat `public` secara bawaan. `private` membatasi deklarasi tingkat atas ke **file**-nya dan member ke class-nya; `protected` menambahkan subclass; `internal` berarti terlihat di dalam **modul** yang sama (modul Gradle, yang dikompilasi bersama). Jaga fungsi bantu tetap `private` agar permukaan publik sebuah file atau class tetap kecil. `object` mengelompokkan fungsi yang berkaitan di bawah satu nama.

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

Baris terakhir yang dijadikan komentar tidak akan bisa dikompilasi: `round1` bersifat privat milik `Temperature`, dan compiler melaporkan "Cannot access 'round1': it is private". `Math.round(x * 10) / 10.0` membulatkan setengah ke atas, seperti pembulatan sekolah untuk bilangan positif.

## Gradle dan dependensi

Proyek Kotlin dibangun dengan **Gradle** memakai skrip Kotlin, `build.gradle.kts`. Pustaka berasal dari Maven Central dan didaftarkan di bawah `dependencies`; Gradle mengunduhnya lalu membangun proyek dengan `./gradlew build`, menjalankannya dengan `./gradlew run`, dan mengujinya dengan `./gradlew test`. Proyek besar dipecah menjadi beberapa modul Gradle, dan di situlah `internal` berperan.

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
1. Apa arti `private` pada fungsi tingkat atas?
   - [x] Hanya terlihat di file yang sama
   - [ ] Hanya terlihat di class yang sama
   - [ ] Terlihat di mana saja
   > internal memperluasnya ke modul.
2. Apa yang dilakukan `import java.time.LocalDate as Date`?
   - [x] Membuat file bisa merujuk LocalDate sebagai Date
   - [ ] Membuat class baru
   - [ ] Menyalin file-nya
   > Alias menghindari bentrok nama.
3. Di mana dependensi proyek Kotlin dideklarasikan?
   - [x] Di build.gradle.kts
   - [ ] Di package.json
   - [ ] Di bagian atas setiap file
   > Gradle mengunduhnya dari Maven Central.
4. Apakah fungsi bantu harus tinggal di dalam class?
   - [x] Tidak, mereka bisa menjadi deklarasi tingkat atas
   - [ ] Ya
   - [ ] Hanya di object
   > Tidak seperti Java, Kotlin punya fungsi tingkat atas.
<!-- /quiz -->
