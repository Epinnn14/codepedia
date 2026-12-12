---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Apakah compiler Kotlin memaksamu menangkap exception?
   - [x] Tidak, semua exception bersifat unchecked
   - [ ] Ya, seperti Java
   - [ ] Hanya IOException
   > Pilih di mana menanganinya.
2. Apa yang dilempar `check(stack.isNotEmpty())` ketika stack kosong?
   - [x] IllegalStateException
   - [ ] IllegalArgumentException
   - [ ] Tidak ada
   > require melempar IllegalArgumentException.
3. Berapa `runCatching { "x".toInt() }.getOrNull()`?
   - [x] null
   - [ ] 0
   - [ ] Exception
   > Kegagalannya ditangkap di dalam Result.
<!-- /quiz -->

<!-- task -->
## Validator konfigurasi

Setiap baris berisi `key=value`. Tulis `fun parseLine(line: String): Pair<String, Int>` yang melempar `ConfigException` buatan sendiri dengan pesan `missing '='`, `empty key`, atau `bad number` (nilainya harus bilangan bulat dari 0 sampai 65535). Pangkas spasi di sekitar key dan value. Tangkap exception-nya per baris lalu cetak `<key> = <value>` atau `line <n>: <pesan>`.

```kotlin starter
class ConfigException(message: String) : Exception(message)

fun parseLine(line: String): Pair<String, Int> {
    // tulis kodemu di sini
    return "" to 0
}

fun main() {
    for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
    }
}
```

```kotlin solution
class ConfigException(message: String) : Exception(message)

fun parseLine(line: String): Pair<String, Int> {
    if ('=' !in line) throw ConfigException("missing '='")
    val key = line.substringBefore('=').trim()
    val value = line.substringAfter('=').trim()
    if (key.isEmpty()) throw ConfigException("empty key")
    val number = value.toIntOrNull()?.takeIf { it in 0..65_535 } ?: throw ConfigException("bad number")
    return key to number
}

fun main() {
    for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
        try {
            val (key, value) = parseLine(line)
            println("$key = $value")
        } catch (e: ConfigException) {
            println("line ${i + 1}: ${e.message}")
        }
    }
}
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Teori.** Class exception buatan sendiri membuat pemanggil bisa menangkap tepat error yang dilaporkan parser ini, sementara exception lain, yang berarti bug, tetap muncul. `throw` adalah ekspresi, jadi `?: throw …` mengubah "bukan bilangan yang valid" menjadi exception dalam satu baris; `takeIf` mengembalikan `null` ketika pemeriksaan rentangnya gagal. `substringBefore`/`substringAfter` memecah di `=` pertama.

**Praktik.** `try` berada di dalam loop, jadi satu baris yang buruk tidak menghentikan sisanya.
<!-- /task -->

<!-- task -->
## Rantai pembagian aman

Setiap baris berisi bilangan awal diikuti para pembagi (bilangan bulat). Bagi bilangan awal dengan setiap pembagi secara berurutan memakai pembagian bilangan bulat. Tulis `fun chain(words: List<String>): Long` yang mengubah setiap kata dengan `toLong()` lebih dulu (melempar `NumberFormatException` untuk kata yang buruk) dan membiarkan pembagi nol melempar `ArithmeticException`. Cetak hasilnya, `invalid`, atau `undefined`.

```kotlin starter
fun chain(words: List<String>): Long {
    // tulis kodemu di sini
    return 0
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val words = line.trim().split(" ")
    }
}
```

```kotlin solution
fun chain(words: List<String>): Long {
    val nums = words.map { it.toLong() }
    return nums.drop(1).fold(nums.first()) { value, d -> value / d }
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val words = line.trim().split(" ")
        val result = try {
            chain(words).toString()
        } catch (e: NumberFormatException) {
            "invalid"
        } catch (e: ArithmeticException) {
            "undefined"
        }
        println(result)
    }
}
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Teori.** `toLong()` melempar `NumberFormatException` untuk teks yang bukan bilangan, dan membagi `Long` dengan nol melempar `ArithmeticException`; blok `catch` terpisah menangani masing-masing. Mengubah setiap kata dengan `map` sebelum membagi berarti kata yang buruk tetap dilaporkan walaupun ada nol lebih dulu. Karena `try` adalah ekspresi, nilainya langsung diberikan.

**Praktik.** `fold` dimulai dari bilangan pertama dan membagi dengan setiap bilangan sisanya.
<!-- /task -->
