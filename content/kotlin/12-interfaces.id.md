---
title: Interface, sealed type, dan generik
level: intermediate
minutes: 30
summary: Interface dengan member abstrak dan bawaan, polimorfisme, class abstrak, sealed interface dengan when yang lengkap, fungsi dan class generik, serta batas atas.
---

## Interface

`interface` mendaftar member yang dijanjikan sebuah class; ia juga bisa menyediakan **implementasi bawaan** dan property abstrak. Sebuah class bisa mengimplementasikan berapa pun interface, dan kode yang menerima interface itu bekerja dengan semuanya. `abstract class` juga bisa menyimpan state dan parameter constructor, tetapi sebuah class hanya bisa mewarisi satu.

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

## Sealed type

`sealed interface` (atau `sealed class`) punya himpunan subtipe yang tertutup, semuanya diketahui compiler. `when` atasnya tidak butuh `else`, dan menambahkan subtipe baru mengubah setiap `when` yang belum lengkap menjadi error kompilasi. Inilah cara yang umum untuk memodelkan hasil "salah satu dari bentuk ini": berhasil atau gagal, atau event yang bisa diterima sebuah layar.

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

## Generik

Parameter tipe membuat fungsi dan class bekerja untuk banyak tipe: `fun <T> firstOrDefault(items: List<T>, default: T): T`. **Batas atas** seperti `<T : Comparable<T>>` membatasi `T` ke tipe yang bisa dibandingkan, dan itulah yang membuat fungsinya bisa memanggil `>`. Class generik seperti `class Box<T>(val value: T)` bekerja dengan cara yang sama.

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
1. Bisakah interface Kotlin berisi badan method?
   - [x] Ya, implementasi bawaan
   - [ ] Tidak
   - [ ] Hanya yang statis
   > Ia tidak bisa menyimpan state dalam field.
2. Mengapa `when` atas sealed interface tidak butuh else?
   - [x] Semua subtipe diketahui compiler
   - [ ] else dilarang
   - [ ] Sealed type tidak bisa dibandingkan
   > Subtipe baru membuat when yang belum lengkap gagal dikompilasi.
3. Apa arti `<T : Comparable<T>>`?
   - [x] T harus tipe yang bisa membandingkan dirinya
   - [ ] T adalah subclass Comparable hanya saat berjalan
   - [ ] Tidak ada
   > Ini adalah batas atas.
4. Berapa banyak interface yang bisa diimplementasikan sebuah class?
   - [x] Berapa pun
   - [ ] Satu
   - [ ] Dua
   > Tetapi ia paling banyak mewarisi satu class.
<!-- /quiz -->
