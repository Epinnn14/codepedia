---
title: Error dan exception
level: intermediate
minutes: 25
summary: try, catch, dan finally sebagai ekspresi, throw, require dan check, class exception buatan sendiri, runCatching dan Result, serta nilai kembalian nullable alih-alih exception.
---

## try, catch, finally

Kode yang mungkin gagal ditaruh di `try`; `catch (e: SomeException)` yang cocok menanganinya dan `finally` selalu berjalan. Di Kotlin `try` adalah **ekspresi**, jadi nilainya bisa diberikan ke variabel. Semua exception bersifat *unchecked*: compiler tidak memaksamu menangkap apa pun, jadi putuskan dengan sengaja di mana error ditangani. Yang umum adalah `ArithmeticException`, `NumberFormatException`, `IllegalArgumentException`, `IllegalStateException`, dan `NoSuchElementException`.

<!-- diagram: exception-flow -->

```kotlin run
fun perItem(total: Int, count: Int) = total / count

fun main() {
    for ((total, count) in listOf(100_000 to 4, 5_000 to 0)) {
        try {
            val share = perItem(total, count)
            println("share: $share")
        } catch (e: ArithmeticException) {
            println("cannot split: ${e.message}")
        } finally {
            println("checked $total/$count")
        }
    }
    val age = try { "abc".toInt() } catch (e: NumberFormatException) { -1 }
    println(age)
}
```
```output
share: 25000
checked 100000/4
cannot split: / by zero
checked 5000/0
-1
```

## Melempar dan prasyarat

`throw SomeException("pesan")` menghentikan fungsi dan membongkar call stack sampai ada `catch` yang cocok. `require(kondisi) { "pesan" }` memeriksa argumen (melempar `IllegalArgumentException`) dan `check(kondisi)` memeriksa state (melempar `IllegalStateException`); `error("pesan")` langsung melempar. Definisikan exception sendiri dengan mewarisi `Exception` atau class yang lebih spesifik, agar pemanggil bisa menangkap tepat milikmu.

```kotlin run
class InsufficientFunds(val balance: Long, val wanted: Long) :
    Exception("insufficient funds: balance $balance, wanted $wanted")

fun withdraw(balance: Long, amount: Long): Long {
    require(amount > 0) { "amount must be positive, got $amount" }
    if (amount > balance) throw InsufficientFunds(balance, amount)
    return balance - amount
}

fun main() {
    for (amount in listOf(30L, 80L, -5L)) {
        try {
            val left = withdraw(50, amount)
            println("left $left")
        } catch (e: InsufficientFunds) {
            println("${e.message} (short by ${e.wanted - e.balance})")
        } catch (e: IllegalArgumentException) {
            println("bad input: ${e.message}")
        }
    }
}
```
```output
left 20
insufficient funds: balance 50, wanted 80 (short by 30)
bad input: amount must be positive, got -5
```

## Result dan nilai kembalian nullable

Untuk kegagalan yang memang hasil yang diharapkan, kode Kotlin sering menghindari exception sama sekali: mengembalikan `null` (`toIntOrNull`, `firstOrNull`), tipe hasil sealed (pelajaran 12), atau `Result`. `runCatching { … }` menjalankan sebuah blok dan menangkap nilainya atau exception-nya, dengan `getOrNull`, `getOrElse`, `onSuccess`, `onFailure`, dan `map` untuk mengolahnya. Simpan `cause` ketika kamu membungkus exception agar yang asli tidak hilang.

```kotlin run
class ConfigError(message: String, cause: Throwable? = null) : Exception(message, cause)

fun parsePort(text: String): Int =
    try {
        text.trim().toInt().also { check(it in 1..65_535) { "port out of range: $it" } }
    } catch (e: NumberFormatException) {
        throw ConfigError("not a number: \"$text\"", e)
    }

fun main() {
    for (text in listOf("8080", "x80", "70000")) {
        val result = runCatching { parsePort(text) }
        result
            .onSuccess { println("port $it") }
            .onFailure { println("${it::class.simpleName}: ${it.message}${it.cause?.let { c -> " (cause ${c::class.simpleName})" } ?: ""}") }
    }
    println(runCatching { parsePort("x") }.getOrElse { 80 })
}
```
```output
port 8080
ConfigError: not a number: "x80" (cause NumberFormatException)
IllegalStateException: port out of range: 70000
80
```

<!-- quiz -->
1. Apakah Kotlin memaksamu menangkap exception yang mungkin dilempar sebuah fungsi?
   - [x] Tidak, semua exception bersifat unchecked
   - [ ] Ya, seperti checked exception di Java
   - [ ] Hanya untuk IO
   > Putuskan dengan sengaja di mana menanganinya.
2. Apa yang dilempar `require(amount > 0)` ketika amount bernilai 0?
   - [x] IllegalArgumentException
   - [ ] IllegalStateException
   - [ ] Tidak ada
   > check() melempar IllegalStateException.
3. Berapa `val x = try { "a".toInt() } catch (e: NumberFormatException) { 0 }`?
   - [x] 0
   - [ ] Exception
   - [ ] null
   > try adalah ekspresi.
4. Apa yang dikembalikan `runCatching { … }`?
   - [x] Result yang berisi nilai atau exception
   - [ ] Nilainya atau null
   - [ ] Tidak ada, ia melempar ulang
   > getOrNull() memberi nilainya atau null.
<!-- /quiz -->
