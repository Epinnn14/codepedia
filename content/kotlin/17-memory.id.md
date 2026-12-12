---
title: Memori, referensi, dan penyalinan
level: advanced
minutes: 30
summary: Referensi dan heap JVM, == dibanding ===, koleksi hanya-baca dibanding immutable, copy untuk data class sebagai salinan dangkal, salinan defensif, garbage collector, dan AutoCloseable dengan use.
---

## Referensi

Objek tinggal di heap JVM dan variabel memegang **referensi** ke objek itu. Memberikan nilai (`val b = a`) menyalin referensinya, jadi mengubah objek yang bisa diubah lewat `b` terlihat lewat `a`. `==` membandingkan nilai (lewat `equals`) dan `===` memeriksa apakah dua referensi menunjuk ke objek yang sama. Bilangan dan primitif lain berperilaku seperti nilai: memberikannya berarti menyalin bilangannya.

<!-- diagram: names-objects -->

```kotlin run
fun addSong(list: MutableList<String>) { list.add("Kopi Dangdut") } // the caller sees this

fun main() {
    val a = mutableListOf(1, 2, 3)
    val b = a
    b.add(4)
    println("$a ${a === b}")
    val c = a.toMutableList() // a new list with the same elements
    c.add(5)
    println("$a $c ${a == c} ${a === c}")

    val songs = mutableListOf("Bengawan Solo")
    addSong(songs)
    println(songs)

    val readOnly: List<Int> = a
    a.add(99)
    println(readOnly) // read-only view, not an immutable copy
}
```
```output
[1, 2, 3, 4] true
[1, 2, 3, 4] [1, 2, 3, 4, 5] false false
[Bengawan Solo, Kopi Dangdut]
[1, 2, 3, 4, 99]
```

`List<Int>` adalah **tampilan hanya-baca**: kamu tidak bisa mengubah list lewat tampilan itu, tetapi pihak yang memegang `MutableList` tetap bisa. Ketika sebuah class tidak boleh terpengaruh perubahan berikutnya, simpan salinannya (`toList()`).

## Salinan dangkal

`copy()` pada data class membuat objek baru dengan nilai property yang sama, dengan opsi mengubah sebagian: `order.copy(qty = 5)`. Itu salinan **dangkal**: property yang merujuk ke list yang bisa diubah tetap merujuk ke list yang sama. Jaga data class tetap immutable (`val` dan koleksi hanya-baca) maka menyalin selalu aman.

<!-- diagram: shallow-copy -->

```kotlin run
data class Playlist(val name: String, val songs: MutableList<String>)
data class SafePlaylist(val name: String, val songs: List<String>)

fun main() {
    val mine = Playlist("road trip", mutableListOf("Bengawan Solo"))
    val copy = mine.copy(name = "copy")
    copy.songs.add("Kopi Dangdut")
    println("${mine.songs} ${mine.songs === copy.songs}")

    val deep = mine.copy(songs = mine.songs.toMutableList())
    deep.songs.add("Rayuan Pulau Kelapa")
    println("${mine.songs.size} ${deep.songs.size}")

    val safe = SafePlaylist("safe", listOf("A"))
    val more = safe.copy(songs = safe.songs + "B")
    println("$safe $more")
}
```
```output
[Bengawan Solo, Kopi Dangdut] true
2 3
SafePlaylist(name=safe, songs=[A]) SafePlaylist(name=safe, songs=[A, B])
```

## Garbage collection dan sumber daya

**Garbage collector** milik JVM membebaskan objek yang sudah tidak bisa dijangkau; kamu tidak pernah membebaskan memori secara manual, tetapi kamu bisa membuat objek tetap hidup tanpa sengaja, misalnya di cache statis yang hanya terus membesar. Sumber daya lain (file, socket, koneksi database) bukan memori, jadi class-nya mengimplementasikan `AutoCloseable` dan sebaiknya segera ditutup dengan `use { }`.

```kotlin run
class Connection(private val name: String) : AutoCloseable {
    init { println("open $name") }
    fun query(sql: String) = "result of $sql"
    override fun close() = println("close $name")
}

object Cache {
    private val entries = HashMap<Int, String>()
    fun remember(key: Int) = entries.getOrPut(key) { "value for $key".repeat(100) }
    val size get() = entries.size
    fun clear() = entries.clear()
}

fun main() {
    val result = Connection("db").use { it.query("select 1") }
    println(result)

    repeat(1_000) { Cache.remember(it) }
    println(Cache.size)
    Cache.clear() // without this, every value stays reachable forever
    println(Cache.size)
    println(Runtime.getRuntime().totalMemory() > 0)
}
```
```output
open db
close db
result of select 1
1000
0
true
```

<!-- quiz -->
1. Setelah `val b = a` dengan a sebuah MutableList, apa yang diubah `b.add(1)`?
   - [x] Satu list yang dirujuk kedua nama
   - [ ] Hanya b
   - [ ] Tidak ada
   > toMutableList() membuat salinan.
2. Apakah `List<T>` dijamin tidak pernah berubah?
   - [x] Tidak, itu tampilan hanya-baca; pemilik MutableList masih bisa mengubahnya
   - [ ] Ya
   - [ ] Hanya untuk bilangan
   > Simpan salinan toList() ketika itu penting.
3. Apa yang disalin `copy()` pada data class untuk property MutableList?
   - [x] Referensinya, jadi keduanya berbagi list
   - [ ] Salinan dalam dari list
   - [ ] Tidak ada
   > Pakai property hanya-baca agar tetap aman.
4. Untuk apa `use { }`?
   - [x] Menutup sumber daya AutoCloseable di akhir blok
   - [ ] Membebaskan memori
   - [ ] Mengimpor package
   > Garbage collector menangani memori.
<!-- /quiz -->
