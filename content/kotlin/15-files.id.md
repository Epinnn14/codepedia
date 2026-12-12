---
title: File dan path
level: intermediate
minutes: 25
summary: Membaca dan menulis file utuh dengan readText dan writeText, menambah isi, membaca baris per baris dengan useLines, fungsi use untuk menutup sumber daya, parsing CSV, dan fungsi bantu Path dari java.nio.
---

## File utuh

`File(path).writeText(teks)` membuat atau mengganti file, `appendText` menambah di akhir, `readText()` mengembalikan semuanya dan `readLines()` list berisi baris. `exists()`, `length()`, dan `delete()` memeriksa, mengukur, dan menghapus. File yang tidak ada melempar `FileNotFoundException`. Di halaman ini folder kerja server bersifat hanya-baca, jadi contoh-contohnya menulis ke folder sementara dari `System.getProperty("java.io.tmpdir")`.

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

## Stream dan use

Untuk file besar, baca satu baris setiap kali: `useLines { lines -> … }` memberi sequence malas dan menutup file setelahnya. `bufferedWriter().use { … }` membuka writer dan `use` menutupnya di akhir blok **bahkan jika exception dilempar**, padanan try-with-resources di Kotlin. Apa pun yang mengimplementasikan `Closeable` bisa dipakai dengan `use`.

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

## CSV dan path

Pustaka standar tidak punya parser CSV; untuk file sederhana tanpa koma berkutip, `split(",")` per baris sudah cukup, dan pustaka seperti kotlin-csv atau Jackson menangani format lengkapnya. Untuk JSON, `kotlinx.serialization` mengubah data class `@Serializable` menjadi JSON dan sebaliknya. `java.nio.file.Path` dengan fungsi bantu Kotlin (`Path(…)`, `readText()`, `listDirectoryEntries()`) adalah API modern untuk path.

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
1. Apa yang dijamin `use { }`?
   - [x] Sumber daya ditutup di akhir blok, bahkan setelah exception
   - [ ] File dibaca lebih cepat
   - [ ] File-nya dibuat
   > Seperti try-with-resources di Java.
2. Bagaimana menambah teks di akhir file?
   - [x] `file.appendText(text)`
   - [ ] `file.writeText(text)`
   - [ ] `file.readText(text)`
   > writeText mengganti isinya.
3. Mengapa membaca file besar dengan `useLines`?
   - [x] Baris dibaca secara malas, satu per satu
   - [ ] Ia mengurutkan barisnya
   - [ ] Wajib untuk teks
   > readLines memuat semuanya.
4. Apa yang dilempar ketika membaca file yang tidak ada?
   - [x] FileNotFoundException
   - [ ] NullPointerException
   - [ ] Tidak ada, ia mengembalikan ""
   > exists() memeriksa lebih dulu.
<!-- /quiz -->
