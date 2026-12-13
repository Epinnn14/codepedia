import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'kotlin'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('Reading lines with readln and readlnOrNull, generateSequence over lines, split and toIntOrNull, format for aligned output, System.err, and buildString for long output.',
   'Membaca baris dengan readln dan readlnOrNull, generateSequence atas baris, split dan toIntOrNull, format untuk output yang rata, System.err, dan buildString untuk output panjang.'),
  20, [
  M('''
  ## Reading input

  `readln()` returns the next line of standard input without its newline and throws at the end of input; `readlnOrNull()` returns `null` there instead, so `while (true) { val line = readlnOrNull() ?: break … }` reads every line. `generateSequence(::readlnOrNull)` turns the lines into a sequence you can process with `map` and `filter`. `split(" ")` gives words, and `toInt()` or `toIntOrNull()` converts them.
  ''', '''
  ## Membaca input

  `readln()` mengembalikan baris berikutnya dari standard input tanpa baris barunya dan melempar exception di akhir input; `readlnOrNull()` justru mengembalikan `null` di sana, jadi `while (true) { val line = readlnOrNull() ?: break … }` membaca setiap baris. `generateSequence(::readlnOrNull)` mengubah baris-baris itu menjadi sequence yang bisa diolah dengan `map` dan `filter`. `split(" ")` memberi kata, dan `toInt()` atau `toIntOrNull()` mengubahnya.
  '''),
  R('''
  fun main() {
      val (name, age) = readln().split(" ")
      println("$name will be ${age.toInt() + 1} next year")

      for (line in generateSequence(::readlnOrNull)) {
          val numbers = line.split(" ").map { it.toDoubleOrNull() ?: 0.0 }
          println("sum ${numbers.sum()}")
      }
  }
  ''', stdin='Sari 24\n1.5 2.25\n3 x\n'),
  M('''
  `val (name, age) = list` is a **destructuring declaration**: it takes the first two elements. The last line shows the danger of hiding bad input: `?: 0.0` turns `x` into zero and the sum looks fine.

  ## Validating input

  For line-oriented input, check every line and report problems instead of crashing or guessing. `toIntOrNull()` returns `null` for anything that is not a whole number (it accepts a leading `-` or `+` but no spaces), so `?:` or an `if` handles both cases in one place.
  ''', '''
  `val (name, age) = list` adalah **destructuring declaration**: ia mengambil dua elemen pertama. Baris terakhir menunjukkan bahayanya menyembunyikan input yang buruk: `?: 0.0` mengubah `x` menjadi nol dan jumlahnya tampak baik-baik saja.

  ## Memvalidasi input

  Untuk input per baris, periksa setiap baris dan laporkan masalahnya alih-alih crash atau menebak. `toIntOrNull()` mengembalikan `null` untuk apa pun yang bukan bilangan bulat (ia menerima `-` atau `+` di depan tetapi tidak menerima spasi), jadi `?:` atau `if` menangani kedua kasus di satu tempat.
  '''),
  R('''
  fun main() {
      var n = 0
      var sum = 0L
      while (true) {
          val line = readlnOrNull() ?: break
          n++
          val value = line.toIntOrNull()
          when {
              line.isEmpty() -> println("$n: empty")
              value == null -> println("$n: bad \\"$line\\"")
              else -> {
                  sum += value
                  println("$n: ok $value")
              }
          }
      }
      println("sum $sum")
      println(listOf(" 5", "+7", "1_000", "2147483648").map { it.toIntOrNull() })
  }
  ''', stdin='21\n12abc\n\n-4\n'),
  M('''
  `when` without an argument works like an `if`/`else if` chain (lesson 6). Note that `"2147483648"` does not fit an `Int`, so `toIntOrNull` returns `null`; use `toLongOrNull` for larger numbers.

  ## Writing output

  `println` and `print` write to standard output; `System.err.println` writes to standard error, which stays visible when output is redirected. `"%-8s%3d %8d".format(…)` builds aligned columns: a number is the width and `-` left-aligns. For long output, `buildString` or `joinToString("\\n")` collects the lines and prints once.
  ''', '''
  `when` tanpa argumen bekerja seperti rantai `if`/`else if` (pelajaran 6). Perhatikan bahwa `"2147483648"` tidak muat di `Int`, jadi `toIntOrNull` mengembalikan `null`; pakai `toLongOrNull` untuk bilangan yang lebih besar.

  ## Menulis output

  `println` dan `print` menulis ke standard output; `System.err.println` menulis ke standard error, yang tetap terlihat ketika output dialihkan. `"%-8s%3d %8d".format(…)` membangun kolom yang rata: bilangan adalah lebarnya dan `-` meratakan ke kiri. Untuk output panjang, `buildString` atau `joinToString("\\n")` mengumpulkan baris lalu mencetaknya sekali.
  '''),
  R('''
  fun main() {
      val items = listOf(Triple("tea", 2, 5000), Triple("cake", 1, 18000), Triple("rice", 10, 12500))
      val rows = items.map { (name, qty, price) -> "%-8s%3d %8d".format(name, qty, qty * price) }
      val grand = items.sumOf { (_, qty, price) -> qty * price }
      println(rows.joinToString("\\n"))
      println("-".repeat(20))
      println("%-12s%8d".format("TOTAL", grand))
      System.err.println("report printed")
  }
  '''),
], [
  Q(('What does `readlnOrNull()` return at the end of input?', 'Apa yang dikembalikan `readlnOrNull()` di akhir input?'),
    [('null', 'null'), ('An empty string', 'String kosong'), ('It throws', 'Ia melempar exception')], 0,
    ('readln() throws instead.', 'readln() justru melempar exception.')),
  Q(('What is `" 5".toIntOrNull()`?', 'Berapa `" 5".toIntOrNull()`?'),
    [('null', 'null'), ('5', '5'), ('0', '0')], 0,
    ('Spaces are not allowed; trim first.', 'Spasi tidak diizinkan; trim dulu.')),
  Q(('What does `val (a, b) = "x y".split(" ")` do?', 'Apa yang dilakukan `val (a, b) = "x y".split(" ")`?'),
    [('Puts "x" in a and "y" in b', 'Menaruh "x" di a dan "y" di b'), ('Creates a pair', 'Membuat pair'), ('A syntax error', 'Error sintaks')], 0,
    ('It uses component1() and component2().', 'Ia memakai component1() dan component2().')),
  Q(('Where should error messages for the user go?', 'Ke mana pesan error untuk pengguna sebaiknya ditulis?'),
    [('System.err', 'System.err'), ('println', 'println'), ('A comment', 'Komentar')], 0,
    ('They stay visible when output is redirected.', 'Pesannya tetap terlihat ketika output dialihkan.')),
])

