import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'kotlin'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('try, catch and finally as expressions, throw, require and check, custom exception classes, runCatching and Result, and nullable returns instead of exceptions.',
   'try, catch, dan finally sebagai ekspresi, throw, require dan check, class exception buatan sendiri, runCatching dan Result, serta nilai kembalian nullable alih-alih exception.'),
  25, [
  M('''
  ## try, catch, finally

  Code that may fail goes in `try`; a matching `catch (e: SomeException)` handles it and `finally` always runs. In Kotlin `try` is an **expression**, so its value can be assigned. All exceptions are *unchecked*: the compiler does not force you to catch anything, so decide deliberately where to handle errors. Common ones are `ArithmeticException`, `NumberFormatException`, `IllegalArgumentException`, `IllegalStateException` and `NoSuchElementException`.
  ''', '''
  ## try, catch, finally

  Kode yang mungkin gagal ditaruh di `try`; `catch (e: SomeException)` yang cocok menanganinya dan `finally` selalu berjalan. Di Kotlin `try` adalah **ekspresi**, jadi nilainya bisa diberikan ke variabel. Semua exception bersifat *unchecked*: compiler tidak memaksamu menangkap apa pun, jadi putuskan dengan sengaja di mana error ditangani. Yang umum adalah `ArithmeticException`, `NumberFormatException`, `IllegalArgumentException`, `IllegalStateException`, dan `NoSuchElementException`.
  '''),
  D('exception-flow'),
  R('''
  fun perItem(total: Int, count: Int) = total / count

  fun main() {
      for ((total, count) in listOf(100_000 to 4, 5_000 to 0)) {
          try {
              val share = perItem(total, count)
              println("share: $share")
          } catch (e: ArithmeticException) {
              println("cannot split: ${e.message}")
          } finally {
              println("checked $total/$count")
          }
      }
      val age = try { "abc".toInt() } catch (e: NumberFormatException) { -1 }
      println(age)
  }
  '''),
  M('''
  ## Throwing and preconditions

  `throw SomeException("message")` stops the function and unwinds until a matching `catch`. `require(condition) { "message" }` checks arguments (throws `IllegalArgumentException`) and `check(condition)` checks state (throws `IllegalStateException`); `error("message")` throws immediately. Define your own exceptions by extending `Exception` or a more specific class, so callers can catch exactly yours.
  ''', '''
  ## Melempar dan prasyarat

  `throw SomeException("pesan")` menghentikan fungsi dan membongkar call stack sampai ada `catch` yang cocok. `require(kondisi) { "pesan" }` memeriksa argumen (melempar `IllegalArgumentException`) dan `check(kondisi)` memeriksa state (melempar `IllegalStateException`); `error("pesan")` langsung melempar. Definisikan exception sendiri dengan mewarisi `Exception` atau class yang lebih spesifik, agar pemanggil bisa menangkap tepat milikmu.
  '''),
  R('''
  class InsufficientFunds(val balance: Long, val wanted: Long) :
      Exception("insufficient funds: balance $balance, wanted $wanted")

  fun withdraw(balance: Long, amount: Long): Long {
      require(amount > 0) { "amount must be positive, got $amount" }
      if (amount > balance) throw InsufficientFunds(balance, amount)
      return balance - amount
  }

  fun main() {
      for (amount in listOf(30L, 80L, -5L)) {
          try {
              val left = withdraw(50, amount)
              println("left $left")
          } catch (e: InsufficientFunds) {
              println("${e.message} (short by ${e.wanted - e.balance})")
          } catch (e: IllegalArgumentException) {
              println("bad input: ${e.message}")
          }
      }
  }
  '''),
  M('''
  ## Result and nullable returns

  For failures that are an expected outcome, Kotlin code often avoids exceptions altogether: return `null` (`toIntOrNull`, `firstOrNull`), a sealed result type (lesson 12), or a `Result`. `runCatching { … }` runs a block and captures either its value or the exception, with `getOrNull`, `getOrElse`, `onSuccess`, `onFailure` and `map` to work with it. Keep a `cause` when you wrap an exception so the original is not lost.
  ''', '''
  ## Result dan nilai kembalian nullable

  Untuk kegagalan yang memang hasil yang diharapkan, kode Kotlin sering menghindari exception sama sekali: mengembalikan `null` (`toIntOrNull`, `firstOrNull`), tipe hasil sealed (pelajaran 12), atau `Result`. `runCatching { … }` menjalankan sebuah blok dan menangkap nilainya atau exception-nya, dengan `getOrNull`, `getOrElse`, `onSuccess`, `onFailure`, dan `map` untuk mengolahnya. Simpan `cause` ketika kamu membungkus exception agar yang asli tidak hilang.
  '''),
  R('''
  class ConfigError(message: String, cause: Throwable? = null) : Exception(message, cause)

  fun parsePort(text: String): Int =
      try {
          text.trim().toInt().also { check(it in 1..65_535) { "port out of range: $it" } }
      } catch (e: NumberFormatException) {
          throw ConfigError("not a number: \\"$text\\"", e)
      }

  fun main() {
      for (text in listOf("8080", "x80", "70000")) {
          val result = runCatching { parsePort(text) }
          result
              .onSuccess { println("port $it") }
              .onFailure { println("${it::class.simpleName}: ${it.message}${it.cause?.let { c -> " (cause ${c::class.simpleName})" } ?: ""}") }
      }
      println(runCatching { parsePort("x") }.getOrElse { 80 })
  }
  '''),
], [
  Q(('Does Kotlin force you to catch exceptions a function may throw?', 'Apakah Kotlin memaksamu menangkap exception yang mungkin dilempar sebuah fungsi?'),
    [('No, all exceptions are unchecked', 'Tidak, semua exception bersifat unchecked'), ('Yes, like Java checked exceptions', 'Ya, seperti checked exception di Java'), ('Only for IO', 'Hanya untuk IO')], 0,
    ('Decide where to handle them on purpose.', 'Putuskan dengan sengaja di mana menanganinya.')),
  Q(('What does `require(amount > 0)` throw when amount is 0?', 'Apa yang dilempar `require(amount > 0)` ketika amount bernilai 0?'),
    [('IllegalArgumentException', 'IllegalArgumentException'), ('IllegalStateException', 'IllegalStateException'), ('Nothing', 'Tidak ada')], 0,
    ('check() throws IllegalStateException.', 'check() melempar IllegalStateException.')),
  Q(('What is `val x = try { "a".toInt() } catch (e: NumberFormatException) { 0 }`?', 'Berapa `val x = try { "a".toInt() } catch (e: NumberFormatException) { 0 }`?'),
    [('0', '0'), ('An exception', 'Exception'), ('null', 'null')], 0,
    ('try is an expression.', 'try adalah ekspresi.')),
  Q(('What does `runCatching { … }` return?', 'Apa yang dikembalikan `runCatching { … }`?'),
    [('A Result holding the value or the exception', 'Result yang berisi nilai atau exception'), ('The value or null', 'Nilainya atau null'), ('Nothing, it rethrows', 'Tidak ada, ia melempar ulang')], 0,
    ('getOrNull() gives the value or null.', 'getOrNull() memberi nilainya atau null.')),
])

