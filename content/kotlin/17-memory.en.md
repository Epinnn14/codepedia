---
title: Memory, references and copying
level: advanced
minutes: 30
summary: References and the JVM heap, == versus ===, read-only versus immutable collections, copy for data classes as a shallow copy, defensive copies, the garbage collector, and AutoCloseable with use.
---

## References

Objects live on the JVM heap and variables hold **references** to them. Assigning (`val b = a`) copies the reference, so changing a mutable object through `b` is visible through `a`. `==` compares values (via `equals`) and `===` checks whether two references point at the same object. Numbers and other primitives behave like values: assigning copies the number.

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

A `List<Int>` is a **read-only view**: you cannot change the list through it, but someone holding the `MutableList` still can. When a class must not be affected by later changes, store a copy (`toList()`).

## Shallow copies

`copy()` on a data class creates a new object with the same property values, optionally changing some: `order.copy(qty = 5)`. It is a **shallow** copy: a property that refers to a mutable list still refers to the same list. Keep data classes immutable (`val` and read-only collections) and copying is always safe.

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

## Garbage collection and resources

The JVM's **garbage collector** frees objects that are no longer reachable; you never free memory by hand, but you can keep objects alive by accident, for example in a static cache that only grows. Other resources (files, sockets, database connections) are not memory, so their classes implement `AutoCloseable` and should be closed promptly with `use { }`.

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
1. After `val b = a` where a is a MutableList, what does `b.add(1)` change?
   - [x] The one list both names refer to
   - [ ] Only b
   - [ ] Nothing
   > toMutableList() makes a copy.
2. Is a `List<T>` guaranteed never to change?
   - [x] No, it is a read-only view; the owner of a MutableList can still change it
   - [ ] Yes
   - [ ] Only for numbers
   > Store toList() copies when it matters.
3. What does `copy()` on a data class copy for a MutableList property?
   - [x] The reference, so both share the list
   - [ ] A deep copy of the list
   - [ ] Nothing
   > Use read-only properties to stay safe.
4. What is `use { }` for?
   - [x] Closing an AutoCloseable resource at the end of the block
   - [ ] Freeing memory
   - [ ] Importing a package
   > The garbage collector handles memory.
<!-- /quiz -->
