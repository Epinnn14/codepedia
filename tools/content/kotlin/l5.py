import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'kotlin'

lesson(L, 'memory', ('Memory, references and copying', 'Memori, referensi, dan penyalinan'),
  ('References and the JVM heap, == versus ===, read-only versus immutable collections, copy for data classes as a shallow copy, defensive copies, the garbage collector, and AutoCloseable with use.',
   'Referensi dan heap JVM, == dibanding ===, koleksi hanya-baca dibanding immutable, copy untuk data class sebagai salinan dangkal, salinan defensif, garbage collector, dan AutoCloseable dengan use.'),
  30, [
  M('''
  ## References

  Objects live on the JVM heap and variables hold **references** to them. Assigning (`val b = a`) copies the reference, so changing a mutable object through `b` is visible through `a`. `==` compares values (via `equals`) and `===` checks whether two references point at the same object. Numbers and other primitives behave like values: assigning copies the number.
  ''', '''
  ## Referensi

  Objek tinggal di heap JVM dan variabel memegang **referensi** ke objek itu. Memberikan nilai (`val b = a`) menyalin referensinya, jadi mengubah objek yang bisa diubah lewat `b` terlihat lewat `a`. `==` membandingkan nilai (lewat `equals`) dan `===` memeriksa apakah dua referensi menunjuk ke objek yang sama. Bilangan dan primitif lain berperilaku seperti nilai: memberikannya berarti menyalin bilangannya.
  '''),
  D('names-objects'),
  R('''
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
  '''),
  M('''
  A `List<Int>` is a **read-only view**: you cannot change the list through it, but someone holding the `MutableList` still can. When a class must not be affected by later changes, store a copy (`toList()`).

  ## Shallow copies

  `copy()` on a data class creates a new object with the same property values, optionally changing some: `order.copy(qty = 5)`. It is a **shallow** copy: a property that refers to a mutable list still refers to the same list. Keep data classes immutable (`val` and read-only collections) and copying is always safe.
  ''', '''
  `List<Int>` adalah **tampilan hanya-baca**: kamu tidak bisa mengubah list lewat tampilan itu, tetapi pihak yang memegang `MutableList` tetap bisa. Ketika sebuah class tidak boleh terpengaruh perubahan berikutnya, simpan salinannya (`toList()`).

  ## Salinan dangkal

  `copy()` pada data class membuat objek baru dengan nilai property yang sama, dengan opsi mengubah sebagian: `order.copy(qty = 5)`. Itu salinan **dangkal**: property yang merujuk ke list yang bisa diubah tetap merujuk ke list yang sama. Jaga data class tetap immutable (`val` dan koleksi hanya-baca) maka menyalin selalu aman.
  '''),
  D('shallow-copy'),
  R('''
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
  '''),
  M('''
  ## Garbage collection and resources

  The JVM's **garbage collector** frees objects that are no longer reachable; you never free memory by hand, but you can keep objects alive by accident, for example in a static cache that only grows. Other resources (files, sockets, database connections) are not memory, so their classes implement `AutoCloseable` and should be closed promptly with `use { }`.
  ''', '''
  ## Garbage collection dan sumber daya

  **Garbage collector** milik JVM membebaskan objek yang sudah tidak bisa dijangkau; kamu tidak pernah membebaskan memori secara manual, tetapi kamu bisa membuat objek tetap hidup tanpa sengaja, misalnya di cache statis yang hanya terus membesar. Sumber daya lain (file, socket, koneksi database) bukan memori, jadi class-nya mengimplementasikan `AutoCloseable` dan sebaiknya segera ditutup dengan `use { }`.
  '''),
  R('''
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
  '''),
], [
  Q(('After `val b = a` where a is a MutableList, what does `b.add(1)` change?', 'Setelah `val b = a` dengan a sebuah MutableList, apa yang diubah `b.add(1)`?'),
    [('The one list both names refer to', 'Satu list yang dirujuk kedua nama'), ('Only b', 'Hanya b'), ('Nothing', 'Tidak ada')], 0,
    ('toMutableList() makes a copy.', 'toMutableList() membuat salinan.')),
  Q(('Is a `List<T>` guaranteed never to change?', 'Apakah `List<T>` dijamin tidak pernah berubah?'),
    [('No, it is a read-only view; the owner of a MutableList can still change it', 'Tidak, itu tampilan hanya-baca; pemilik MutableList masih bisa mengubahnya'), ('Yes', 'Ya'), ('Only for numbers', 'Hanya untuk bilangan')], 0,
    ('Store toList() copies when it matters.', 'Simpan salinan toList() ketika itu penting.')),
  Q(('What does `copy()` on a data class copy for a MutableList property?', 'Apa yang disalin `copy()` pada data class untuk property MutableList?'),
    [('The reference, so both share the list', 'Referensinya, jadi keduanya berbagi list'), ('A deep copy of the list', 'Salinan dalam dari list'), ('Nothing', 'Tidak ada')], 0,
    ('Use read-only properties to stay safe.', 'Pakai property hanya-baca agar tetap aman.')),
  Q(('What is `use { }` for?', 'Untuk apa `use { }`?'),
    [('Closing an AutoCloseable resource at the end of the block', 'Menutup sumber daya AutoCloseable di akhir blok'), ('Freeing memory', 'Membebaskan memori'), ('Importing a package', 'Mengimpor package')], 0,
    ('The garbage collector handles memory.', 'Garbage collector menangani memori.')),
])

