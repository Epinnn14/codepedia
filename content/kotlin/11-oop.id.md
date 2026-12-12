---
title: Class dan objek
level: intermediate
minutes: 30
summary: Class dengan primary constructor, property dengan val dan var, private set, blok init, method dan toString, data class dengan copy dan equals, object dan companion object, serta pewarisan dengan open dan override.
---

## Class dan property

`class Account(val owner: String)` mendeklarasikan class dengan **primary constructor**; `val` dan `var` di dalam tanda kurung langsung membuat property. Property di badan class bisa punya `private set`, sehingga siapa pun bisa membacanya tetapi hanya class itu yang bisa mengubahnya. Blok `init { }` berjalan saat konstruksi dan menjadi tempat pemeriksaan seperti `require`. `toString()` menentukan bagaimana objek tercetak.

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

`acc.balance = 0` di luar class tidak akan bisa dikompilasi karena `private set`. `require` melempar `IllegalArgumentException` dengan pesan yang diberikan ketika kondisinya false.

## Data class, object, dan companion

`data class` membuat `equals`, `hashCode`, `toString`, `copy`, dan destructuring dari property constructor-nya, sangat cocok untuk nilai. `object` mendeklarasikan satu instance (singleton). `companion object` di dalam class berisi member yang dipanggil pada class itu sendiri, seperti fungsi factory dan konstanta.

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

`operator fun plus` membuat `Money` bisa memakai `+`, dan mengimplementasikan `Comparable` membuat `max()` dan `sorted()` bekerja. Dua objek data class dengan nilai yang sama dianggap sama dengan `==`.

## Pewarisan

Class bersifat **final** secara bawaan. Tandai class dengan `open` untuk mengizinkan subclass, dan tandai juga setiap method yang boleh di-override dengan `open`; subclass menulis `override`. `super.method()` memanggil versi induk. `is` memeriksa tipe, termasuk induknya. Utamakan komposisi dan interface (pelajaran 12) ketika pewarisan bukan hubungan "adalah sebuah" yang alami.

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
1. Apa yang diizinkan `var balance: Long = 0; private set`?
   - [x] Siapa pun bisa membacanya; hanya class itu yang bisa mengubahnya
   - [ ] Tidak ada yang bisa membacanya
   - [ ] Siapa pun bisa mengubahnya
   > Enkapsulasi melindungi aturannya.
2. Apa yang dibuat oleh data class?
   - [x] equals, hashCode, toString, copy, dan componentN
   - [ ] Hanya toString
   - [ ] Tabel database
   > Hanya dari property primary constructor.
3. Bisakah mewarisi class Kotlin yang tidak ditandai open?
   - [x] Tidak, class bersifat final secara bawaan
   - [ ] Ya
   - [ ] Hanya data class
   > Method juga butuh open agar bisa di-override.
4. Di mana fungsi factory dan konstanta tingkat class biasanya ditaruh?
   - [x] Di companion object
   - [ ] Di init
   - [ ] Di toString
   > Mereka dipanggil pada class itu sendiri.
<!-- /quiz -->
