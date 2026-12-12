---
title: Lists and arrays
level: intermediate
minutes: 25
summary: Read-only List and MutableList, arrays, indexing and getOrNull, adding and removing, slicing with subList and take, sorting with sortedBy and compareBy, map and filter, and windowed.
---

## Lists

`listOf(…)` creates a **read-only** `List`: it has no `add` or `remove`. `mutableListOf(…)` creates a `MutableList` that can change. Reading past the end with `list[9]` throws `IndexOutOfBoundsException`; `getOrNull(9)` returns `null` and `getOrElse` a default. `Array<T>` and `IntArray` have a fixed size and exist mostly for interop and performance; lists are the everyday choice.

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

`readOnly + 3` builds a **new** list; the original is unchanged. `+=` on a `MutableList` adds in place.

## Slicing and sorting

`subList`, `take`, `drop`, `takeLast` and `slice` return parts of a list. `sorted()` and `sortedDescending()` return sorted copies; `sortedBy { key }` sorts by a computed key, and `sortedWith(compareByDescending<T> { … }.thenBy { … })` combines several keys. `sort()` sorts a `MutableList` in place. `map`, `filter`, `sum`, `maxOrNull` and `windowed` cover most loop needs.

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

`maxOrNull()` returns `null` for an empty list instead of throwing, so the empty case is visible in the type. A `data class` declared inside `main` is fine for a small example; lesson 11 covers classes.

<!-- quiz -->
1. Can you call `add` on a list made with `listOf`?
   - [x] No, List is read-only; use mutableListOf
   - [ ] Yes
   - [ ] Only once
   > list + x returns a new list.
2. What does `listOf(1, 2).getOrNull(5)` return?
   - [x] null
   - [ ] An exception
   - [ ] 0
   > list[5] would throw.
3. What is the difference between `sorted()` and `sort()`?
   - [x] sorted() returns a copy; sort() sorts a MutableList in place
   - [ ] None
   - [ ] sort() is descending
   > The -ed names return new collections.
4. What does `listOf(1, 2, 3, 4).windowed(2)` return?
   - [x] [[1, 2], [2, 3], [3, 4]]
   - [ ] [[1, 2], [3, 4]]
   - [ ] [3, 7]
   > chunked(2) gives [[1, 2], [3, 4]].
<!-- /quiz -->
