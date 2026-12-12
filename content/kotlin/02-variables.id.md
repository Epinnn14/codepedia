---
title: Variabel dan tipe
level: beginner
minutes: 20
summary: val dan var, inferensi tipe, Int, Long, Double, Boolean, Char, dan String, tipe nullable, const val, mengubah dengan toInt dan toIntOrNull, dan luapan.
---

## val dan var

`val` mendeklarasikan variabel hanya-baca dan `var` variabel yang bisa diberi nilai baru; utamakan `val` dan pakai `var` hanya ketika nilainya memang berubah. Tipenya biasanya **disimpulkan** dari nilai, tetapi bisa ditulis: `val count: Int = 3`. Tipe dasar adalah `Int` (32-bit), `Long` (64-bit, ditulis `3L`), `Double`, `Float`, `Boolean`, `Char`, dan `String`. Garis bawah membuat bilangan besar mudah dibaca: `1_250_000`.

```kotlin run
fun main() {
    val name = "Sari"
    var count = 3
    count += 1
    val price = 12_500.50
    val big = 8_100_000_000L
    val initial = 'S'
    val active = true
    println("$name $count $price $big $initial $active")
    println("${count::class.simpleName} ${price::class.simpleName} ${big::class.simpleName}")
    println(Int.MAX_VALUE + 1)
    println(Int.MAX_VALUE.toLong() + 1)
}
```
```output
Sari 4 12500.5 8100000000 S true
Int Double Long
-2147483648
2147483648
```

`Int.MAX_VALUE + 1` diam-diam berputar ke `Int` terkecil. Pakai `Long` ketika nilainya bisa melewati sekitar 2,1 miliar, seperti uang dalam rupiah yang dikalikan jumlah barang.

## Null safety

Tipe biasa tidak bisa menyimpan `null`: `val name: String = null` tidak bisa dikompilasi. Menambahkan `?` membuatnya **nullable**: `String?`. Compiler lalu memaksamu menangani `null` sebelum memakai nilainya: `?.` memanggil method hanya jika nilainya bukan `null`, `?:` (operator Elvis) memberi nilai bawaan, dan pemeriksaan seperti `if (x != null)` membuat `x` bukan-null di dalam bloknya (**smart cast**).

```kotlin run
fun main() {
    val nickname: String? = null
    val city: String? = "Bandung"
    println(nickname?.length)
    println(nickname?.length ?: 0)
    println(city?.uppercase())
    if (city != null) {
        println(city.length) // smart cast: city is String here
    }
    val forced = city!!.length // !! throws if it is null
    println(forced)
    println(nickname!!.length)
}
```
```output
null
0
BANDUNG
7
7
Exception in thread "main" java.lang.NullPointerException
    at main (Main.kt:12)
```

`!!` berarti "aku yakin ini bukan null" dan melempar `NullPointerException` ketika kamu salah, seperti yang ditunjukkan baris terakhir. Utamakan `?.`, `?:`, dan pemeriksaan.

## Konstanta dan konversi

`const val` mendeklarasikan konstanta waktu kompilasi di tingkat atas atau di dalam object; menurut konvensi ditulis dengan `UPPER_SNAKE_CASE`. Kotlin tidak pernah mengubah bilangan secara implisit: `Int` bukan `Long` dan bukan `Double`, jadi kamu mengubahnya dengan `toLong()`, `toDouble()`, dan kawan-kawannya. Teks menjadi bilangan dengan `toInt()` (melempar exception untuk input buruk) atau `toIntOrNull()` (mengembalikan `null`).

```kotlin run
const val TAX_RATE = 0.11
const val SHOP = "Warung Sari"

fun main() {
    val subtotal = 40_000
    println("$SHOP: tax ${subtotal * TAX_RATE}")
    val qty: Int = 3
    val total: Long = qty.toLong() * 3_000_000_000L
    println(total)
    println("42".toInt() + 1)
    println("4x".toIntOrNull())
    println("3.5".toDouble() * 2)
    println(7.9.toInt())
    println(7 / 2)
    println(7 / 2.0)
    println("12abc".toInt())
}
```
```output
Warung Sari: tax 4400.0
9000000000
43
null
7.0
7
3
3.5
Exception in thread "main" java.lang.NumberFormatException: For input string: "12abc"
```

<!-- quiz -->
1. Kata kunci mana yang mendeklarasikan variabel yang bisa diberi nilai baru?
   - [x] var
   - [ ] val
   - [ ] const
   > Utamakan val ketika nilainya tidak berubah.
2. Apa hasil `val n: String? = null; n?.length ?: 0`?
   - [x] 0
   - [ ] null
   - [ ] NullPointerException
   > ?. memberi null, ?: menggantinya.
3. Berapa `"4x".toIntOrNull()`?
   - [x] null
   - [ ] 4
   - [ ] Exception
   > toInt() akan melempar NumberFormatException.
4. Apa yang terjadi pada `Int.MAX_VALUE + 1`?
   - [x] Ia berputar menjadi bilangan negatif
   - [ ] Ia menjadi Long
   - [ ] Ia melempar exception
   > Pakai Long untuk nilai besar.
<!-- /quiz -->
