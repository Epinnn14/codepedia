---
title: Files and paths
level: intermediate
minutes: 25
summary: Reading and writing whole files with readText and writeText, appending, reading line by line with useLines, the use function for closing resources, CSV parsing, and java.nio Path helpers.
---

## Whole files

`File(path).writeText(text)` creates or replaces a file, `appendText` adds to the end, `readText()` returns everything and `readLines()` a list of lines. `exists()`, `length()` and `delete()` check, measure and remove. A missing file throws `FileNotFoundException`. On this page the server's working folder is read-only, so the examples write into the temporary folder from `System.getProperty("java.io.tmpdir")`.

```kotlin run
import java.io.File

val TMP = System.getProperty("java.io.tmpdir")

fun main() {
    val notes = File(TMP, "notes.txt")
    notes.writeText("buy rice\ncall Budi\n")
    notes.appendText("pay bill\n")
    println("${notes.name} ${notes.length()} bytes")
    print(notes.readText())
    val lines = notes.readLines()
    println("${lines.size} lines, last: ${lines.last()}")
    println("${notes.exists()} ${File(TMP, "nothing.txt").exists()}")
    notes.delete()
    println(notes.exists())
    File(TMP, "nothing.txt").readText()
}
```
```output
notes.txt 28 bytes
buy rice
call Budi
pay bill
3 lines, last: pay bill
true false
false
Exception in thread "main" java.io.FileNotFoundException: /tmp/nothing.txt (No such file or directory)
```

## Streams and use

For large files, read one line at a time: `useLines { lines -> … }` gives a lazy sequence and closes the file afterwards. `bufferedWriter().use { … }` opens a writer and `use` closes it at the end of the block **even if an exception is thrown**, the Kotlin equivalent of try-with-resources. Anything that implements `Closeable` works with `use`.

```kotlin run
import java.io.File

val TMP = System.getProperty("java.io.tmpdir")

fun countErrors(file: File): Int = file.useLines { lines -> lines.count { it.startsWith("ERROR") } }

fun main() {
    val log = File(TMP, "log.txt")
    log.writeText("INFO start\nERROR disk full\nINFO retry\nERROR timeout\n")
    println("${countErrors(log)} errors")

    val summary = File(TMP, "summary.txt")
    summary.bufferedWriter().use { out ->
        out.write("checked ${log.name}\n")
        out.write("${countErrors(log)} errors\n")
    } // closed here
    print(summary.readText())
}
```
```output
2 errors
checked log.txt
2 errors
```

## CSV and paths

The standard library has no CSV parser; for simple files without quoted commas, `split(",")` per line is enough, and libraries such as kotlin-csv or Jackson handle the full format. For JSON, `kotlinx.serialization` turns `@Serializable` data classes into JSON and back. `java.nio.file.Path` with Kotlin's helpers (`Path(…)`, `readText()`, `listDirectoryEntries()`) is the modern API for paths.

```kotlin run
import kotlinx.serialization.Serializable
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json
import kotlin.io.path.*

@Serializable
data class Task(val id: Int, val title: String, val done: Boolean = false)

fun main() {
    val dir = Path(System.getProperty("java.io.tmpdir"), "codepedia").createDirectories()
    val csv = dir / "temps.csv"
    csv.writeText("city,temp\nJakarta,31\nBandung,24\nJakarta,33.6\n")
    val rows = csv.readLines().drop(1).map { it.split(",") }
    val avg = rows.groupBy({ it[0] }, { it[1].toDouble() }).mapValues { (_, v) -> "%.1f".format(v.average()) }
    println(avg.toSortedMap())

    val file = dir / "tasks.json"
    file.writeText(Json.encodeToString(listOf(Task(1, "Buy rice"))))
    println(file.readText())
    val tasks: List<Task> = Json.decodeFromString(file.readText())
    println("${tasks.first().title} ${tasks.first().done}")
    println(dir.listDirectoryEntries().map { it.name }.sorted())
}
```
```output
{Bandung=24.0, Jakarta=32.3}
[{"id":1,"title":"Buy rice"}]
Buy rice false
[tasks.json, temps.csv]
```

<!-- quiz -->
1. What does `use { }` guarantee?
   - [x] The resource is closed at the end of the block, even after an exception
   - [ ] The file is read faster
   - [ ] The file is created
   > Like try-with-resources in Java.
2. How do you add text to the end of a file?
   - [x] `file.appendText(text)`
   - [ ] `file.writeText(text)`
   - [ ] `file.readText(text)`
   > writeText replaces the content.
3. Why read a big file with `useLines`?
   - [x] Lines are read lazily, one at a time
   - [ ] It sorts the lines
   - [ ] It is required for text
   > readLines loads everything.
4. What does reading a missing file throw?
   - [x] FileNotFoundException
   - [ ] NullPointerException
   - [ ] Nothing, it returns ""
   > exists() checks first.
<!-- /quiz -->
