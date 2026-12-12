---
title: Percabangan
level: beginner
minutes: 20
summary: if dan else sebagai ekspresi, when dengan nilai, range, tipe, dan kondisi, smart cast dengan is, when yang lengkap atas enum dan sealed type, dan return lebih awal.
---

## if sebagai ekspresi

`if (kondisi) … else if … else …` memilih sebuah cabang, dan karena ia adalah **ekspresi**, hasilnya bisa langsung diberikan ke variabel atau dikembalikan. Kondisi harus `Boolean`: `Int` atau `String` tidak pernah dianggap true atau false. Return lebih awal dari fungsi menjaga jalur utamanya tetap datar.

```kotlin run
import kotlin.math.ceil

fun shippingFee(kg: Double, abroad: Boolean): Int {
    if (kg <= 0) return 0
    if (abroad) return 50_000 + ceil(kg).toInt() * 80_000
    return if (kg <= 1) 9_000 else 9_000 + ceil(kg - 1).toInt() * 4_000
}

fun main() {
    println("${shippingFee(0.5, false)} ${shippingFee(2.3, false)} ${shippingFee(9.5, true)}")
    val stock = 0
    val label = if (stock > 0) "in stock" else "sold out"
    println(label)
}
```
```output
9000 17000 850000
sold out
```

## when

`when` menggantikan `switch` dan rantai `if` yang panjang. Dengan argumen, ia membandingkan nilainya dengan setiap cabang: konstanta, beberapa nilai yang dipisah koma, range dengan `in`, dan tipe dengan `is`. Tanpa argumen setiap cabang adalah kondisi. `when` juga ekspresi; ketika hasilnya dipakai, cabang `else` wajib ada kecuali compiler bisa membuktikan semua kasus sudah tercakup.

```kotlin run
fun grade(score: Int): String = when (score) {
    in 85..100 -> "A"
    in 70..84 -> "B"
    in 55..69 -> "C"
    in 0..54 -> "D"
    else -> "invalid"
}

fun dayType(day: String) = when (day) {
    "sat", "sun" -> "weekend"
    "mon", "tue", "wed", "thu", "fri" -> "weekday"
    else -> "unknown"
}

fun describe(value: Any?): String = when (value) {
    null -> "nothing"
    is Int -> if (value < 0) "negative int" else "int, next is ${value + 1}"
    is String -> "text of length ${value.length}"
    is List<*> -> "list of ${value.size}"
    else -> "something else"
}

fun main() {
    println(listOf(90, 70, 54, 101).map(::grade))
    println("${dayType("sat")} ${dayType("tue")} ${dayType("holiday")}")
    println(listOf(null, 5, -2, "hi", listOf(1, 2), 2.5).map(::describe))
}
```
```output
[A, B, D, invalid]
weekend weekday unknown
[nothing, int, next is 6, negative int, text of length 2, list of 2, something else]
```

Setelah `is Int ->` compiler tahu bahwa `value` adalah `Int` di cabang itu, jadi `value + 1` bisa dipakai tanpa cast: **smart cast**.

## when yang lengkap

Ketika `when` mencakup `enum` atau tipe `sealed` (pelajaran 12), compiler memeriksa bahwa setiap kasus sudah ditangani, jadi `else` tidak dibutuhkan. Menambahkan kasus baru nanti mengubah setiap `when` yang belum lengkap menjadi error kompilasi, persis yang kamu inginkan.

```kotlin run
enum class Size { SMALL, MEDIUM, LARGE }

fun price(size: Size): Int = when (size) {
    Size.SMALL -> 15_000
    Size.MEDIUM -> 20_000
    Size.LARGE -> 26_000
}

fun main() {
    for (s in Size.entries) println("$s ${price(s)}")
    println(Size.valueOf("LARGE").ordinal)
    val input = "huge"
    val size = Size.entries.find { it.name == input.uppercase() }
    println(size ?: "unknown size $input")
}
```
```output
SMALL 15000
MEDIUM 20000
LARGE 26000
2
unknown size huge
```

<!-- quiz -->
1. Bisakah menulis `if (count) …` ketika count adalah Int?
   - [x] Tidak, kondisinya harus Boolean
   - [ ] Ya, 0 adalah false
   - [ ] Hanya untuk Long
   > Tulis if (count > 0).
2. Apa yang diperiksa `when (x) { in 1..5 -> … }`?
   - [x] Apakah x berada di rentang 1 sampai 5
   - [ ] Apakah x sama dengan range
   - [ ] Tidak ada
   > !in memeriksa kebalikannya.
3. Apa itu smart cast?
   - [x] Setelah pemeriksaan is, nilainya otomatis diperlakukan sebagai tipe itu
   - [ ] Cast yang tidak pernah gagal
   - [ ] Konversi antar bilangan
   > Ia juga bekerja setelah pemeriksaan null.
4. Mengapa `when` atas enum tidak butuh else?
   - [x] Compiler memeriksa bahwa setiap kasus tercakup
   - [ ] else tidak pernah diizinkan
   - [ ] Enum tidak bisa dibandingkan
   > Tipe sealed bekerja dengan cara yang sama.
<!-- /quiz -->
