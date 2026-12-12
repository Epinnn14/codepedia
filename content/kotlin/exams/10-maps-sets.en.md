---
title: Exam: Maps and sets
---

<!-- quiz -->
1. What does `map.getValue("x")` do for a missing key?
   - [x] Throws NoSuchElementException
   - [ ] Returns null
   - [ ] Returns 0
   > map["x"] returns null.
2. Which order does `mutableMapOf()` keep?
   - [x] Insertion order
   - [ ] Sorted by key
   - [ ] No order
   > toSortedMap() sorts by key.
3. What does `setOf(1, 2) intersect setOf(2, 3)` return?
   - [x] [2]
   - [ ] [1, 2, 3]
   - [ ] [1, 3]
   > union and subtract are the others.
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>` in lower case, ties broken alphabetically. Print fewer if there are fewer distinct words.

```kotlin starter
fun main() {
    val text = generateSequence(::readlnOrNull).joinToString("\n")
    // your code here
}
```

```kotlin solution
fun main() {
    val text = generateSequence(::readlnOrNull).joinToString("\n")
    val counts = Regex("[a-z]+").findAll(text.lowercase()).map { it.value }.groupingBy { it }.eachCount()
    counts.entries
        .sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key })
        .take(3)
        .forEach { (word, n) -> println("$word $n") }
}
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Theory.** `Regex("[a-z]+").findAll` returns every run of letters in the lower-cased text, so `dog's` gives `dog` and `s`. `groupingBy { it }.eachCount()` builds the counts in one call. Sorting the entries by count (descending) and then by word, and taking three, gives the answer.

**Practice.** A map entry can be destructured into `(word, n)` in the lambda.
<!-- /task -->

<!-- task -->
## Class overlap

The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use sets.

```kotlin starter
fun readSet(): Set<String> = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }.toSet()

fun main() {
    val a = readSet()
    val b = readSet()
    // your code here
}
```

```kotlin solution
fun readSet(): Set<String> = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }.toSet()

fun show(names: Set<String>) = if (names.isEmpty()) "-" else names.sorted().joinToString(", ")

fun main() {
    val a = readSet()
    val b = readSet()
    println("both: ${show(a intersect b)}")
    println("only A: ${show(a - b)}")
    println("only B: ${show(b - a)}")
}
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Theory.** `toSet()` drops duplicates, so `x x y` becomes `{x, y}`. `intersect` and `-` return **new** sets and leave `a` and `b` unchanged, so all three lines use the original sets. A missing line gives `null` from `readlnOrNull()`, and `?: ""` turns it into an empty set.

**Practice.** One `show` helper handles sorting, joining and the `-` case.
<!-- /task -->