lesson(L, 'modules', ('Packages, visibility and Gradle', 'Package, visibilitas, dan Gradle'),
  ('Packages and imports, import aliases, top-level declarations, visibility with private, internal, protected and public, objects as namespaces, and dependencies with Gradle.',
   'Package dan import, alias import, deklarasi tingkat atas, visibilitas dengan private, internal, protected, dan public, object sebagai namespace, dan dependensi dengan Gradle.'),
  25, [
  M('''
  ## Packages and imports

  Each file can start with `package com.warung.billing`; everything in it belongs to that package. `import com.warung.billing.Invoice` brings a name in, `import … as Alias` renames it to avoid clashes, and `import kotlin.math.*` imports everything from a package. Functions, properties and classes can live directly at the **top level** of a file; there is no need to wrap helpers in a class.
  ''', '''
  ## Package dan import

  Setiap file bisa diawali `package com.warung.billing`; semua isinya menjadi milik package itu. `import com.warung.billing.Invoice` membawa sebuah nama, `import … as Alias` menggantinya untuk menghindari bentrok, dan `import kotlin.math.*` mengimpor semuanya dari sebuah package. Fungsi, property, dan class bisa tinggal langsung di **tingkat atas** sebuah file; tidak perlu membungkus fungsi bantu di dalam class.
  '''),
  R('''
  import kotlin.math.PI
  import kotlin.math.roundToInt
  import java.time.LocalDate as Date

  val VAT_RATE = 0.11 // a top-level property

  fun vat(amount: Long): Long = (amount * VAT_RATE).toLong()

  fun main() {
      println("${vat(100_000)} ${(PI * 100).roundToInt()} ${Date.of(2026, 12, 12).dayOfWeek}")
  }
  '''),
  M('''
  ## Visibility

  Declarations are `public` by default. `private` limits a top-level declaration to its **file** and a member to its class; `protected` adds subclasses; `internal` means visible inside the same **module** (a Gradle module, compiled together). Keep helpers `private` so the public surface of a file or class stays small. An `object` groups related functions under one name.
  ''', '''
  ## Visibilitas

  Deklarasi bersifat `public` secara bawaan. `private` membatasi deklarasi tingkat atas ke **file**-nya dan member ke class-nya; `protected` menambahkan subclass; `internal` berarti terlihat di dalam **modul** yang sama (modul Gradle, yang dikompilasi bersama). Jaga fungsi bantu tetap `private` agar permukaan publik sebuah file atau class tetap kecil. `object` mengelompokkan fungsi yang berkaitan di bawah satu nama.
  '''),
  R('''
  object Temperature {
      fun cToF(c: Double) = round1(c * 9 / 5 + 32)
      fun fToC(f: Double) = round1((f - 32) * 5 / 9)

      private fun round1(x: Double) = Math.round(x * 10) / 10.0
  }

  class Inventory {
      private val stock = sortedMapOf<String, Int>()
      internal var changes = 0
          private set

      fun add(item: String, qty: Int) {
          stock[item] = (stock[item] ?: 0) + qty
          changes++
      }

      fun report() = stock.entries.joinToString(" ") { "${it.key}:${it.value}" }
  }

  fun main() {
      println("${Temperature.cToF(36.6)} ${Temperature.fToC(98.6)}")
      val inv = Inventory()
      inv.add("tea", 2)
      inv.add("rice", 5)
      println("${inv.report()} after ${inv.changes} changes")
      // println(Temperature.round1(2.345)) // does not compile: round1 is private
  }
  '''),
  M('''
  The commented-out last line would not compile: `round1` is private to `Temperature`, and the compiler reports "Cannot access 'round1': it is private". `Math.round(x * 10) / 10.0` rounds halves up, like school rounding for positive numbers.

  ## Gradle and dependencies

  Kotlin projects are built with **Gradle** using a Kotlin script, `build.gradle.kts`. Libraries come from Maven Central and are listed under `dependencies`; Gradle downloads them and builds the project with `./gradlew build`, runs it with `./gradlew run` and tests with `./gradlew test`. Large projects split into several Gradle modules, which is where `internal` matters.
  ''', '''
  Baris terakhir yang dijadikan komentar tidak akan bisa dikompilasi: `round1` bersifat privat milik `Temperature`, dan compiler melaporkan "Cannot access 'round1': it is private". `Math.round(x * 10) / 10.0` membulatkan setengah ke atas, seperti pembulatan sekolah untuk bilangan positif.

  ## Gradle dan dependensi

  Proyek Kotlin dibangun dengan **Gradle** memakai skrip Kotlin, `build.gradle.kts`. Pustaka berasal dari Maven Central dan didaftarkan di bawah `dependencies`; Gradle mengunduhnya lalu membangun proyek dengan `./gradlew build`, menjalankannya dengan `./gradlew run`, dan mengujinya dengan `./gradlew test`. Proyek besar dipecah menjadi beberapa modul Gradle, dan di situlah `internal` berperan.
  '''),
  S('''
  plugins {
      kotlin("jvm") version "2.2.0"
      application
  }

  repositories { mavenCentral() }

  dependencies {
      implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:1.10.2")
      testImplementation(kotlin("test"))
  }

  application { mainClass.set("com.warung.MainKt") }
  '''),
], [
  Q(('What does `private` on a top-level function mean?', 'Apa arti `private` pada fungsi tingkat atas?'),
    [('Visible only in the same file', 'Hanya terlihat di file yang sama'), ('Visible only in the same class', 'Hanya terlihat di class yang sama'), ('Visible everywhere', 'Terlihat di mana saja')], 0,
    ('internal widens it to the module.', 'internal memperluasnya ke modul.')),
  Q(('What does `import java.time.LocalDate as Date` do?', 'Apa yang dilakukan `import java.time.LocalDate as Date`?'),
    [('Lets the file refer to LocalDate as Date', 'Membuat file bisa merujuk LocalDate sebagai Date'), ('Creates a new class', 'Membuat class baru'), ('Copies the file', 'Menyalin file-nya')], 0,
    ('Aliases avoid name clashes.', 'Alias menghindari bentrok nama.')),
  Q(('Where are a Kotlin project\'s dependencies declared?', 'Di mana dependensi proyek Kotlin dideklarasikan?'),
    [('In build.gradle.kts', 'Di build.gradle.kts'), ('In package.json', 'Di package.json'), ('At the top of each file', 'Di bagian atas setiap file')], 0,
    ('Gradle downloads them from Maven Central.', 'Gradle mengunduhnya dari Maven Central.')),
  Q(('Do helper functions need to live inside a class?', 'Apakah fungsi bantu harus tinggal di dalam class?'),
    [('No, they can be top-level declarations', 'Tidak, mereka bisa menjadi deklarasi tingkat atas'), ('Yes', 'Ya'), ('Only in an object', 'Hanya di object')], 0,
    ('Unlike Java, Kotlin has top-level functions.', 'Tidak seperti Java, Kotlin punya fungsi tingkat atas.')),
])