lesson(L, 'conditionals', ('Conditionals', 'Percabangan'),
  ('if and else as expressions, when with values, ranges, types and conditions, smart casts with is, exhaustive when over enums and sealed types, and early returns.',
   'if dan else sebagai ekspresi, when dengan nilai, range, tipe, dan kondisi, smart cast dengan is, when yang lengkap atas enum dan sealed type, dan return lebih awal.'),
  20, [
  M('''
  ## if as an expression

  `if (condition) … else if … else …` picks a branch, and because it is an **expression** its result can be assigned or returned directly. Conditions must be `Boolean`: an `Int` or a `String` is never treated as true or false. Returning early from a function keeps the main path flat.
  ''', '''
  ## if sebagai ekspresi

  `if (kondisi) … else if … else …` memilih sebuah cabang, dan karena ia adalah **ekspresi**, hasilnya bisa langsung diberikan ke variabel atau dikembalikan. Kondisi harus `Boolean`: `Int` atau `String` tidak pernah dianggap true atau false. Return lebih awal dari fungsi menjaga jalur utamanya tetap datar.
  '''),
  R('''
  import kotlin.math.ceil

  fun shippingFee(kg: Double, abroad: Boolean): Int {
      if (kg <= 0) return 0
      if (abroad) return 50_000 + ceil(kg).toInt() * 80_000
      return if (kg <= 1) 9_000 else 9_000 + ceil(kg - 1).toInt() * 4_000
  }

  fun main() {
      println("${shippingFee(0.5, false)} ${shippingFee(2.3, false)} ${shippingFee(9.5, true)}")
      val stock = 0
      val label = if (stock > 0) "in stock" else "sold out"
      println(label)
  }
  '''),
  M('''
  ## when

  `when` replaces `switch` and long `if` chains. With an argument it compares the value against each branch: constants, several values separated by commas, ranges with `in`, and types with `is`. Without an argument each branch is a condition. `when` is also an expression; when its result is used, an `else` branch is required unless the compiler can prove every case is covered.
  ''', '''
  ## when

  `when` menggantikan `switch` dan rantai `if` yang panjang. Dengan argumen, ia membandingkan nilainya dengan setiap cabang: konstanta, beberapa nilai yang dipisah koma, range dengan `in`, dan tipe dengan `is`. Tanpa argumen setiap cabang adalah kondisi. `when` juga ekspresi; ketika hasilnya dipakai, cabang `else` wajib ada kecuali compiler bisa membuktikan semua kasus sudah tercakup.
  '''),
  R('''
  fun grade(score: Int): String = when (score) {
      in 85..100 -> "A"
      in 70..84 -> "B"
      in 55..69 -> "C"
      in 0..54 -> "D"
      else -> "invalid"
  }

  fun dayType(day: String) = when (day) {
      "sat", "sun" -> "weekend"
      "mon", "tue", "wed", "thu", "fri" -> "weekday"
      else -> "unknown"
  }

  fun describe(value: Any?): String = when (value) {
      null -> "nothing"
      is Int -> if (value < 0) "negative int" else "int, next is ${value + 1}"
      is String -> "text of length ${value.length}"
      is List<*> -> "list of ${value.size}"
      else -> "something else"
  }

  fun main() {
      println(listOf(90, 70, 54, 101).map(::grade))
      println("${dayType("sat")} ${dayType("tue")} ${dayType("holiday")}")
      println(listOf(null, 5, -2, "hi", listOf(1, 2), 2.5).map(::describe))
  }
  '''),
  M('''
  After `is Int ->` the compiler knows `value` is an `Int` in that branch, so `value + 1` works without a cast: a **smart cast**.

  ## Exhaustive when

  When `when` covers an `enum` or a `sealed` type (lesson 12), the compiler checks that every case is handled, so no `else` is needed. Adding a new case later turns every incomplete `when` into a compile error, which is exactly what you want.
  ''', '''
  Setelah `is Int ->` compiler tahu bahwa `value` adalah `Int` di cabang itu, jadi `value + 1` bisa dipakai tanpa cast: **smart cast**.

  ## when yang lengkap

  Ketika `when` mencakup `enum` atau tipe `sealed` (pelajaran 12), compiler memeriksa bahwa setiap kasus sudah ditangani, jadi `else` tidak dibutuhkan. Menambahkan kasus baru nanti mengubah setiap `when` yang belum lengkap menjadi error kompilasi, persis yang kamu inginkan.
  '''),
  R('''
  enum class Size { SMALL, MEDIUM, LARGE }

  fun price(size: Size): Int = when (size) {
      Size.SMALL -> 15_000
      Size.MEDIUM -> 20_000
      Size.LARGE -> 26_000
  }

  fun main() {
      for (s in Size.entries) println("$s ${price(s)}")
      println(Size.valueOf("LARGE").ordinal)
      val input = "huge"
      val size = Size.entries.find { it.name == input.uppercase() }
      println(size ?: "unknown size $input")
  }
  '''),
], [
  Q(('Can you write `if (count) …` when count is an Int?', 'Bisakah menulis `if (count) …` ketika count adalah Int?'),
    [('No, the condition must be a Boolean', 'Tidak, kondisinya harus Boolean'), ('Yes, 0 is false', 'Ya, 0 adalah false'), ('Only for Long', 'Hanya untuk Long')], 0,
    ('Write if (count > 0).', 'Tulis if (count > 0).')),
  Q(('What does `when (x) { in 1..5 -> … }` check?', 'Apa yang diperiksa `when (x) { in 1..5 -> … }`?'),
    [('Whether x lies in the range 1 to 5', 'Apakah x berada di rentang 1 sampai 5'), ('Whether x equals the range', 'Apakah x sama dengan range'), ('Nothing', 'Tidak ada')], 0,
    ('!in checks the opposite.', '!in memeriksa kebalikannya.')),
  Q(('What is a smart cast?', 'Apa itu smart cast?'),
    [('After an is check, the value is treated as that type automatically', 'Setelah pemeriksaan is, nilainya otomatis diperlakukan sebagai tipe itu'), ('A cast that never fails', 'Cast yang tidak pernah gagal'), ('A conversion between numbers', 'Konversi antar bilangan')], 0,
    ('It also works after null checks.', 'Ia juga bekerja setelah pemeriksaan null.')),
  Q(('Why does a `when` over an enum need no else?', 'Mengapa `when` atas enum tidak butuh else?'),
    [('The compiler checks that every case is covered', 'Compiler memeriksa bahwa setiap kasus tercakup'), ('else is never allowed', 'else tidak pernah diizinkan'), ('Enums cannot be compared', 'Enum tidak bisa dibandingkan')], 0,
    ('Sealed types work the same way.', 'Tipe sealed bekerja dengan cara yang sama.')),
])

