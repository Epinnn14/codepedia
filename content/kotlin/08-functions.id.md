---
title: Fungsi
level: beginner
minutes: 25
summary: Mendeklarasikan fungsi, badan ekspresi, argumen bawaan dan bernama, vararg, Unit dan Nothing, extension function, fungsi lokal dan rekursif, dan tailrec.
---

## Mendeklarasikan fungsi

`fun nama(param: Tipe): TipeKembalian { … }` mendeklarasikan fungsi; tipe parameter wajib ditulis. Fungsi satu ekspresi bisa memakai `=`: `fun square(x: Int) = x * x`, dan tipe kembaliannya disimpulkan. Parameter bisa punya **nilai bawaan**, pemanggil bisa mengirim **argumen bernama** dalam urutan apa pun, dan `vararg` menerima berapa pun nilai. Fungsi yang tidak mengembalikan apa pun yang berguna mengembalikan `Unit`.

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

`*array` menyebarkan array ke dalam `vararg`. Argumen bernama membuat panggilan dengan beberapa nilai bertipe sama mudah dibaca dan aman.

## Mengirim nilai dan extension function

Argumen dikirim sebagai **referensi ke objek**, dan parameter bersifat hanya-baca (`val`). Fungsi bisa mengubah objek yang bisa diubah yang dikirim pemanggil (`cart.add(…)`), tetapi tidak bisa memberi nilai baru ke variabel milik pemanggil. **Extension function** menambahkan method ke tipe yang sudah ada tanpa mengubahnya: `fun String.initials() = …` lalu bisa dipanggil sebagai `"budi santoso".initials()`.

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

Di dalam extension function, `this` (sering tidak ditulis) adalah nilai tempat fungsi itu dipanggil.

## Rekursi, fungsi lokal, dan Nothing

Fungsi bisa memanggil dirinya sendiri; setiap panggilan mendapat frame-nya sendiri di call stack, dan kasus dasar menghentikannya. Ketika panggilan rekursif adalah tindakan paling akhir, `tailrec` membuat compiler mengubahnya menjadi loop, sehingga tidak bisa membuat stack meluap. Fungsi bisa dideklarasikan di dalam fungsi lain agar fungsi bantu tetap privat. Fungsi yang tidak pernah kembali secara normal, seperti fungsi yang selalu melempar exception, punya tipe kembalian `Nothing`.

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
1. Bagaimana memanggil `fun greet(name: String, greeting: String = "Hi")` dengan sapaan lain?
   - [x] `greet("Sari", greeting = "Halo")`
   - [ ] `greet("Sari", greeting: "Halo")`
   - [ ] `greet(greeting -> "Halo")`
   > Argumen bernama memakai =.
2. Apa itu extension function?
   - [x] Fungsi yang dipanggil seperti method pada tipe yang sudah ada, tanpa mengubahnya
   - [ ] Fungsi yang mewarisi class
   - [ ] Fungsi yang lebih panjang
   > Sebagian besar pustaka standar adalah extension.
3. Bisakah fungsi memberi nilai baru ke variabel milik pemanggil yang dikirim kepadanya?
   - [x] Tidak, parameter bersifat hanya-baca
   - [ ] Ya
   - [ ] Hanya dengan var
   > Tetapi ia bisa mengubah objek yang bisa diubah.
4. Apa yang dilakukan `tailrec`?
   - [x] Mengubah rekursi ekor menjadi loop sehingga stack tidak bisa meluap
   - [ ] Mempercepat rekursi dengan cache
   - [ ] Tidak ada
   > Panggilan rekursifnya harus menjadi tindakan terakhir.
<!-- /quiz -->
