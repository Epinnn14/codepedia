---
title: Testing dan debugging
level: advanced
minutes: 25
summary: Unit test dengan kotlin.test dan JUnit 5, assertEquals dan assertFailsWith, tes berparameter, fungsi bantu pemeriksa kecil, require dan check sebagai assertion saat berjalan, dan perkakas debugging.
---

## Unit test

Proyek Kotlin menguji dengan **kotlin.test** di atas JUnit 5 (atau Kotest). Sebuah tes adalah fungsi beranotasi `@Test` di `src/test/kotlin`; `assertEquals(harapan, hasil)` membandingkan dan mencetak kedua nilai saat gagal, dan `assertFailsWith<SomeException> { … }` memeriksa bahwa kodenya melempar exception. `./gradlew test` menjalankan semuanya.

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith

class PricesTest {
    @Test
    fun tenPercent() = assertEquals(45_000, discount(50_000, 10))

    @Test
    fun manyCases() {
        for ((price, percent, expected) in listOf(Triple(1000, 0, 1000), Triple(999, 50, 500))) {
            assertEquals(expected, discount(price, percent), "discount($price, $percent)")
        }
    }

    @Test
    fun negativePercentThrows() {
        assertFailsWith<IllegalArgumentException> { discount(100, -5) }
    }
}
```

```text
$ ./gradlew test
BUILD SUCCESSFUL: 3 tests completed, 0 failed
```

## Fungsi bantu pemeriksa

Inti framework tes itu kecil: bandingkan, dan saat gagal cetak kedua nilai. Parameter tipe reified milik Kotlin tidak dibutuhkan untuk ini; fungsi generik dengan `==` sudah cukup.

```kotlin run
fun discount(price: Int, percent: Int): Int = price - price * percent / 100

fun initials(name: String) = name.split(" ").filter { it.isNotEmpty() }.joinToString("") { "${it[0]}." }

var run = 0
var failed = 0

fun <T> check(name: String, got: T, want: T) {
    run++
    if (got != want) {
        failed++
        println("FAIL $name: got $got, want $want")
    }
}

fun main() {
    check("10% off", discount(50_000, 10), 45_000)
    check("half of 999", discount(999, 50), 499)
    check("initials", initials("budi santoso"), "B.S.")
    check("one word", initials("Ana"), "A.")
    println("$run run, $failed failed")
}
```
```output
FAIL half of 999: got 500, want 499
FAIL initials: got b.s., want B.S.
4 run, 2 failed
```

Dua pemeriksaan gagal dengan alasan berbeda. `discount(999, 50)` bernilai `500`, karena `999 * 50 / 100` membulatkan **potongannya** ke bawah menjadi 499, jadi harapannya yang salah. `initials("budi santoso")` menyalin huruf apa adanya, jadi **kodenya** butuh `uppercaseChar()`. Mencetak kedua nilai memberi tahu mana yang harus diperbaiki.

## Assertion saat berjalan dan debugging

- `require` memeriksa argumen dan `check` memeriksa state ketika program berjalan; keduanya selalu menyala, tidak seperti `assert` di Java.
- IntelliJ IDEA dan Android Studio punya breakpoint, debugger yang memahami coroutine, dan evaluate-expression.
- Baca stack trace dari atas: exception dan pesannya, lalu baris pertama yang ada di kodemu sendiri.
- **detekt** dan **ktlint** menemukan masalah gaya dan bug yang umum sebelum kode berjalan.

```kotlin run
fun average(values: List<Int>): Double {
    require(values.isNotEmpty()) { "average needs at least one value" }
    return values.average()
}

class Stack {
    private val items = ArrayDeque<Int>()
    fun push(x: Int) = items.addLast(x)
    fun pop(): Int {
        check(items.isNotEmpty()) { "pop on an empty stack" }
        return items.removeLast()
    }
}

fun main() {
    println(average(listOf(2, 4, 9)))
    val s = Stack()
    s.push(1)
    println(s.pop())
    println(runCatching { s.pop() }.exceptionOrNull())
    println(average(emptyList()))
}
```
```output
5.0
1
java.lang.IllegalStateException: pop on an empty stack
Exception in thread "main" java.lang.IllegalArgumentException: average needs at least one value
    at average (Main.kt:2)
```

<!-- quiz -->
1. Bagaimana urutan argumen di `assertEquals`?
   - [x] Harapan dulu, lalu hasil
   - [ ] Hasil dulu
   - [ ] Tidak berpengaruh
   > Menukarnya membuat pesan kegagalan menyesatkan.
2. Bagaimana menguji bahwa kode melempar IllegalArgumentException?
   - [x] `assertFailsWith<IllegalArgumentException> { … }`
   - [ ] try/catch dan println
   - [ ] Tidak bisa
   > Ia juga mengembalikan exception-nya.
3. Apakah `require` dan `check` dimatikan di produksi?
   - [x] Tidak, keduanya selalu berjalan
   - [ ] Ya
   - [ ] Hanya check
   > assert di Java butuh -ea agar berjalan.
4. Sebuah pemeriksaan gagal. Apa yang mungkin salah?
   - [x] Kodenya atau harapannya
   - [ ] Hanya kodenya
   - [ ] Hanya compiler-nya
   > Baca kedua nilai untuk memutuskan.
<!-- /quiz -->