lesson(L, 'loops', ('Loops', 'Perulangan'),
  ('for over ranges and collections, withIndex, repeat, while and do-while, break and continue with labels, and collection functions as loops.',
   'for atas range dan koleksi, withIndex, repeat, while dan do-while, break dan continue dengan label, dan fungsi koleksi sebagai pengganti loop.'),
  20, [
  M('''
  ## for

  Kotlin's `for` iterates over anything iterable: ranges (`1..n`, `0 until n`, `n downTo 1 step 2`), lists, maps and strings. `withIndex()` or `forEachIndexed` gives the position too, and `repeat(n) { }` runs a block n times. There is no C-style `for (i = 0; …; i++)`.
  ''', '''
  ## for

  `for` di Kotlin beriterasi atas apa pun yang bisa diiterasi: range (`1..n`, `0 until n`, `n downTo 1 step 2`), list, map, dan string. `withIndex()` atau `forEachIndexed` juga memberi posisinya, dan `repeat(n) { }` menjalankan sebuah blok sebanyak n kali. Tidak ada `for (i = 0; …; i++)` gaya C.
  '''),
  R('''
  fun main() {
      for (row in 1..3) {
          for (col in 1..3) print("%4d".format(row * col))
          println()
      }
      for (i in 10 downTo 1 step 3) print("$i ")
      println()
      val prices = mapOf("tea" to 5000, "cake" to 18000)
      for ((item, price) in prices) println("$item costs $price")
      for ((i, letter) in listOf("a", "b", "c").withIndex()) print("$i:$letter ")
      println()
      repeat(3) { print("hip ") }
      println("hooray")
  }
  '''),
  M('''
  ## while and do-while

  `while (condition)` repeats while the condition is true and may run zero times; `do { … } while (condition)` always runs at least once. Use them when the number of iterations is not known in advance.
  ''', '''
  ## while dan do-while

  `while (kondisi)` mengulang selama kondisinya true dan bisa berjalan nol kali; `do { … } while (kondisi)` selalu berjalan setidaknya sekali. Pakai keduanya ketika jumlah iterasi tidak diketahui sebelumnya.
  '''),
  R('''
  fun main() {
      var n = 27L
      var steps = 0
      while (n != 1L) {
          n = if (n % 2 == 0L) n / 2 else 3 * n + 1
          steps++
      }
      println("collatz steps: $steps")

      var tries = 0
      do {
          tries++
      } while (tries < 0)
      println("do-while ran $tries time")
  }
  '''),
  M('''
  ## break, continue and labels

  `continue` skips to the next iteration and `break` leaves the loop. A **label** such as `outer@` before a loop lets `break@outer` leave several nested loops at once. Inside `forEach { }` a plain `return@forEach` only skips the current element; for real early exits, a `for` loop or `find`, `any` and `first` are clearer.
  ''', '''
  ## break, continue, dan label

  `continue` melompat ke iterasi berikutnya dan `break` keluar dari loop. **Label** seperti `outer@` di depan loop membuat `break@outer` bisa keluar dari beberapa loop bersarang sekaligus. Di dalam `forEach { }`, `return@forEach` biasa hanya melewati elemen saat ini; untuk keluar lebih awal yang sungguhan, loop `for` atau `find`, `any`, dan `first` lebih jelas.
  '''),
  R('''
  fun main() {
      val grid = listOf(listOf(3, 8, 1), listOf(9, 4, 7), listOf(2, 6, 5))
      val target = 4
      outer@ for ((r, row) in grid.withIndex()) {
          for ((c, value) in row.withIndex()) {
              if (value == target) {
                  println("found $target at row $r, column $c")
                  break@outer
              }
          }
      }

      val odd = mutableListOf<Int>()
      for (n in 1..10) {
          if (n % 2 == 0) continue
          if (n > 7) break
          odd += n
      }
      println(odd)
      println((1..10).filter { it % 2 == 1 }.takeWhile { it <= 7 })
  }
  '''),
], [
  Q(('Which loop prints 0, 1, 2?', 'Loop mana yang mencetak 0, 1, 2?'),
    [('`for (i in 0 until 3)`', '`for (i in 0 until 3)`'), ('`for (i in 0..3)`', '`for (i in 0..3)`'), ('`for (i in 1..3)`', '`for (i in 1..3)`')], 0,
    ('0..3 also includes 3.', '0..3 juga mencakup 3.')),
  Q(('What does `break@outer` do?', 'Apa yang dilakukan `break@outer`?'),
    [('Leaves the loop labelled outer@', 'Keluar dari loop yang diberi label outer@'), ('Breaks the program', 'Menghentikan program'), ('Skips one iteration', 'Melewati satu iterasi')], 0,
    ('continue@outer also exists.', 'continue@outer juga ada.')),
  Q(('How many times does `do { } while (false)` run its body?', 'Berapa kali `do { } while (false)` menjalankan isinya?'),
    [('Once', 'Sekali'), ('Zero times', 'Nol kali'), ('Forever', 'Selamanya')], 0,
    ('The condition is checked after the body.', 'Kondisinya diperiksa setelah isinya.')),
  Q(('How do you get index and value in a for loop?', 'Bagaimana mendapatkan indeks dan nilai di loop for?'),
    [('`for ((i, v) in list.withIndex())`', '`for ((i, v) in list.withIndex())`'), ('`for (i, v in list)`', '`for (i, v in list)`'), ('`for (v in list) i++`', '`for (v in list) i++`')], 0,
    ('withIndex gives IndexedValue pairs.', 'withIndex memberi pasangan IndexedValue.')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('Declaring functions, expression bodies, default and named arguments, vararg, Unit and Nothing, extension functions, local and recursive functions, and tailrec.',
   'Mendeklarasikan fungsi, badan ekspresi, argumen bawaan dan bernama, vararg, Unit dan Nothing, extension function, fungsi lokal dan rekursif, dan tailrec.'),
  25, [
  M('''
  ## Declaring functions

  `fun name(param: Type): ReturnType { … }` declares a function; parameter types are required. A one-expression function can use `=`: `fun square(x: Int) = x * x`, and the return type is inferred. Parameters can have **default values**, callers can pass **named arguments** in any order, and `vararg` accepts any number of values. A function that returns nothing useful returns `Unit`.
  ''', '''
  ## Mendeklarasikan fungsi

  `fun nama(param: Tipe): TipeKembalian { … }` mendeklarasikan fungsi; tipe parameter wajib ditulis. Fungsi satu ekspresi bisa memakai `=`: `fun square(x: Int) = x * x`, dan tipe kembaliannya disimpulkan. Parameter bisa punya **nilai bawaan**, pemanggil bisa mengirim **argumen bernama** dalam urutan apa pun, dan `vararg` menerima berapa pun nilai. Fungsi yang tidak mengembalikan apa pun yang berguna mengembalikan `Unit`.
  '''),
  R('''
  fun greet(name: String, greeting: String = "Hello", title: String? = null): String {
      val who = if (title == null) name else "$title $name"
      return "$greeting, $who!"
  }

  fun average(vararg values: Double): Double = if (values.isEmpty()) 0.0 else values.sum() / values.size

  fun square(x: Int) = x * x

  fun main() {
      println(greet("Sari"))
      println(greet("Budi", title = "Pak"))
      println(greet(greeting = "Hi", name = "Cici"))
      println("${average(3.0, 9.0, 4.0)} ${average()} ${average(*doubleArrayOf(1.0, 2.5))} ${square(7)}")
  }
  '''),
  M('''
  `*array` spreads an array into a `vararg`. Named arguments make calls with several values of the same type readable and safe.

  ## Passing values and extension functions

  Arguments are passed as **references to objects**, and parameters are read-only (`val`). A function can change a mutable object the caller passed (`cart.add(…)`), but cannot reassign the caller's variable. **Extension functions** add a method to an existing type without changing it: `fun String.initials() = …` can then be called as `"budi santoso".initials()`.
  ''', '''
  `*array` menyebarkan array ke dalam `vararg`. Argumen bernama membuat panggilan dengan beberapa nilai bertipe sama mudah dibaca dan aman.

  ## Mengirim nilai dan extension function

  Argumen dikirim sebagai **referensi ke objek**, dan parameter bersifat hanya-baca (`val`). Fungsi bisa mengubah objek yang bisa diubah yang dikirim pemanggil (`cart.add(…)`), tetapi tidak bisa memberi nilai baru ke variabel milik pemanggil. **Extension function** menambahkan method ke tipe yang sudah ada tanpa mengubahnya: `fun String.initials() = …` lalu bisa dipanggil sebagai `"budi santoso".initials()`.
  '''),
  D('call-stack'),
  R('''
  fun addItem(cart: MutableList<String>, item: String) {
      cart.add(item) // the caller sees this
  }

  fun String.initials(): String =
      split(" ").filter { it.isNotEmpty() }.joinToString("") { "${it[0].uppercaseChar()}." }

  fun Int.isEvenNumber() = this % 2 == 0

  fun main() {
      val cart = mutableListOf("rice")
      addItem(cart, "tea")
      println(cart)
      println("budi  santoso".initials())
      println("${4.isEvenNumber()} ${7.isEvenNumber()}")
  }
  '''),
  M('''
  Inside an extension function, `this` (often left out) is the value it was called on.

  ## Recursion, local functions and Nothing

  A function can call itself; each call gets its own frame on the call stack, and a base case stops it. When the recursive call is the very last action, `tailrec` lets the compiler turn it into a loop, so it cannot overflow the stack. Functions can be declared inside other functions to keep helpers private. A function that never returns normally, such as one that always throws, has the return type `Nothing`.
  ''', '''
  Di dalam extension function, `this` (sering tidak ditulis) adalah nilai tempat fungsi itu dipanggil.

  ## Rekursi, fungsi lokal, dan Nothing

  Fungsi bisa memanggil dirinya sendiri; setiap panggilan mendapat frame-nya sendiri di call stack, dan kasus dasar menghentikannya. Ketika panggilan rekursif adalah tindakan paling akhir, `tailrec` membuat compiler mengubahnya menjadi loop, sehingga tidak bisa membuat stack meluap. Fungsi bisa dideklarasikan di dalam fungsi lain agar fungsi bantu tetap privat. Fungsi yang tidak pernah kembali secara normal, seperti fungsi yang selalu melempar exception, punya tipe kembalian `Nothing`.
  '''),
  R('''
  fun factorial(n: Int): Long = if (n <= 1) 1 else n * factorial(n - 1)

  tailrec fun sumTo(n: Long, acc: Long = 0): Long = if (n == 0L) acc else sumTo(n - 1, acc + n)

  fun fail(message: String): Nothing = throw IllegalArgumentException(message)

  fun digitSum(n: Int): Int {
      fun step(x: Int): Int = if (x < 10) x else x % 10 + step(x / 10)
      return if (n < 0) fail("negative: $n") else step(n)
  }

  fun main() {
      println("${factorial(5)} ${factorial(20)}")
      println(sumTo(1_000_000))
      println(digitSum(98765))
      println(digitSum(-1))
  }
  '''),
], [
  Q(('How do you call `fun greet(name: String, greeting: String = "Hi")` with another greeting?', 'Bagaimana memanggil `fun greet(name: String, greeting: String = "Hi")` dengan sapaan lain?'),
    [('`greet("Sari", greeting = "Halo")`', '`greet("Sari", greeting = "Halo")`'), ('`greet("Sari", greeting: "Halo")`', '`greet("Sari", greeting: "Halo")`'), ('`greet(greeting -> "Halo")`', '`greet(greeting -> "Halo")`')], 0,
    ('Named arguments use =.', 'Argumen bernama memakai =.')),
  Q(('What is an extension function?', 'Apa itu extension function?'),
    [('A function called like a method on an existing type, without changing it', 'Fungsi yang dipanggil seperti method pada tipe yang sudah ada, tanpa mengubahnya'), ('A function that extends a class', 'Fungsi yang mewarisi class'), ('A longer function', 'Fungsi yang lebih panjang')], 0,
    ('Much of the standard library is extensions.', 'Sebagian besar pustaka standar adalah extension.')),
  Q(('Can a function reassign the caller\'s variable passed to it?', 'Bisakah fungsi memberi nilai baru ke variabel milik pemanggil yang dikirim kepadanya?'),
    [('No, parameters are read-only', 'Tidak, parameter bersifat hanya-baca'), ('Yes', 'Ya'), ('Only with var', 'Hanya dengan var')], 0,
    ('It can change a mutable object, though.', 'Tetapi ia bisa mengubah objek yang bisa diubah.')),
  Q(('What does `tailrec` do?', 'Apa yang dilakukan `tailrec`?'),
    [('Turns tail recursion into a loop so the stack cannot overflow', 'Mengubah rekursi ekor menjadi loop sehingga stack tidak bisa meluap'), ('Makes recursion faster by caching', 'Mempercepat rekursi dengan cache'), ('Nothing', 'Tidak ada')], 0,
    ('The recursive call must be the last action.', 'Panggilan rekursifnya harus menjadi tindakan terakhir.')),
])
