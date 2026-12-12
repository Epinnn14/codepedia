---
title: Maps and sets
level: intermediate
minutes: 25
summary: Read-only and mutable maps, reading with get, getValue and getOrDefault, iterating entries, counting with groupingBy and eachCount, groupBy, sorted maps, and sets with intersect, union and subtract.
---

## Maps

`mapOf("a" to 1)` creates a read-only `Map` and `mutableMapOf()` a mutable one; both keep insertion order. `map[key]` returns the value or `null`, so the result type is nullable; `getValue` throws for a missing key and `getOrDefault` supplies a fallback. `map[key] = value` adds or replaces in a mutable map, `remove` deletes, and `for ((k, v) in map)` iterates the entries.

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

`merge(key, value, Int::plus)` adds to an existing value or inserts it, which is handy for totals. `toSortedMap()` gives a map ordered by key.

## Counting and grouping

`groupingBy { key }.eachCount()` counts elements by a key in one call, and `groupBy` collects them into lists. For counting by hand, `counts[w] = (counts[w] ?: 0) + 1` or `getOrPut` work on a `MutableMap`. Maps have `filter`, `mapValues`, `maxBy` and `entries.sortedBy` too.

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

## Sets

`setOf` and `mutableSetOf` hold unique elements and keep insertion order; `add` returns `false` for a duplicate. `intersect`, `union` and `subtract` (also written `-`) return new sets. `toSet()` removes duplicates from a list, and `sorted()` turns a set into a sorted list.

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
1. What type does `map["k"]` have for a `Map<String, Int>`?
   - [x] Int?
   - [ ] Int
   - [ ] Any
   > getValue("k") returns Int but throws if missing.
2. What does `listOf("a", "b", "a").groupingBy { it }.eachCount()` return?
   - [x] {a=2, b=1}
   - [ ] [a, b]
   - [ ] 3
   > groupBy would give lists instead of counts.
3. What does `mutableSetOf(1).add(1)` return?
   - [x] false
   - [ ] true
   - [ ] An exception
   > The element was already there.
4. Which keeps keys sorted?
   - [x] toSortedMap()
   - [ ] mutableMapOf()
   - [ ] setOf()
   > mapOf keeps insertion order.
<!-- /quiz -->
