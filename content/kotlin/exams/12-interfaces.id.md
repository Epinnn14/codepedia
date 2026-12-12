---
title: Ujian: Interface, sealed type, dan generik
---

<!-- quiz -->
1. Bisakah interface menyediakan badan method?
   - [x] Ya, sebagai implementasi bawaan
   - [ ] Tidak
   - [ ] Hanya untuk class abstrak
   > Class yang mengimplementasikan boleh meng-override-nya.
2. Apa yang diizinkan `fun <T : Comparable<T>> largest(items: List<T>)` di dalamnya?
   - [x] Membandingkan item dengan < dan >
   - [ ] Menjumlahkan item dengan +
   - [ ] Tidak ada tambahan
   > Batas atas menjanjikan compareTo.
3. Bagaimana string Kotlin "Ada" dan "ada" dibandingkan?
   - [x] Berdasarkan kode karakter, jadi "ada" lebih besar
   - [ ] Sama
   - [ ] Berdasarkan panjang
   > compareTo(other, ignoreCase = true) mengabaikan huruf besar/kecil.
<!-- /quiz -->

<!-- task -->
## Barang berharga

Tulis `interface Priced` dengan `val price: Long`, `val label: String`, dan `fun line() = "<label>: <harga>"` bawaan. Implementasikan di `class Food(name, cost)` (label adalah namanya) dan `class Ticket(event, seats, each)` (label `<acara> x<kursi>`, harga kursi × harga satuan). Baris input berisi `food NAMA HARGA` atau `ticket ACARA KURSI SATUAN`. Simpan di `List<Priced>`, cetak setiap `line()`, lalu `total <jumlah>`.

```kotlin starter
interface Priced {
    // tulis kodemu di sini
}

fun main() {
    val items = mutableListOf<Priced>()
    for (line in generateSequence(::readlnOrNull)) {
        val p = line.split(" ")
    }
}
```

```kotlin solution
interface Priced {
    val price: Long
    val label: String
    fun line() = "$label: $price"
}

class Food(name: String, cost: Long) : Priced {
    override val label = name
    override val price = cost
}

class Ticket(private val event: String, private val seats: Int, private val each: Long) : Priced {
    override val label get() = "$event x$seats"
    override val price get() = seats * each
}

fun main() {
    val items = mutableListOf<Priced>()
    for (line in generateSequence(::readlnOrNull)) {
        val p = line.split(" ")
        items += if (p[0] == "food") Food(p[1], p[2].toLong()) else Ticket(p[1], p[2].toInt(), p[3].toLong())
    }
    items.forEach { println(it.line()) }
    println("total ${items.sumOf { it.price }}")
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Teori.** Interface itu mendeklarasikan dua property abstrak dan `line()` bawaan yang hanya ditulis dengan keduanya. `Food` menyimpan nilainya, sedangkan `Ticket` menghitungnya dengan getter, tetapi kode yang memegang `List<Priced>` memperlakukan keduanya sama. Jenis barang baru tidak butuh perubahan pada `line()` atau total.

**Praktik.** `override val price get() = …` menghitung nilainya setiap kali dibaca, jadi tetap konsisten dengan `seats` dan `each`.
<!-- /task -->

<!-- task -->
## Terbesar generik

Tulis `fun <T : Comparable<T>> largest(items: List<T>): T?` yang mengembalikan elemen terbesar (yang pertama jika seri) atau `null` untuk list kosong, tanpa memakai `max`. Input terdiri dari tiga baris: bilangan bulat, lalu bilangan desimal, lalu kata (setiap baris boleh kosong). Cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.

```kotlin starter
fun <T : Comparable<T>> largest(items: List<T>): T? {
    // tulis kodemu di sini
    return null
}

fun words() = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }

fun main() {
    val ints = words().map { it.toInt() }
    val doubles = words().map { it.toDouble() }
    val texts = words()
}
```

```kotlin solution
fun <T : Comparable<T>> largest(items: List<T>): T? {
    var best: T? = null
    for (item in items) {
        if (best == null || item > best) best = item
    }
    return best
}

fun words() = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }

fun main() {
    val ints = words().map { it.toInt() }
    val doubles = words().map { it.toDouble() }
    val texts = words()
    for (best in listOf(largest(ints), largest(doubles), largest(texts))) {
        println("largest: ${best ?: "none"}")
    }
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Teori.** Batas atas `T : Comparable<T>` itulah yang mengizinkan `item > best` di dalam fungsi generik; `Int`, `Double`, dan `String` semuanya memenuhi syarat. String dibandingkan berdasarkan kode karakter, jadi `ada` lebih besar daripada `Ada`. Mengganti hanya ketika benar-benar lebih besar mempertahankan elemen pertama jika seri, dan tipe kembalian nullable mencakup list kosong.

**Praktik.** `best ?: "none"` mencetak nilai cadangan hanya untuk `null`.
<!-- /task -->
