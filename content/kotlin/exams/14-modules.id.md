---
title: Ujian: Package, visibilitas, dan Gradle
---

<!-- quiz -->
1. Di mana fungsi tingkat atas yang `private` terlihat?
   - [x] Hanya di file-nya
   - [ ] Di package-nya
   - [ ] Di mana saja
   > internal berarti seluruh modul.
2. Apa yang dibuat deklarasi `object`?
   - [x] Satu instance, bisa dipakai lewat namanya
   - [ ] Class yang dibuat dengan new
   - [ ] Interface
   > Cocok untuk mengelompokkan fungsi bantu.
3. File mana yang mendeklarasikan dependensi proyek Gradle?
   - [x] build.gradle.kts
   - [ ] settings.json
   - [ ] Main.kt
   > Pustaka berasal dari Maven Central.
<!-- /quiz -->

<!-- task -->
## Modul suhu

Tulis `object Temperature` dengan `cToF`, `fToC`, dan `cToK` (semuanya `Double -> Double`) serta `private fun round1` yang dipakai ketiganya untuk membulatkan ke satu desimal (setengah ke atas). Setiap baris input berisi bilangan dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.

```kotlin starter
object Temperature {
    // tulis kodemu di sini
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val (value, conversion) = line.split(" ")
    }
}
```

```kotlin solution
object Temperature {
    fun cToF(c: Double) = round1(c * 9 / 5 + 32)
    fun fToC(f: Double) = round1((f - 32) * 5 / 9)
    fun cToK(c: Double) = round1(c + 273.15)

    private fun round1(x: Double) = Math.round(x * 10) / 10.0
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val (value, conversion) = line.split(" ")
        val x = value.toDouble()
        val result = when (conversion) {
            "C>F" -> Temperature.cToF(x)
            "F>C" -> Temperature.fToC(x)
            "C>K" -> Temperature.cToK(x)
            else -> null
        }
        println(result?.let { "%.1f".format(it) } ?: "unsupported")
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Teori.** `object` mengelompokkan fungsi yang berkaitan di bawah satu nama, mirip sebuah modul, dan `private fun round1` menjauhkan fungsi bantu itu dari permukaan publiknya: pemanggil tidak bisa bergantung padanya. `Math.round(x * 10) / 10.0` membulatkan ke satu desimal dengan setengah ke atas.

**Praktik.** `when … else -> null` ditambah `?.let … ?: "unsupported"` menangani konversi yang tidak dikenal tanpa penanda terpisah.
<!-- /task -->

<!-- task -->
## Class inventaris

Tulis `class Inventory` dengan `private val stock = sortedMapOf<String, Int>()` dan fungsi publik `fun add(item: String, qty: Int)`, `fun take(item: String, qty: Int): Boolean` (false dan tidak berubah jika stok kurang), serta `fun report(): String` (pasangan `item:jumlah` digabung spasi, terurut, item yang nol dibuang, atau `empty`). Baris input berisi `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.

```kotlin starter
class Inventory {
    // tulis kodemu di sini
    fun report(): String = "empty"
}

fun main() {
    val inventory = Inventory()
    for (line in generateSequence(::readlnOrNull)) {
        val (command, item, qty) = line.split(" ")
    }
    println(inventory.report())
}
```

```kotlin solution
class Inventory {
    private val stock = sortedMapOf<String, Int>()

    fun add(item: String, qty: Int) {
        stock[item] = (stock[item] ?: 0) + qty
    }

    fun take(item: String, qty: Int): Boolean {
        val have = stock[item] ?: 0
        if (have < qty) return false
        if (have == qty) stock.remove(item) else stock[item] = have - qty
        return true
    }

    fun report(): String =
        if (stock.isEmpty()) "empty" else stock.entries.joinToString(" ") { "${it.key}:${it.value}" }
}

fun main() {
    val inventory = Inventory()
    for (line in generateSequence(::readlnOrNull)) {
        val (command, item, qty) = line.split(" ")
        if (command == "add") inventory.add(item, qty.toInt())
        else if (!inventory.take(item, qty.toInt())) println("no")
    }
    println(inventory.report())
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Teori.** Map-nya `private`, jadi satu-satunya cara mengubah stok adalah lewat `add` dan `take`, yang menjaga aturan "tidak pernah di bawah nol". Menghapus item ketika mencapai nol berarti `report` tidak pernah menyaring. `sortedMapOf` menjaga key tetap terurut, jadi laporannya otomatis terurut.

**Praktik.** `stock[item] ?: 0` membaca item yang tidak ada sebagai nol tanpa pemeriksaan terpisah.
<!-- /task -->
