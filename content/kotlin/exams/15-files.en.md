---
title: Exam: Files and paths
---

<!-- quiz -->
1. What does `use { }` do for a writer?
   - [x] Closes it at the end of the block, even after an exception
   - [ ] Opens it twice
   - [ ] Deletes the file
   > Like try-with-resources.
2. What does `File(p).writeText(t)` do to an existing file?
   - [x] Replaces its content
   - [ ] Appends to it
   - [ ] Throws
   > appendText adds to the end.
3. Why read a big file with `useLines`?
   - [x] It reads lazily, one line at a time, and closes the file
   - [ ] It sorts lines
   - [ ] It is required
   > readLines loads everything.
<!-- /quiz -->

<!-- task -->
## Save and reload notes

Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` in the temporary folder (`System.getProperty("java.io.tmpdir")`) as `<n>. <text>`. Then append the line `(<count> notes)` to the file. Finally read the file back and print it exactly.

```kotlin starter
import java.io.File

fun main() {
    val file = File(System.getProperty("java.io.tmpdir"), "notes.txt")
    val notes = generateSequence(::readlnOrNull).map { it.trim() }.filter { it.isNotEmpty() }.toList()
    // your code here
}
```

```kotlin solution
import java.io.File

fun main() {
    val file = File(System.getProperty("java.io.tmpdir"), "notes.txt")
    val notes = generateSequence(::readlnOrNull).map { it.trim() }.filter { it.isNotEmpty() }.toList()
    file.bufferedWriter().use { out ->
        notes.forEachIndexed { i, text -> out.write("${i + 1}. $text\n") }
    }
    file.appendText("(${notes.size} notes)\n")
    print(file.readText())
}
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Theory.** `bufferedWriter().use { }` creates or replaces the file and closes it at the end of the block, so everything is on disk before the next step. `appendText` opens the existing file, adds to its end and closes it. Reading it back shows what was actually stored.

**Practice.** `print` (not `println`) prints the file exactly, because its last line already ends with a newline.
<!-- /task -->

<!-- task -->
## CSV summary

The input is CSV text with a header `city,temp`. Save it to `temps.csv` in the temporary folder, then read it back with `useLines`, skipping the header. A line must have exactly two fields: a city and a number; anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.

```kotlin starter
import java.io.File

fun main() {
    val file = File(System.getProperty("java.io.tmpdir"), "temps.csv")
    file.writeText(generateSequence(::readlnOrNull).joinToString("\n", postfix = "\n"))
    val temps = sortedMapOf<String, MutableList<Double>>()
    var bad = 0
    // your code here
    println("bad lines: $bad")
}
```

```kotlin solution
import java.io.File

fun main() {
    val file = File(System.getProperty("java.io.tmpdir"), "temps.csv")
    file.writeText(generateSequence(::readlnOrNull).joinToString("\n", postfix = "\n"))
    val temps = sortedMapOf<String, MutableList<Double>>()
    var bad = 0
    file.useLines { lines ->
        for (row in lines.drop(1).filter { it.isNotEmpty() }) {
            val fields = row.split(",")
            val value = if (fields.size == 2) fields[1].toDoubleOrNull() else null
            if (value == null) bad++ else temps.getOrPut(fields[0]) { mutableListOf() } += value
        }
    }
    for ((city, values) in temps) println("$city avg %.1f".format(values.average()))
    println("bad lines: $bad")
}
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Theory.** `useLines` gives a lazy sequence of lines and closes the file afterwards; `drop(1)` skips the header. `fields.size == 2` catches rows with too few or too many fields, and `toDoubleOrNull()` rejects non-numbers. `getOrPut` creates the list for a new city on first use.

**Practice.** A `sortedMapOf` keeps the cities in order, so printing needs no extra sort.
<!-- /task -->