lesson(L, 'files', ('Files and paths', 'File dan path'),
  ('Reading and writing whole files with readText and writeText, appending, reading line by line with useLines, the use function for closing resources, CSV parsing, and java.nio Path helpers.',
   'Membaca dan menulis file utuh dengan readText dan writeText, menambah isi, membaca baris per baris dengan useLines, fungsi use untuk menutup sumber daya, parsing CSV, dan fungsi bantu Path dari java.nio.'),
  25, [
  M('''
  ## Whole files

  `File(path).writeText(text)` creates or replaces a file, `appendText` adds to the end, `readText()` returns everything and `readLines()` a list of lines. `exists()`, `length()` and `delete()` check, measure and remove. A missing file throws `FileNotFoundException`. On this page the server's working folder is read-only, so the examples write into the temporary folder from `System.getProperty("java.io.tmpdir")`.
  ''', '''
  ## File utuh

  `File(path).writeText(teks)` membuat atau mengganti file, `appendText` menambah di akhir, `readText()` mengembalikan semuanya dan `readLines()` list berisi baris. `exists()`, `length()`, dan `delete()` memeriksa, mengukur, dan menghapus. File yang tidak ada melempar `FileNotFoundException`. Di halaman ini folder kerja server bersifat hanya-baca, jadi contoh-contohnya menulis ke folder sementara dari `System.getProperty("java.io.tmpdir")`.
  '''),
  R('''
  import java.io.File

  val TMP = System.getProperty("java.io.tmpdir")

  fun main() {
      val notes = File(TMP, "notes.txt")
      notes.writeText("buy rice\\ncall Budi\\n")
      notes.appendText("pay bill\\n")
      println("${notes.name} ${notes.length()} bytes")
      print(notes.readText())
      val lines = notes.readLines()
      println("${lines.size} lines, last: ${lines.last()}")
      println("${notes.exists()} ${File(TMP, "nothing.txt").exists()}")
      notes.delete()
      println(notes.exists())
      File(TMP, "nothing.txt").readText()
  }
  '''),
  M('''
  ## Streams and use

  For large files, read one line at a time: `useLines { lines -> … }` gives a lazy sequence and closes the file afterwards. `bufferedWriter().use { … }` opens a writer and `use` closes it at the end of the block **even if an exception is thrown**, the Kotlin equivalent of try-with-resources. Anything that implements `Closeable` works with `use`.
  ''', '''
  ## Stream dan use

  Untuk file besar, baca satu baris setiap kali: `useLines { lines -> … }` memberi sequence malas dan menutup file setelahnya. `bufferedWriter().use { … }` membuka writer dan `use` menutupnya di akhir blok **bahkan jika exception dilempar**, padanan try-with-resources di Kotlin. Apa pun yang mengimplementasikan `Closeable` bisa dipakai dengan `use`.
  '''),
  R('''
  import java.io.File

  val TMP = System.getProperty("java.io.tmpdir")

  fun countErrors(file: File): Int = file.useLines { lines -> lines.count { it.startsWith("ERROR") } }

  fun main() {
      val log = File(TMP, "log.txt")
      log.writeText("INFO start\\nERROR disk full\\nINFO retry\\nERROR timeout\\n")
      println("${countErrors(log)} errors")

      val summary = File(TMP, "summary.txt")
      summary.bufferedWriter().use { out ->
          out.write("checked ${log.name}\\n")
          out.write("${countErrors(log)} errors\\n")
      } // closed here
      print(summary.readText())
  }
  '''),
  M('''
  ## CSV and paths

  The standard library has no CSV parser; for simple files without quoted commas, `split(",")` per line is enough, and libraries such as kotlin-csv or Jackson handle the full format. For JSON, `kotlinx.serialization` turns `@Serializable` data classes into JSON and back. `java.nio.file.Path` with Kotlin's helpers (`Path(…)`, `readText()`, `listDirectoryEntries()`) is the modern API for paths.
  ''', '''
  ## CSV dan path

  Pustaka standar tidak punya parser CSV; untuk file sederhana tanpa koma berkutip, `split(",")` per baris sudah cukup, dan pustaka seperti kotlin-csv atau Jackson menangani format lengkapnya. Untuk JSON, `kotlinx.serialization` mengubah data class `@Serializable` menjadi JSON dan sebaliknya. `java.nio.file.Path` dengan fungsi bantu Kotlin (`Path(…)`, `readText()`, `listDirectoryEntries()`) adalah API modern untuk path.
  '''),
  R('''
  import kotlinx.serialization.Serializable
  import kotlinx.serialization.encodeToString
  import kotlinx.serialization.json.Json
  import kotlin.io.path.*

  @Serializable
  data class Task(val id: Int, val title: String, val done: Boolean = false)

  fun main() {
      val dir = Path(System.getProperty("java.io.tmpdir"), "codepedia").createDirectories()
      val csv = dir / "temps.csv"
      csv.writeText("city,temp\\nJakarta,31\\nBandung,24\\nJakarta,33.6\\n")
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
  '''),
], [
  Q(('What does `use { }` guarantee?', 'Apa yang dijamin `use { }`?'),
    [('The resource is closed at the end of the block, even after an exception', 'Sumber daya ditutup di akhir blok, bahkan setelah exception'), ('The file is read faster', 'File dibaca lebih cepat'), ('The file is created', 'File-nya dibuat')], 0,
    ('Like try-with-resources in Java.', 'Seperti try-with-resources di Java.')),
  Q(('How do you add text to the end of a file?', 'Bagaimana menambah teks di akhir file?'),
    [('`file.appendText(text)`', '`file.appendText(text)`'), ('`file.writeText(text)`', '`file.writeText(text)`'), ('`file.readText(text)`', '`file.readText(text)`')], 0,
    ('writeText replaces the content.', 'writeText mengganti isinya.')),
  Q(('Why read a big file with `useLines`?', 'Mengapa membaca file besar dengan `useLines`?'),
    [('Lines are read lazily, one at a time', 'Baris dibaca secara malas, satu per satu'), ('It sorts the lines', 'Ia mengurutkan barisnya'), ('It is required for text', 'Wajib untuk teks')], 0,
    ('readLines loads everything.', 'readLines memuat semuanya.')),
  Q(('What does reading a missing file throw?', 'Apa yang dilempar ketika membaca file yang tidak ada?'),
    [('FileNotFoundException', 'FileNotFoundException'), ('NullPointerException', 'NullPointerException'), ('Nothing, it returns ""', 'Tidak ada, ia mengembalikan ""')], 0,
    ('exists() checks first.', 'exists() memeriksa lebih dulu.')),
])

