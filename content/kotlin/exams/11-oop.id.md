---
title: Ujian: Class dan objek
---

<!-- quiz -->
1. Apa arti `var balance = 0L; private set` di dalam class?
   - [x] Bisa dibaca di mana saja, hanya bisa diubah di dalam class
   - [ ] Privat untuk dibaca dan ditulis
   - [ ] Konstanta
   > Ini melindungi aturan class.
2. Apa hasil `==` untuk dua objek data class dengan property yang sama?
   - [x] true
   - [ ] false
   - [ ] Error kompilasi
   > === akan false: dua objek.
3. Apa yang membuat `Money(1) + Money(2)` bisa dikompilasi?
   - [x] `operator fun plus` di Money
   - [ ] Tidak ada, selalu bisa
   - [ ] Menjadikan Money data class
   > Operator dipetakan ke fungsi bernama.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Tulis `class Account(val owner: String)` dengan `var balance: Long` yang punya `private set`, `fun deposit(amount: Long)`, dan `fun withdraw(amount: Long): Boolean` (mengembalikan false dan tidak mengubah apa pun jika dana kurang). Baris input pertama adalah pemilik; baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.

```kotlin starter
class Account(val owner: String) {
    // tulis kodemu di sini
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
**Teori.** Dengan `private set`, kode di luar class bisa membaca `balance` tetapi tidak bisa memberinya nilai, jadi satu-satunya cara menurunkannya adalah `withdraw`, yang menolak turun di bawah nol: enkapsulasi. `val owner` di constructor adalah property hanya-baca.

**Praktik.** Mengembalikan `Boolean` dari `withdraw` membuat pemanggil yang memutuskan apa yang dicetak; class-nya tidak pernah mencetak.
<!-- /task -->

<!-- task -->
## Tipe uang

Tulis `data class Money(val amount: Long) : Comparable<Money>` dengan `operator fun plus`, `operator fun times(n: Int)`, `compareTo`, dan `toString()` yang mengembalikan `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris input berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah semua>` dan `max <baris terbesar>`.

```kotlin starter
data class Money(val amount: Long) {
    // tulis kodemu di sini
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
**Teori.** `operator fun plus` dan `times` memberi `Money` operator `+` dan `*`, masing-masing mengembalikan nilai baru. Mengimplementasikan `Comparable<Money>` itulah yang dibutuhkan `max()`. Pemisah ribuan dibangun dengan membalik digit, memotongnya per tiga dengan `chunked(3)`, menggabungkan dengan `.`, lalu membaliknya kembali, yang bekerja apa pun locale server-nya.

**Praktik.** `fold(Money(0)) { sum, m -> sum + m }` menjumlahkan baris dengan `+` yang kamu definisikan.
<!-- /task -->
