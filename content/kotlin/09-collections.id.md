---
title: List dan array
level: intermediate
minutes: 25
summary: List hanya-baca dan MutableList, array, indeks dan getOrNull, menambah dan menghapus, slicing dengan subList dan take, mengurutkan dengan sortedBy dan compareBy, map dan filter, serta windowed.
---

## List

`listOf(…)` membuat `List` **hanya-baca**: tidak punya `add` atau `remove`. `mutableListOf(…)` membuat `MutableList` yang bisa berubah. Membaca melewati ujung dengan `list[9]` melempar `IndexOutOfBoundsException`; `getOrNull(9)` mengembalikan `null` dan `getOrElse` nilai bawaan. `Array<T>` dan `IntArray` berukuran tetap dan terutama ada untuk interop dan performa; list adalah pilihan sehari-hari.

<!-- diagram: list-index -->

```kotlin run
fun main() {
    val fruits = mutableListOf("apple", "mango")
    fruits += "salak"
    fruits.add(0, "durian")
    println("${fruits.size}: ${fruits.joinToString()}")
    println("${fruits[0]} ${fruits.last()} ${fruits.getOrNull(9)} ${fruits.first()}")
    fruits.removeAt(0)
    fruits.remove("salak")
    println("$fruits ${"mango" in fruits} ${fruits.indexOf("mango")}")

    val fixed = intArrayOf(3, 1, 2)
    fixed[0] = 9
    println("${fixed.toList()} ${fixed.size}")
    val readOnly: List<Int> = listOf(1, 2)
    println(readOnly + 3)
    println(fruits[9])
}
```
```output
4: durian, apple, mango, salak
durian salak null durian
[apple, mango] true 1
[9, 1, 2] 3
[1, 2, 3]
Exception in thread "main" java.lang.IndexOutOfBoundsException: Index 9 out of bounds for length 2
```

`readOnly + 3` membangun list **baru**; yang asli tidak berubah. `+=` pada `MutableList` menambah di tempat.

## Slicing dan mengurutkan

`subList`, `take`, `drop`, `takeLast`, dan `slice` mengembalikan sebagian list. `sorted()` dan `sortedDescending()` mengembalikan salinan terurut; `sortedBy { key }` mengurutkan berdasarkan key yang dihitung, dan `sortedWith(compareByDescending<T> { … }.thenBy { … })` menggabungkan beberapa key. `sort()` mengurutkan `MutableList` di tempat. `map`, `filter`, `sum`, `maxOrNull`, dan `windowed` mencakup sebagian besar kebutuhan loop.

```kotlin run
fun main() {
    val nums = listOf(10, 20, 30, 40, 50)
    println("${nums.subList(1, 4)} ${nums.take(2)} ${nums.drop(3)} ${nums.takeLast(2)} ${nums.slice(listOf(0, 2))}")
    println("${nums.windowed(3).map { it.sum() }} ${nums.chunked(2)}")

    val scores = mutableListOf(70, 95, 80, 60)
    println("${scores.sorted()} $scores ${scores.maxOrNull()} ${scores.sum()}")
    scores.sortDescending()
    println(scores)

    data class Player(val name: String, val score: Int)
    val players = listOf(Player("ana", 80), Player("budi", 95), Player("cici", 80), Player("dedi", 70))
    val ranked = players.sortedWith(compareByDescending<Player> { it.score }.thenBy { it.name })
    ranked.forEachIndexed { i, p -> println("${i + 1}. ${p.name} ${p.score}") }
    println("${nums.map { it / 10 }} ${nums.filter { it > 25 }} ${emptyList<Int>().maxOrNull()}")
}
```
```output
[20, 30, 40] [10, 20] [40, 50] [40, 50] [10, 30]
[60, 90, 120] [[10, 20], [30, 40], [50]]
[60, 70, 80, 95] [70, 95, 80, 60] 95 305
[95, 80, 70, 60]
1. budi 95
2. ana 80
3. cici 80
4. dedi 70
[1, 2, 3, 4, 5] [30, 40, 50] null
```

`maxOrNull()` mengembalikan `null` untuk list kosong alih-alih melempar exception, sehingga kasus kosong terlihat di tipenya. `data class` yang dideklarasikan di dalam `main` tidak masalah untuk contoh kecil; pelajaran 11 membahas class.

<!-- quiz -->
1. Bisakah memanggil `add` pada list yang dibuat dengan `listOf`?
   - [x] Tidak, List hanya-baca; pakai mutableListOf
   - [ ] Ya
   - [ ] Hanya sekali
   > list + x mengembalikan list baru.
2. Apa yang dikembalikan `listOf(1, 2).getOrNull(5)`?
   - [x] null
   - [ ] Exception
   - [ ] 0
   > list[5] akan melempar exception.
3. Apa beda `sorted()` dan `sort()`?
   - [x] sorted() mengembalikan salinan; sort() mengurutkan MutableList di tempat
   - [ ] Tidak ada
   - [ ] sort() menurun
   > Nama berakhiran -ed mengembalikan koleksi baru.
4. Apa yang dikembalikan `listOf(1, 2, 3, 4).windowed(2)`?
   - [x] [[1, 2], [2, 3], [3, 4]]
   - [ ] [[1, 2], [3, 4]]
   - [ ] [3, 7]
   > chunked(2) memberi [[1, 2], [3, 4]].
<!-- /quiz -->