lesson(L, 'functional', ('Functional programming', 'Pemrograman fungsional'),
  ('Lambdas and function types, trailing lambdas and it, function references, higher-order functions, collection pipelines with map, filter, fold and groupBy, scope functions, and lazy sequences.',
   'Lambda dan tipe fungsi, trailing lambda dan it, referensi fungsi, higher-order function, pipeline koleksi dengan map, filter, fold, dan groupBy, scope function, dan sequence malas.'),
  25, [
  M('''
  ## Lambdas and function types

  A lambda is written `{ x: Int -> x * 2 }`, and a variable can hold it with a **function type** such as `(Int) -> Int`. When a lambda has one parameter, `it` names it. If the last argument of a call is a lambda, it goes outside the parentheses: `list.map { it * 2 }`. `::name` refers to an existing function, and functions can take and return other functions.
  ''', '''
  ## Lambda dan tipe fungsi

  Lambda ditulis `{ x: Int -> x * 2 }`, dan variabel bisa menyimpannya dengan **tipe fungsi** seperti `(Int) -> Int`. Ketika lambda punya satu parameter, `it` menamainya. Jika argumen terakhir sebuah panggilan adalah lambda, ia ditulis di luar tanda kurung: `list.map { it * 2 }`. `::nama` merujuk ke fungsi yang sudah ada, dan fungsi bisa menerima dan mengembalikan fungsi lain.
  '''),
  R('''
  fun applyTwice(f: (Int) -> Int, x: Int) = f(f(x))

  fun multiplier(factor: Int): (Int) -> Int = { x -> x * factor }

  fun isLong(s: String) = s.length > 3

  fun main() {
      val square: (Int) -> Int = { it * it }
      val rate = 0.11
      val withTax = { price: Int -> Math.round(price * (1 + rate)) }
      val triple = multiplier(3)
      println("${square(5)} ${withTax(10_000)} ${triple(4)}")
      println("${applyTwice(square, 3)} ${applyTwice(triple, 2)}")
      println(listOf("tea", "coffee", "milk").filter(::isLong))
      val addThenSquare = { x: Int -> x + 1 }.andThen(square)
      println(addThenSquare(4))
  }

  fun <A, B, C> ((A) -> B).andThen(next: (B) -> C): (A) -> C = { a -> next(this(a)) }
  '''),
  M('''
  `multiplier(3)` returns a lambda that **captures** `factor`. Composition is not built in, but a three-line generic extension adds it.

  ## Collection pipelines

  Kotlin's collections come with dozens of functions that describe *what* happens: `filter` selects, `map` transforms, `sumOf`, `count`, `maxByOrNull` and `fold` reduce, `groupBy`, `partition` and `associate` organise, `distinct` and `sorted` clean up. Each step returns a new collection and leaves the original unchanged.
  ''', '''
  `multiplier(3)` mengembalikan lambda yang **menangkap** `factor`. Komposisi tidak tersedia bawaan, tetapi extension generik tiga baris sudah menambahkannya.

  ## Pipeline koleksi

  Koleksi Kotlin hadir dengan puluhan fungsi yang menggambarkan *apa* yang terjadi: `filter` memilih, `map` mengubah, `sumOf`, `count`, `maxByOrNull`, dan `fold` meringkas, `groupBy`, `partition`, dan `associate` menata, `distinct` dan `sorted` merapikan. Setiap langkah mengembalikan koleksi baru dan membiarkan aslinya tidak berubah.
  '''),
  D('pipeline'),
  R('''
  data class Order(val customer: String, val amount: Long, val status: String)

  fun main() {
      val orders = listOf(
          Order("ana", 50_000, "paid"),
          Order("budi", 20_000, "cancelled"),
          Order("ana", 75_000, "paid"),
          Order("cici", 30_000, "paid"),
      )
      val (paid, other) = orders.partition { it.status == "paid" }
      println("paid total ${paid.sumOf { it.amount }}")
      println("cancelled ${other.count { it.status == "cancelled" }}")
      println("largest ${paid.maxByOrNull { it.amount }?.let { "${it.customer} ${it.amount}" } ?: "none"}")
      println("customers ${paid.map { it.customer }.distinct().sorted().joinToString(",")}")
      println(orders.fold(0L) { sum, o -> sum + o.amount })
      println(orders.groupBy { it.customer }.mapValues { (_, list) -> list.sumOf { it.amount } })
  }
  '''),
  M('''
  ## Scope functions and sequences

  `let`, `also`, `apply`, `run` and `with` run a block with an object: `?.let { }` runs only for non-null values, `apply { }` configures an object and returns it, `also { }` adds a side effect such as logging. Collections are **eager**: each step builds a full list. `asSequence()` (or `generateSequence`) makes a pipeline **lazy**, so elements flow through one at a time and infinite sequences work.
  ''', '''
  ## Scope function dan sequence

  `let`, `also`, `apply`, `run`, dan `with` menjalankan sebuah blok dengan sebuah objek: `?.let { }` hanya berjalan untuk nilai bukan-null, `apply { }` mengonfigurasi objek lalu mengembalikannya, `also { }` menambah efek samping seperti logging. Koleksi bersifat **eager**: setiap langkah membangun list penuh. `asSequence()` (atau `generateSequence`) membuat pipeline menjadi **malas**, sehingga elemen mengalir satu per satu dan sequence tanpa akhir bisa bekerja.
  '''),
  R('''
  fun main() {
      val name: String? = "sari"
      name?.let { println("Hello, ${it.replaceFirstChar(Char::uppercase)}") }
      val list = mutableListOf<Int>().apply {
          add(3)
          add(1)
      }.also { println("built $it") }
      println(list.sorted())

      val evenSquares = generateSequence(1) { it + 1 }.map { it * it }.filter { it % 2 == 0 }
      println(evenSquares.take(5).toList())
      val fib = generateSequence(0 to 1) { (a, b) -> b to a + b }.map { it.first }
      println(fib.take(10).toList())
  }
  '''),
], [
  Q(('What is `it` inside `list.map { it * 2 }`?', 'Apa `it` di dalam `list.map { it * 2 }`?'),
    [('The single parameter of the lambda', 'Parameter tunggal lambda itu'), ('The list', 'List-nya'), ('A keyword for loops', 'Kata kunci untuk loop')], 0,
    ('Name it explicitly when the lambda grows.', 'Beri nama eksplisit ketika lambda-nya memanjang.')),
  Q(('What does `listOf(1, 2, 3).fold(0) { acc, x -> acc + x }` return?', 'Apa yang dikembalikan `listOf(1, 2, 3).fold(0) { acc, x -> acc + x }`?'),
    [('6', '6'), ('[1, 3, 6]', '[1, 3, 6]'), ('0', '0')], 0,
    ('sum() does the same here.', 'sum() melakukan hal yang sama di sini.')),
  Q(('When does `value?.let { … }` run its block?', 'Kapan `value?.let { … }` menjalankan bloknya?'),
    [('Only when value is not null', 'Hanya ketika value bukan null'), ('Always', 'Selalu'), ('Only when value is null', 'Hanya ketika value bernilai null')], 0,
    ('Inside, it is the non-null value.', 'Di dalamnya, it adalah nilai yang bukan null.')),
  Q(('Why can `generateSequence(1) { it + 1 }.take(5)` finish?', 'Mengapa `generateSequence(1) { it + 1 }.take(5)` bisa selesai?'),
    [('Sequences are lazy and compute only what is asked for', 'Sequence bersifat malas dan hanya menghitung yang diminta'), ('Kotlin limits it automatically', 'Kotlin membatasinya otomatis'), ('It does not finish', 'Tidak selesai')], 0,
    ('A list could not be infinite.', 'List tidak bisa tanpa akhir.')),
])
