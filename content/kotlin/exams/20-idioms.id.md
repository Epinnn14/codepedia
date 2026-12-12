---
title: Ujian: Idiom dan gaya
---

<!-- quiz -->
1. Mana yang sebaiknya menjadi bawaan untuk variabel dan koleksi?
   - [x] val dan koleksi hanya-baca
   - [ ] var dan koleksi yang bisa diubah
   - [ ] lateinit var
   > Mutabilitas di tempat state memang berubah.
2. Bagaimana "mengubah" satu field dari nilai data class?
   - [x] `value.copy(field = x)`
   - [ ] Memberi nilai ke val
   - [ ] Memakai setter
   > copy mengembalikan objek baru.
3. Apa yang menggantikan overload untuk parameter opsional di Kotlin?
   - [x] Argumen bawaan dan bernama
   - [ ] Hanya builder
   - [ ] vararg
   > Pemanggil menyebut nama yang mereka ubah.
<!-- /quiz -->

<!-- task -->
## Refaktor ke idiom

Starter-nya berjalan tetapi ditulis seperti Java 1.4 (loop indeks, bilangan ajaib sebagai penanda maksimum, penggabungan string). Tulis ulang `fun summary(nums: List<Long>): String` dengan fungsi koleksi dan template. Ia mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berisi `-` jika kosong. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat, lalu cetak ringkasannya.

```kotlin starter
fun summary(nums: List<Long>): String {
    // tulis kodemu di sini
    var sum = 0L
    var max = -999_999_999_999L
    var evens = 0
    for (i in 0 until nums.size) {
        sum = sum + nums[i]
        if (nums[i] > max) max = nums[i]
        if (nums[i] % 2 == 0L) evens = evens + 1
    }
    val maxText = if (max == -999_999_999_999L) "-" else max.toString()
    return "count=" + nums.size + " sum=" + sum + " max=" + maxText + " evens=" + evens
}

fun main() {
    val nums = mutableListOf<Long>()
    for (line in generateSequence(::readlnOrNull)) {
        val value = line.trim().toLongOrNull()
        if (value != null) nums.add(value)
    }
    println(summary(nums))
}
```

```kotlin solution
fun summary(nums: List<Long>): String =
    "count=${nums.size} sum=${nums.sum()} max=${nums.maxOrNull() ?: "-"} evens=${nums.count { it % 2 == 0L }}"

fun main() {
    val nums = generateSequence(::readlnOrNull).mapNotNull { it.trim().toLongOrNull() }.toList()
    println(summary(nums))
}
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Teori.** Penanda `-999_999_999_999` adalah bug yang tinggal menunggu waktu: list yang benar-benar berisi bilangan itu akan mencetak `-`. `maxOrNull()` mengembalikan `null` untuk list kosong dan `?: "-"` menyatakan kondisi sebenarnya. `sum()`, `count { }`, dan `mapNotNull` (map lalu buang `null`) masing-masing menamai apa yang dilakukan loop lama secara manual.

**Praktik.** Satu template menggantikan rantai `+` dan menjaga format output di satu tempat.
<!-- /task -->

<!-- task -->
## Pesanan dengan nilai bawaan

Definisikan `data class Order(val item: String = "unknown", val qty: Int = 1, val express: Boolean = false, val note: String? = null)` dengan `toString()` yang mengembalikan `<qty>x <item>`, diikuti ` (express)` jika express bernilai true, lalu ` - <note>` jika ada catatan. Setiap baris input berisi pasangan `key=value` dipisah spasi (`item`, `qty`, `express`, `note`); mulai dari `Order()` lalu terapkan setiap pasangan yang valid dengan `copy`. Key yang tidak dikenal dan nilai yang buruk (`qty` harus bilangan bulat, `express` harus `true` atau `false`) diabaikan.

```kotlin starter
data class Order(val item: String = "unknown") {
    // tulis kodemu di sini
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        var order = Order()
        println(order)
    }
}
```

```kotlin solution
data class Order(val item: String = "unknown", val qty: Int = 1, val express: Boolean = false, val note: String? = null) {
    override fun toString() = buildString {
        append("${qty}x $item")
        if (express) append(" (express)")
        note?.let { append(" - $it") }
    }
}

fun Order.apply(key: String, value: String): Order = when (key) {
    "item" -> copy(item = value)
    "note" -> copy(note = value)
    "qty" -> value.toIntOrNull()?.let { copy(qty = it) } ?: this
    "express" -> value.toBooleanStrictOrNull()?.let { copy(express = it) } ?: this
    else -> this
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val order = line.split(" ").filter { '=' in it }.fold(Order()) { o, pair ->
            o.apply(pair.substringBefore('='), pair.substringAfter('='))
        }
        println(order)
    }
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Teori.** Nilai bawaan parameter menaruh semua nilai bawaan di satu tempat, dan `copy(field = …)` "mengubah" data class yang immutable dengan membangun yang baru. `toIntOrNull()` dan `toBooleanStrictOrNull()` mengembalikan `null` untuk nilai yang buruk, jadi `?.let { copy(…) } ?: this` membiarkan pesanannya tidak berubah dalam kasus itu. `fold` meneruskan pesanan melewati setiap pasangan.

**Praktik.** Extension function (`Order.apply`) menaruh aturan parsing di samping tipenya tanpa mengubah class-nya.
<!-- /task -->
