---
title: Exam: Classes and objects
---

<!-- quiz -->
1. What does `var balance = 0L; private set` inside a class mean?
   - [x] Readable everywhere, changeable only inside the class
   - [ ] Private to read and write
   - [ ] A constant
   > This protects the class rules.
2. What do two data class objects with equal properties give with `==`?
   - [x] true
   - [ ] false
   - [ ] A compile error
   > === would be false: two objects.
3. What lets `Money(1) + Money(2)` compile?
   - [x] An `operator fun plus` in Money
   - [ ] Nothing, it always works
   - [ ] Making Money a data class
   > Operators map to named functions.
<!-- /quiz -->

<!-- task -->
## Bank account

Write `class Account(val owner: String)` with `var balance: Long` that has a `private set`, `fun deposit(amount: Long)` and `fun withdraw(amount: Long): Boolean` (returns false and changes nothing when funds are short). The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.

```kotlin starter
class Account(val owner: String) {
    // your code here
    val balance: Long = 0
}

fun main() {
    val account = Account(readln())
    for (line in generateSequence(::readlnOrNull)) {
        val (command, amount) = line.split(" ")
    }
    println("${account.owner}: ${account.balance}")
}
```

```kotlin solution
class Account(val owner: String) {
    var balance: Long = 0
        private set

    fun deposit(amount: Long) {
        balance += amount
    }

    fun withdraw(amount: Long): Boolean {
        if (amount > balance) return false
        balance -= amount
        return true
    }
}

fun main() {
    val account = Account(readln())
    for (line in generateSequence(::readlnOrNull)) {
        val (command, amount) = line.split(" ")
        val ok = if (command == "deposit") {
            account.deposit(amount.toLong())
            true
        } else {
            account.withdraw(amount.toLong())
        }
        println(if (ok) "ok ${account.balance}" else "error: insufficient funds (${account.balance})")
    }
    println("${account.owner}: ${account.balance}")
}
```

```tests
in:
Nina
deposit 100
withdraw 30
withdraw 100
out:
ok 100
ok 70
error: insufficient funds (70)
Nina: 70
---
in:
Budi
out:
Budi: 0
---
in:
Sari
withdraw 1
deposit 5
withdraw 5
out:
error: insufficient funds (0)
ok 5
ok 0
Sari: 0
```

<!-- explain -->
**Theory.** With `private set`, code outside the class can read `balance` but not assign it, so the only way to lower it is `withdraw`, which refuses to go below zero: encapsulation. `val owner` in the constructor is a read-only property.

**Practice.** Returning `Boolean` from `withdraw` lets the caller decide what to print; the class never prints.
<!-- /task -->

<!-- task -->
## Money type

Write `data class Money(val amount: Long) : Comparable<Money>` with `operator fun plus`, `operator fun times(n: Int)`, `compareTo`, and a `toString()` that returns `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.

```kotlin starter
data class Money(val amount: Long) {
    // your code here
}

fun main() {
    val lines = mutableListOf<Money>()
    for (line in generateSequence(::readlnOrNull)) {
        val (price, qty) = line.split(" ")
    }
}
```

```kotlin solution
data class Money(val amount: Long) : Comparable<Money> {
    operator fun plus(other: Money) = Money(amount + other.amount)
    operator fun times(n: Int) = Money(amount * n)
    override fun compareTo(other: Money) = amount.compareTo(other.amount)
    override fun toString() = "Rp" + amount.toString().reversed().chunked(3).joinToString(".").reversed()
}

fun main() {
    val lines = mutableListOf<Money>()
    for (line in generateSequence(::readlnOrNull)) {
        val (price, qty) = line.split(" ")
        val unit = Money(price.toLong())
        val total = unit * qty.toInt()
        lines += total
        println("$qty x $unit = $total")
    }
    println("total ${lines.fold(Money(0)) { sum, m -> sum + m }}")
    println("max ${lines.max()}")
}
```

```tests
in:
12500 3
5000 2
out:
3 x Rp12.500 = Rp37.500
2 x Rp5.000 = Rp10.000
total Rp47.500
max Rp37.500
---
in:
1250000 1
out:
1 x Rp1.250.000 = Rp1.250.000
total Rp1.250.000
max Rp1.250.000
---
in:
999 1
1 1000
out:
1 x Rp999 = Rp999
1000 x Rp1 = Rp1.000
total Rp1.999
max Rp1.000
```

<!-- explain -->
**Theory.** `operator fun plus` and `times` give `Money` the `+` and `*` operators, each returning a new value. Implementing `Comparable<Money>` is what `max()` needs. The thousands separator is built by reversing the digits, cutting them into groups of three with `chunked(3)`, joining with `.` and reversing back, which works whatever the server's locale is.

**Practice.** `fold(Money(0)) { sum, m -> sum + m }` sums the lines with the `+` you defined.
<!-- /task -->
