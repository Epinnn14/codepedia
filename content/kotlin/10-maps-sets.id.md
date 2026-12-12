---
title: Map dan set
level: intermediate
minutes: 25
summary: Map hanya-baca dan yang bisa diubah, membaca dengan get, getValue, dan getOrDefault, iterasi entri, menghitung dengan groupingBy dan eachCount, groupBy, map terurut, dan set dengan intersect, union, dan subtract.
---

## Map

`mapOf("a" to 1)` membuat `Map` hanya-baca dan `mutableMapOf()` yang bisa diubah; keduanya menjaga urutan penyisipan. `map[key]` mengembalikan nilainya atau `null`, jadi tipe hasilnya nullable; `getValue` melempar exception untuk key yang tidak ada dan `getOrDefault` memberi nilai cadangan. `map[key] = value` menambah atau mengganti di map yang bisa diubah, `remove` menghapus, dan `for ((k, v) in map)` beriterasi atas entrinya.

<!-- diagram: hash-buckets -->

```kotlin run
fun main() {
    val ages = mutableMapOf("Sari" to 21, "Budi" to 25)
    ages["Cici"] = 19
    ages["Sari"] = ages.getValue("Sari") + 1
    ages.merge("Budi", 1, Int::plus)
    println("${ages["Dedi"]} ${ages.getOrDefault("Dedi", -1)} ${"Budi" in ages} ${ages.size}")
    for ((name, age) in ages) println("$name is $age")
    println("${ages.keys} ${ages.values.sum()} ${ages.minBy { it.value }.key}")
    println(ages.toSortedMap())
    println(ages.getValue("Dedi"))
}
```
```output
null -1 true 3
Sari is 22
Budi is 26
Cici is 19
[Sari, Budi, Cici] 67 Cici
{Budi=26, Cici=19, Sari=22}
Exception in thread "main" java.util.NoSuchElementException: Key Dedi is missing in the map.
    at main (Main.kt:10)
```

`merge(key, value, Int::plus)` menambah ke nilai yang sudah ada atau menyisipkannya, praktis untuk total. `toSortedMap()` memberi map yang terurut menurut key.

## Menghitung dan mengelompokkan

`groupingBy { key }.eachCount()` menghitung elemen berdasarkan sebuah key dalam satu panggilan, dan `groupBy` mengumpulkannya ke dalam list. Untuk menghitung secara manual, `counts[w] = (counts[w] ?: 0) + 1` atau `getOrPut` bekerja pada `MutableMap`. Map juga punya `filter`, `mapValues`, `maxBy`, dan `entries.sortedBy`.

```kotlin run
fun main() {
    val words = "the cat and the hat the end".split(" ")
    val counts = words.groupingBy { it }.eachCount()
    println(counts)
    println(counts.entries.sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key }).take(2))

    val manual = mutableMapOf<String, Int>()
    for (w in words) manual[w] = (manual[w] ?: 0) + 1
    println(manual == counts)

    val orders = listOf("ana" to "paid", "budi" to "cancelled", "cici" to "paid")
    val byStatus = orders.groupBy({ it.second }, { it.first })
    println(byStatus)
    println(mapOf("a" to 1, "b" to 2, "c" to 3).filter { it.value % 2 == 1 }.mapValues { it.value * 10 })
}
```
```output
{the=3, cat=1, and=1, hat=1, end=1}
[the=3, and=1]
true
{paid=[ana, cici], cancelled=[budi]}
{a=10, c=30}
```

## Set

`setOf` dan `mutableSetOf` menyimpan elemen unik dan menjaga urutan penyisipan; `add` mengembalikan `false` untuk duplikat. `intersect`, `union`, dan `subtract` (juga ditulis `-`) mengembalikan set baru. `toSet()` membuang duplikat dari list, dan `sorted()` mengubah set menjadi list terurut.

```kotlin run
fun main() {
    val seen = mutableSetOf<String>()
    for (name in listOf("ana", "budi", "ana", "cici", "budi")) {
        if (!seen.add(name)) println("repeat: $name")
    }
    println(seen)

    val a = setOf("ana", "budi", "cici")
    val b = setOf("cici", "dedi", "ana")
    println("${(a intersect b).sorted()} ${a - b} ${(a union b).sorted()} ${listOf(3, 1, 3, 2).toSet()}")
    println("${"ana" in a} ${a.containsAll(listOf("ana", "cici"))}")
}
```
```output
repeat: ana
repeat: budi
[ana, budi, cici]
[ana, cici] [budi] [ana, budi, cici, dedi] [3, 1, 2]
true true
```

<!-- quiz -->
1. Apa tipe `map["k"]` untuk `Map<String, Int>`?
   - [x] Int?
   - [ ] Int
   - [ ] Any
   > getValue("k") mengembalikan Int tetapi melempar jika tidak ada.
2. Apa yang dikembalikan `listOf("a", "b", "a").groupingBy { it }.eachCount()`?
   - [x] {a=2, b=1}
   - [ ] [a, b]
   - [ ] 3
   > groupBy akan memberi list alih-alih hitungan.
3. Apa yang dikembalikan `mutableSetOf(1).add(1)`?
   - [x] false
   - [ ] true
   - [ ] Exception
   > Elemennya sudah ada.
4. Mana yang menjaga key tetap terurut?
   - [x] toSortedMap()
   - [ ] mutableMapOf()
   - [ ] setOf()
   > mapOf menjaga urutan penyisipan.
<!-- /quiz -->