lesson(L, 'concurrency', ('Coroutines and concurrency', 'Coroutine dan konkurensi'),
  ('Coroutines with runBlocking, launch and async, suspend functions and delay, structured concurrency with coroutineScope, Dispatchers, shared state with Mutex and atomics, channels, and Flow.',
   'Coroutine dengan runBlocking, launch, dan async, suspend function dan delay, structured concurrency dengan coroutineScope, Dispatchers, state bersama dengan Mutex dan atomic, channel, dan Flow.'),
  30, [
  M('''
  ## Coroutines

  Kotlin's answer to concurrency is **coroutines** (library `kotlinx.coroutines`): lightweight tasks that can pause without blocking a thread. A `suspend fun` may pause, for example in `delay(ms)` or a network call. `runBlocking { }` starts a coroutine world from `main`, `launch { }` starts a task that returns nothing, and `async { }` one that returns a `Deferred` whose `await()` gives the result. Tens of thousands of coroutines can run on a few threads.
  ''', '''
  ## Coroutine

  Jawaban Kotlin untuk konkurensi adalah **coroutine** (pustaka `kotlinx.coroutines`): task ringan yang bisa berhenti sejenak tanpa memblokir thread. `suspend fun` boleh berhenti sejenak, misalnya di `delay(ms)` atau panggilan jaringan. `runBlocking { }` memulai dunia coroutine dari `main`, `launch { }` memulai task yang tidak mengembalikan apa pun, dan `async { }` task yang mengembalikan `Deferred` yang `await()`-nya memberi hasilnya. Puluhan ribu coroutine bisa berjalan di beberapa thread saja.
  '''),
  D('event-loop'),
  R('''
  import kotlinx.coroutines.*

  suspend fun fetch(name: String, ms: Long): String {
      delay(ms) // pauses this coroutine, not the thread
      return "$name done"
  }

  fun main() = runBlocking {
      val start = System.currentTimeMillis()
      val a = async { fetch("prices", 300) }
      val b = async { fetch("stock", 300) }
      println("${a.await()}, ${b.await()}")
      println("both in parallel: ${System.currentTimeMillis() - start < 550}")

      val jobs = List(10_000) { i -> launch { delay(100); if (i == 9_999) println("last of 10000 coroutines") } }
      jobs.joinAll()
  }
  '''),
  M('''
  The two fetches wait at the same time, so the total is about 300 ms, not 600. `runBlocking` waits for every child coroutine before returning: that is **structured concurrency**. `coroutineScope { }` does the same inside a suspend function, and if one child fails, its siblings are cancelled.

  ## Shared state

  Coroutines on `Dispatchers.Default` really run in parallel on several threads, so shared mutable state needs protection: an `AtomicInteger` for a single counter, a `Mutex` with `withLock { }` for larger updates, or confinement to one coroutine. Plain JVM threads (`thread { }`) and `synchronized` also work in Kotlin.
  ''', '''
  Kedua fetch itu menunggu bersamaan, jadi totalnya sekitar 300 ms, bukan 600. `runBlocking` menunggu setiap coroutine anaknya sebelum kembali: itulah **structured concurrency**. `coroutineScope { }` melakukan hal yang sama di dalam suspend function, dan jika satu anak gagal, saudaranya dibatalkan.

  ## State bersama

  Coroutine di `Dispatchers.Default` benar-benar berjalan paralel di beberapa thread, jadi state bersama yang bisa diubah butuh perlindungan: `AtomicInteger` untuk satu penghitung, `Mutex` dengan `withLock { }` untuk pembaruan yang lebih besar, atau membatasinya ke satu coroutine. Thread JVM biasa (`thread { }`) dan `synchronized` juga bekerja di Kotlin.
  '''),
  R('''
  import kotlinx.coroutines.*
  import kotlinx.coroutines.sync.Mutex
  import kotlinx.coroutines.sync.withLock
  import java.util.concurrent.atomic.AtomicInteger

  fun main() = runBlocking {
      var unsafe = 0
      val atomic = AtomicInteger()
      var guarded = 0
      val mutex = Mutex()
      coroutineScope {
          repeat(100) {
              launch(Dispatchers.Default) {
                  repeat(1_000) {
                      unsafe++
                      atomic.incrementAndGet()
                      mutex.withLock { guarded++ }
                  }
              }
          }
      }
      println("atomic ${atomic.get()} guarded $guarded unsafe<=100000 ${unsafe <= 100_000}")
  }
  '''),
  M('''
  `unsafe++` is a read, an add and a write; two threads can interleave and lose updates, so its final value is usually below 100,000 and changes from run to run. The atomic and the mutex-protected counters are always exact.

  ## Channels and Flow

  A `Channel` passes values between coroutines, like a queue with suspending `send` and `receive`. A `Flow` is a cold, asynchronous sequence: `flow { emit(x) }` produces values when collected, and operators such as `map`, `filter` and `take` work as on sequences.
  ''', '''
  `unsafe++` terdiri dari baca, tambah, dan tulis; dua thread bisa saling menyela dan kehilangan pembaruan, jadi nilai akhirnya biasanya di bawah 100.000 dan berubah dari satu jalan ke jalan berikutnya. Penghitung atomic dan yang dilindungi mutex selalu tepat.

  ## Channel dan Flow

  `Channel` mengoper nilai antar coroutine, seperti antrean dengan `send` dan `receive` yang bisa berhenti sejenak. `Flow` adalah deret asinkron yang dingin: `flow { emit(x) }` menghasilkan nilai ketika dikumpulkan, dan operator seperti `map`, `filter`, dan `take` bekerja seperti pada sequence.
  '''),
  R('''
  import kotlinx.coroutines.*
  import kotlinx.coroutines.channels.Channel
  import kotlinx.coroutines.flow.*

  fun ticks(): Flow<Int> = flow {
      var n = 0
      while (true) {
          delay(10)
          emit(++n)
      }
  }

  fun main() = runBlocking {
      val jobs = Channel<String>()
      launch {
          for (file in listOf("a.jpg", "b.jpg", "c.jpg")) jobs.send(file)
          jobs.close()
      }
      for (file in jobs) println("resize $file")

      println(ticks().map { it * it }.filter { it % 2 == 1 }.take(3).toList())
  }
  '''),
], [
  Q(('What does `delay(100)` do in a coroutine?', 'Apa yang dilakukan `delay(100)` di dalam coroutine?'),
    [('Pauses the coroutine without blocking the thread', 'Menghentikan coroutine sejenak tanpa memblokir thread'), ('Blocks the thread', 'Memblokir thread'), ('Starts a new thread', 'Memulai thread baru')], 0,
    ('Thread.sleep would block.', 'Thread.sleep akan memblokir.')),
  Q(('What is the difference between `launch` and `async`?', 'Apa beda `launch` dan `async`?'),
    [('async returns a Deferred with a result; launch returns a Job', 'async mengembalikan Deferred dengan hasil; launch mengembalikan Job'), ('None', 'Tidak ada'), ('launch runs on another computer', 'launch berjalan di komputer lain')], 0,
    ('await() reads the result.', 'await() membaca hasilnya.')),
  Q(('What does structured concurrency guarantee?', 'Apa yang dijamin structured concurrency?'),
    [('A scope waits for its child coroutines, and a failure cancels the siblings', 'Sebuah scope menunggu coroutine anaknya, dan kegagalan membatalkan saudaranya'), ('Coroutines run in order', 'Coroutine berjalan berurutan'), ('Nothing', 'Tidak ada')], 0,
    ('No coroutine is leaked.', 'Tidak ada coroutine yang bocor.')),
  Q(('How do you make `counter++` safe across coroutines on Dispatchers.Default?', 'Bagaimana membuat `counter++` aman antar coroutine di Dispatchers.Default?'),
    [('Use an AtomicInteger or a Mutex', 'Pakai AtomicInteger atau Mutex'), ('Use var instead of val', 'Pakai var alih-alih val'), ('It is always safe', 'Selalu aman')], 0,
    ('They run on several threads.', 'Mereka berjalan di beberapa thread.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('Unit tests with kotlin.test and JUnit 5, assertEquals and assertFailsWith, parameterised tests, a small check helper, require and check as runtime assertions, and debugging tools.',
   'Unit test dengan kotlin.test dan JUnit 5, assertEquals dan assertFailsWith, tes berparameter, fungsi bantu pemeriksa kecil, require dan check sebagai assertion saat berjalan, dan perkakas debugging.'),
  25, [
  M('''
  ## Unit tests

  Kotlin projects test with **kotlin.test** on top of JUnit 5 (or Kotest). A test is a function annotated `@Test` in `src/test/kotlin`; `assertEquals(expected, actual)` compares and prints both values on failure, and `assertFailsWith<SomeException> { … }` checks that code throws. `./gradlew test` runs them all.
  ''', '''
  ## Unit test

  Proyek Kotlin menguji dengan **kotlin.test** di atas JUnit 5 (atau Kotest). Sebuah tes adalah fungsi beranotasi `@Test` di `src/test/kotlin`; `assertEquals(harapan, hasil)` membandingkan dan mencetak kedua nilai saat gagal, dan `assertFailsWith<SomeException> { … }` memeriksa bahwa kodenya melempar exception. `./gradlew test` menjalankan semuanya.
  '''),
  S('''
  import kotlin.test.Test
  import kotlin.test.assertEquals
  import kotlin.test.assertFailsWith

  class PricesTest {
      @Test
      fun tenPercent() = assertEquals(45_000, discount(50_000, 10))

      @Test
      fun manyCases() {
          for ((price, percent, expected) in listOf(Triple(1000, 0, 1000), Triple(999, 50, 500))) {
              assertEquals(expected, discount(price, percent), "discount($price, $percent)")
          }
      }

      @Test
      fun negativePercentThrows() {
          assertFailsWith<IllegalArgumentException> { discount(100, -5) }
      }
  }
  '''),
  S('''
  $ ./gradlew test
  BUILD SUCCESSFUL: 3 tests completed, 0 failed
  ''', 'text'),
  M('''
  ## A check helper

  The core of a test framework is small: compare, and on failure print both values. Kotlin's reified type parameters are not needed for this; a generic function with `==` is enough.
  ''', '''
  ## Fungsi bantu pemeriksa

  Inti framework tes itu kecil: bandingkan, dan saat gagal cetak kedua nilai. Parameter tipe reified milik Kotlin tidak dibutuhkan untuk ini; fungsi generik dengan `==` sudah cukup.
  '''),
  R('''
  fun discount(price: Int, percent: Int): Int = price - price * percent / 100

  fun initials(name: String) = name.split(" ").filter { it.isNotEmpty() }.joinToString("") { "${it[0]}." }

  var run = 0
  var failed = 0

  fun <T> check(name: String, got: T, want: T) {
      run++
      if (got != want) {
          failed++
          println("FAIL $name: got $got, want $want")
      }
  }

  fun main() {
      check("10% off", discount(50_000, 10), 45_000)
      check("half of 999", discount(999, 50), 499)
      check("initials", initials("budi santoso"), "B.S.")
      check("one word", initials("Ana"), "A.")
      println("$run run, $failed failed")
  }
  '''),
  M('''
  Two checks fail for different reasons. `discount(999, 50)` is `500`, because `999 * 50 / 100` rounds the **discount** down to 499, so the expectation was wrong. `initials("budi santoso")` copies the letters as they are, so the **code** needs `uppercaseChar()`. Printing both values tells you which to fix.

  ## Runtime assertions and debugging

  - `require` checks arguments and `check` checks state while the program runs; both are always on, unlike Java's `assert`.
  - IntelliJ IDEA and Android Studio have breakpoints, a coroutine-aware debugger and evaluate-expression.
  - Read a stack trace from the top: the exception and message, then the first line in your own code.
  - **detekt** and **ktlint** find style problems and common bugs before the code runs.
  ''', '''
  Dua pemeriksaan gagal dengan alasan berbeda. `discount(999, 50)` bernilai `500`, karena `999 * 50 / 100` membulatkan **potongannya** ke bawah menjadi 499, jadi harapannya yang salah. `initials("budi santoso")` menyalin huruf apa adanya, jadi **kodenya** butuh `uppercaseChar()`. Mencetak kedua nilai memberi tahu mana yang harus diperbaiki.

  ## Assertion saat berjalan dan debugging

  - `require` memeriksa argumen dan `check` memeriksa state ketika program berjalan; keduanya selalu menyala, tidak seperti `assert` di Java.
  - IntelliJ IDEA dan Android Studio punya breakpoint, debugger yang memahami coroutine, dan evaluate-expression.
  - Baca stack trace dari atas: exception dan pesannya, lalu baris pertama yang ada di kodemu sendiri.
  - **detekt** dan **ktlint** menemukan masalah gaya dan bug yang umum sebelum kode berjalan.
  '''),
  R('''
  fun average(values: List<Int>): Double {
      require(values.isNotEmpty()) { "average needs at least one value" }
      return values.average()
  }

  class Stack {
      private val items = ArrayDeque<Int>()
      fun push(x: Int) = items.addLast(x)
      fun pop(): Int {
          check(items.isNotEmpty()) { "pop on an empty stack" }
          return items.removeLast()
      }
  }

  fun main() {
      println(average(listOf(2, 4, 9)))
      val s = Stack()
      s.push(1)
      println(s.pop())
      println(runCatching { s.pop() }.exceptionOrNull())
      println(average(emptyList()))
  }
  '''),
], [
  Q(('What is the order of arguments in `assertEquals`?', 'Bagaimana urutan argumen di `assertEquals`?'),
    [('Expected first, then actual', 'Harapan dulu, lalu hasil'), ('Actual first', 'Hasil dulu'), ('It does not matter', 'Tidak berpengaruh')], 0,
    ('Swapping them makes failure messages misleading.', 'Menukarnya membuat pesan kegagalan menyesatkan.')),
  Q(('How do you test that code throws IllegalArgumentException?', 'Bagaimana menguji bahwa kode melempar IllegalArgumentException?'),
    [('`assertFailsWith<IllegalArgumentException> { … }`', '`assertFailsWith<IllegalArgumentException> { … }`'), ('try/catch and println', 'try/catch dan println'), ('You cannot', 'Tidak bisa')], 0,
    ('It also returns the exception.', 'Ia juga mengembalikan exception-nya.')),
  Q(('Are `require` and `check` turned off in production?', 'Apakah `require` dan `check` dimatikan di produksi?'),
    [('No, they always run', 'Tidak, keduanya selalu berjalan'), ('Yes', 'Ya'), ('Only check', 'Hanya check')], 0,
    ('Java\'s assert needs -ea to run.', 'assert di Java butuh -ea agar berjalan.')),
  Q(('A check fails. What can be wrong?', 'Sebuah pemeriksaan gagal. Apa yang mungkin salah?'),
    [('The code or the expectation', 'Kodenya atau harapannya'), ('Only the code', 'Hanya kodenya'), ('Only the compiler', 'Hanya compiler-nya')], 0,
    ('Read both values to decide.', 'Baca kedua nilai untuk memutuskan.')),
])

lesson(L, 'idioms', ('Idioms and style', 'Idiom dan gaya'),
  ('val over var, data classes and copy, null safety with ?. ?: and let, when and sealed types, extension functions, named and default arguments, scope functions used sparingly, naming conventions, and ktlint.',
   'val alih-alih var, data class dan copy, null safety dengan ?. ?: dan let, when dan sealed type, extension function, argumen bernama dan bawaan, scope function secukupnya, konvensi penamaan, dan ktlint.'),
  25, [
  M('''
  ## Kotlin in a few rules

  - `val` by default, read-only collections by default; `var` and `Mutable…` only where state really changes.
  - Data classes for values, `copy` to "change" them; sealed types and `when` for closed sets of cases.
  - `?.`, `?:` and `?.let` instead of `!!` and nested null checks.
  - Default and named arguments instead of overloads and builders.
  - Collection functions over index loops; extension functions for small helpers that read naturally.
  ''', '''
  ## Kotlin dalam beberapa aturan

  - `val` sebagai bawaan, koleksi hanya-baca sebagai bawaan; `var` dan `Mutable…` hanya di tempat yang state-nya memang berubah.
  - Data class untuk nilai, `copy` untuk "mengubahnya"; sealed type dan `when` untuk himpunan kasus yang tertutup.
  - `?.`, `?:`, dan `?.let` alih-alih `!!` dan pemeriksaan null bersarang.
  - Argumen bawaan dan bernama alih-alih overload dan builder.
  - Fungsi koleksi alih-alih loop indeks; extension function untuk fungsi bantu kecil yang terbaca alami.
  '''),
  R('''
  enum class CupSize(val price: Int) { SMALL(15_000), MEDIUM(20_000), LARGE(26_000) }

  data class Coffee(val size: CupSize = CupSize.MEDIUM, val extraShot: Boolean = false, val note: String? = null) {
      val price get() = size.price + if (extraShot) 6_000 else 0
  }

  data class Address(val city: String)
  data class Customer(val name: String, val address: Address?)

  fun main() {
      val order = Coffee(extraShot = true)
      val big = order.copy(size = CupSize.LARGE)
      println("${order.size} ${order.price} | ${big.size} ${big.price}")
      println(order.note ?: "no note")
      val guest: Customer? = null
      println(guest?.address?.city ?: "unknown city")
      Customer("Sari", Address("Bandung")).address?.let { println("ship to ${it.city}") }
  }
  '''),
  M('''
  ## Before and after

  The same logic written two ways: the first uses nullable strings, `!!` and nested `if`s; the second uses a sealed interface, `when` and an extension function.
  ''', '''
  ## Sebelum dan sesudah

  Logika yang sama ditulis dengan dua cara: yang pertama memakai string nullable, `!!`, dan `if` bersarang; yang kedua memakai sealed interface, `when`, dan extension function.
  '''),
  R('''
  // Before
  fun labelOld(status: String?, customer: String?): String {
      if (status != null) {
          if (status == "paid") {
              return "Lunas: " + customer!!
          } else {
              if (status == "pending") return "Menunggu"
          }
      }
      return "Tidak dikenal"
  }

  // After
  sealed interface Status {
      data class Paid(val customer: String) : Status
      data object Pending : Status
  }

  fun Status?.label(): String = when (this) {
      is Status.Paid -> "Lunas: $customer"
      Status.Pending -> "Menunggu"
      null -> "Tidak dikenal"
  }

  fun main() {
      println("${labelOld("paid", "Sari")} | ${Status.Paid("Sari").label()}")
      println("${labelOld(null, null)} | ${null.label()}")
      println(Status.Pending.label())

      val numbers = listOf(4, 7, 10, 3)
      var total = 0
      for (i in 0 until numbers.size) if (numbers[i] % 2 == 0) total += numbers[i] // index loop
      println("$total ${numbers.filter { it % 2 == 0 }.sum()}")                     // idiomatic
  }
  '''),
  M('''
  ## Naming and tools

  - `PascalCase` for classes and objects, `camelCase` for functions, properties and variables, `UPPER_SNAKE_CASE` for `const val` and enum entries in many codebases; packages in lower case.
  - Four-space indentation, trailing commas in multi-line lists, expression bodies for one-line functions.
  - Let **ktlint** or the IntelliJ formatter settle formatting, and **detekt** report code smells, in CI.
  - Scope functions (`let`, `apply`, `also`, `run`, `with`) are useful, but chaining several makes code hard to read; prefer a plain local variable when in doubt.
  ''', '''
  ## Penamaan dan perkakas

  - `PascalCase` untuk class dan object, `camelCase` untuk fungsi, property, dan variabel, `UPPER_SNAKE_CASE` untuk `const val` dan entri enum di banyak basis kode; package dengan huruf kecil.
  - Indentasi empat spasi, koma di akhir list banyak baris, badan ekspresi untuk fungsi satu baris.
  - Biarkan **ktlint** atau formatter IntelliJ menyelesaikan urusan format, dan **detekt** melaporkan code smell, di CI.
  - Scope function (`let`, `apply`, `also`, `run`, `with`) berguna, tetapi merangkai beberapa sekaligus membuat kode sulit dibaca; utamakan variabel lokal biasa jika ragu.
  '''),
], [
  Q(('Which should be your default for local variables?', 'Mana yang sebaiknya menjadi bawaan untuk variabel lokal?'),
    [('val', 'val'), ('var', 'var'), ('lateinit var', 'lateinit var')], 0,
    ('Use var only when the value changes.', 'Pakai var hanya ketika nilainya berubah.')),
  Q(('What is a better choice than `customer!!`?', 'Apa pilihan yang lebih baik daripada `customer!!`?'),
    [('`?.`, `?:` or a type that cannot be null', '`?.`, `?:`, atau tipe yang tidak bisa null'), ('Two `!!`', 'Dua `!!`'), ('A try/catch around it', 'try/catch di sekitarnya')], 0,
    ('!! throws NullPointerException.', '!! melempar NullPointerException.')),
  Q(('How do you "change" a field of a data class value?', 'Bagaimana "mengubah" field dari nilai data class?'),
    [('`value.copy(field = new)`', '`value.copy(field = new)`'), ('`value.field = new` on a val property', '`value.field = new` pada property val'), ('You cannot', 'Tidak bisa')], 0,
    ('copy returns a new object.', 'copy mengembalikan objek baru.')),
  Q(('Which naming fits a Kotlin function?', 'Penamaan mana yang cocok untuk fungsi Kotlin?'),
    [('`totalPrice`', '`totalPrice`'), ('`TotalPrice`', '`TotalPrice`'), ('`total_price`', '`total_price`')], 0,
    ('Classes use PascalCase.', 'Class memakai PascalCase.')),
])
