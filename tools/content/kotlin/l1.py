import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'kotlin'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What Kotlin is for, fun main and println, string templates, compile errors, and exceptions that stop a program.',
   'Untuk apa Kotlin dibuat, fun main dan println, string template, error kompilasi, dan exception yang menghentikan program.'),
  15, [
  M('''
  ## What Kotlin is

  Kotlin is a statically typed language from JetBrains that runs on the Java Virtual Machine (JVM), in browsers (Kotlin/JS and Wasm) and natively. It is the recommended language for Android apps, and it is used for back ends with Spring Boot and Ktor. Kotlin works with every Java library, but it is shorter and safer: types are inferred, `null` is part of the type system, and data classes, extension functions and coroutines are built in.

  Kotlin does not run inside a browser tab yet, so on this page your program is sent to **JetBrains' compiler service** (the one behind play.kotlinlang.org), compiled for the JVM and run there. It needs an internet connection, and the server's working folder is read-only; the files lesson uses the temporary folder instead.
  ''', '''
  ## Apa itu Kotlin

  Kotlin adalah bahasa bertipe statis buatan JetBrains yang berjalan di Java Virtual Machine (JVM), di browser (Kotlin/JS dan Wasm), dan secara native. Kotlin adalah bahasa yang dianjurkan untuk aplikasi Android, dan dipakai untuk back end dengan Spring Boot dan Ktor. Kotlin bekerja dengan setiap pustaka Java, tetapi lebih ringkas dan lebih aman: tipe disimpulkan sendiri, `null` adalah bagian dari sistem tipe, serta data class, extension function, dan coroutine sudah tersedia.

  Kotlin belum bisa berjalan di dalam tab browser, jadi di halaman ini programmu dikirim ke **layanan compiler JetBrains** (yang ada di balik play.kotlinlang.org), dikompilasi untuk JVM, lalu dijalankan di sana. Ini butuh koneksi internet, dan folder kerja di server bersifat hanya-baca; pelajaran file memakai folder sementara sebagai gantinya.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  A Kotlin program starts at `fun main()`. `println` prints a value and a newline, `print` prints without one. A string can contain **templates**: `$name` inserts a variable and `${expression}` inserts any expression. Statements need no semicolons.
  ''', '''
  ## Program pertamamu

  Program Kotlin dimulai dari `fun main()`. `println` mencetak nilai dan baris baru, `print` mencetak tanpa baris baru. String bisa berisi **template**: `$name` menyisipkan variabel dan `${ekspresi}` menyisipkan ekspresi apa pun. Pernyataan tidak butuh titik koma.
  '''),
  R('''
  fun main() {
      println("hello what can we build now?")
      val year = 2026
      println("20 lessons in $year")
      println("next year is ${year + 1}")
      print("no newline, ")
      println("then one")
      println(listOf(3, 1, 2).sorted())
  }
  '''),
  M('''
  `val` declares a value that cannot be reassigned. `listOf(3, 1, 2).sorted()` shows that collections print readably without extra code.

  ## Comments and compile errors

  `//` comments run to the end of the line, `/* … */` can span lines, and `/** … */` above a function is a KDoc comment that editors show as help. Kotlin is compiled before it runs: the compiler checks every type and refuses the program with the file, line, column and the problem. Nothing runs until it compiles.
  ''', '''
  `val` mendeklarasikan nilai yang tidak bisa diberi nilai baru. `listOf(3, 1, 2).sorted()` menunjukkan bahwa koleksi tercetak dengan rapi tanpa kode tambahan.

  ## Komentar dan error kompilasi

  Komentar `//` berlaku sampai akhir baris, `/* … */` bisa membentang beberapa baris, dan `/** … */` di atas fungsi adalah komentar KDoc yang ditampilkan editor sebagai bantuan. Kotlin dikompilasi sebelum berjalan: compiler memeriksa setiap tipe dan menolak program dengan menyebut file, baris, kolom, dan masalahnya. Tidak ada yang berjalan sampai programnya berhasil dikompilasi.
  '''),
  R('''
  /** Adds 11% tax to a price in rupiah. */
  fun withTax(price: Int): Int {
      return price + price * 11 / 100
  }

  fun main() {
      println("start")
      val total = withTax("12500")
      println(total)
  }
  '''),
  M('''
  `withTax` expects an `Int`, and `"12500"` is a `String`, so the compiler stops at line 8. `start` is never printed.

  ## Exceptions

  Some mistakes can only be found while the program runs: dividing an integer by zero, reading past the end of a list, converting `"abc"` to a number. Kotlin reports them by **throwing an exception**. If nothing catches it (lesson 13), the program stops and prints the exception's type, message and the line where it happened. Output printed before that point stays.
  ''', '''
  `withTax` mengharapkan `Int`, dan `"12500"` adalah `String`, jadi compiler berhenti di baris 8. `start` tidak pernah tercetak.

  ## Exception

  Beberapa kesalahan baru bisa ditemukan ketika program berjalan: membagi bilangan bulat dengan nol, membaca melewati ujung list, mengubah `"abc"` menjadi bilangan. Kotlin melaporkannya dengan **melempar exception**. Jika tidak ada yang menangkapnya (pelajaran 13), program berhenti dan mencetak tipe exception, pesannya, dan baris tempat terjadinya. Output yang sudah tercetak sebelum titik itu tetap ada.
  '''),
  R('''
  fun main() {
      val prices = listOf(12500, 5000, 0)
      for (p in prices) {
          println("per item: ${100000 / p}")
      }
      println("never printed")
  }
  '''),
  M('''
  The first two lines are printed, then `100000 / 0` throws an `ArithmeticException` and the program stops at line 4.

  ## How to read this course

  Each lesson has short programs you can run and edit, and a quiz. At the end of each chapter, an exam has questions and coding tasks with tests; you pass with 100%, and every answer, right or wrong, comes with an explanation.
  ''', '''
  Dua baris pertama tercetak, lalu `100000 / 0` melempar `ArithmeticException` dan program berhenti di baris 4.

  ## Cara membaca kursus ini

  Setiap pelajaran punya program pendek yang bisa kamu jalankan dan ubah, serta kuis. Di akhir setiap bab, ujian berisi pertanyaan dan soal coding dengan tes; kamu lulus dengan nilai 100%, dan setiap jawaban, benar atau salah, dilengkapi penjelasan.
  '''),
], [
  Q(('Where does a Kotlin program start?', 'Di mana program Kotlin dimulai?'),
    [('At `fun main()`', 'Di `fun main()`'), ('At the first line of the file', 'Di baris pertama file'), ('At `class Main`', 'Di `class Main`')], 0,
    ('main may also take args: Array<String>.', 'main juga bisa menerima args: Array<String>.')),
  Q(('What does `println("sum ${2 + 3}")` print?', 'Apa yang dicetak `println("sum ${2 + 3}")`?'),
    [('sum 5', 'sum 5'), ('sum ${2 + 3}', 'sum ${2 + 3}'), ('sum 23', 'sum 23')], 0,
    ('$name works for a plain variable.', '$name bisa dipakai untuk variabel biasa.')),
  Q(('A program has a type error on line 20. Do lines 1 to 19 run?', 'Sebuah program punya error tipe di baris 20. Apakah baris 1 sampai 19 berjalan?'),
    [('No, nothing runs until it compiles', 'Tidak, tidak ada yang berjalan sampai programnya berhasil dikompilasi'), ('Yes', 'Ya'), ('Only println lines', 'Hanya baris println')], 0,
    ('Exceptions are different: earlier output stays.', 'Exception berbeda: output sebelumnya tetap ada.')),
  Q(('What does `val` mean?', 'Apa arti `val`?'),
    [('A value that cannot be reassigned', 'Nilai yang tidak bisa diberi nilai baru'), ('A variable that can change', 'Variabel yang bisa berubah'), ('A constant known at compile time', 'Konstanta yang diketahui saat kompilasi')], 0,
    ('var can be reassigned; const val is compile-time.', 'var bisa diberi nilai baru; const val ditentukan saat kompilasi.')),
])

lesson(L, 'variables', ('Variables and types', 'Variabel dan tipe'),
  ('val and var, type inference, Int, Long, Double, Boolean, Char and String, nullable types, const val, converting with toInt and toIntOrNull, and overflow.',
   'val dan var, inferensi tipe, Int, Long, Double, Boolean, Char, dan String, tipe nullable, const val, mengubah dengan toInt dan toIntOrNull, dan luapan.'),
  20, [
  M('''
  ## val and var

  `val` declares a read-only variable and `var` one that can be reassigned; prefer `val` and use `var` only when the value really changes. The type is usually **inferred** from the value, but can be written: `val count: Int = 3`. Basic types are `Int` (32-bit), `Long` (64-bit, written `3L`), `Double`, `Float`, `Boolean`, `Char` and `String`. Underscores make large numbers readable: `1_250_000`.
  ''', '''
  ## val dan var

  `val` mendeklarasikan variabel hanya-baca dan `var` variabel yang bisa diberi nilai baru; utamakan `val` dan pakai `var` hanya ketika nilainya memang berubah. Tipenya biasanya **disimpulkan** dari nilai, tetapi bisa ditulis: `val count: Int = 3`. Tipe dasar adalah `Int` (32-bit), `Long` (64-bit, ditulis `3L`), `Double`, `Float`, `Boolean`, `Char`, dan `String`. Garis bawah membuat bilangan besar mudah dibaca: `1_250_000`.
  '''),
  R('''
  fun main() {
      val name = "Sari"
      var count = 3
      count += 1
      val price = 12_500.50
      val big = 8_100_000_000L
      val initial = 'S'
      val active = true
      println("$name $count $price $big $initial $active")
      println("${count::class.simpleName} ${price::class.simpleName} ${big::class.simpleName}")
      println(Int.MAX_VALUE + 1)
      println(Int.MAX_VALUE.toLong() + 1)
  }
  '''),
  M('''
  `Int.MAX_VALUE + 1` silently wraps around to the smallest `Int`. Use `Long` when values can pass about 2.1 billion, such as money in rupiah multiplied by quantities.

  ## Null safety

  A normal type cannot hold `null`: `val name: String = null` does not compile. Adding `?` makes it **nullable**: `String?`. The compiler then forces you to deal with `null` before using the value: `?.` calls a method only if the value is not `null`, `?:` (the Elvis operator) supplies a default, and a check such as `if (x != null)` makes `x` non-null inside the block (a **smart cast**).
  ''', '''
  `Int.MAX_VALUE + 1` diam-diam berputar ke `Int` terkecil. Pakai `Long` ketika nilainya bisa melewati sekitar 2,1 miliar, seperti uang dalam rupiah yang dikalikan jumlah barang.

  ## Null safety

  Tipe biasa tidak bisa menyimpan `null`: `val name: String = null` tidak bisa dikompilasi. Menambahkan `?` membuatnya **nullable**: `String?`. Compiler lalu memaksamu menangani `null` sebelum memakai nilainya: `?.` memanggil method hanya jika nilainya bukan `null`, `?:` (operator Elvis) memberi nilai bawaan, dan pemeriksaan seperti `if (x != null)` membuat `x` bukan-null di dalam bloknya (**smart cast**).
  '''),
  R('''
  fun main() {
      val nickname: String? = null
      val city: String? = "Bandung"
      println(nickname?.length)
      println(nickname?.length ?: 0)
      println(city?.uppercase())
      if (city != null) {
          println(city.length) // smart cast: city is String here
      }
      val forced = city!!.length // !! throws if it is null
      println(forced)
      println(nickname!!.length)
  }
  '''),
  M('''
  `!!` says "I am sure this is not null" and throws a `NullPointerException` when you are wrong, as the last line shows. Reach for `?.`, `?:` and checks first.

  ## Constants and conversions

  `const val` declares a compile-time constant at the top level or in an object; by convention it is written in `UPPER_SNAKE_CASE`. Kotlin never converts numbers implicitly: an `Int` is not a `Long` and not a `Double`, so you convert with `toLong()`, `toDouble()` and friends. Text becomes a number with `toInt()` (throws on bad input) or `toIntOrNull()` (returns `null`).
  ''', '''
  `!!` berarti "aku yakin ini bukan null" dan melempar `NullPointerException` ketika kamu salah, seperti yang ditunjukkan baris terakhir. Utamakan `?.`, `?:`, dan pemeriksaan.

  ## Konstanta dan konversi

  `const val` mendeklarasikan konstanta waktu kompilasi di tingkat atas atau di dalam object; menurut konvensi ditulis dengan `UPPER_SNAKE_CASE`. Kotlin tidak pernah mengubah bilangan secara implisit: `Int` bukan `Long` dan bukan `Double`, jadi kamu mengubahnya dengan `toLong()`, `toDouble()`, dan kawan-kawannya. Teks menjadi bilangan dengan `toInt()` (melempar exception untuk input buruk) atau `toIntOrNull()` (mengembalikan `null`).
  '''),
  R('''
  const val TAX_RATE = 0.11
  const val SHOP = "Warung Sari"

  fun main() {
      val subtotal = 40_000
      println("$SHOP: tax ${subtotal * TAX_RATE}")
      val qty: Int = 3
      val total: Long = qty.toLong() * 3_000_000_000L
      println(total)
      println("42".toInt() + 1)
      println("4x".toIntOrNull())
      println("3.5".toDouble() * 2)
      println(7.9.toInt())
      println(7 / 2)
      println(7 / 2.0)
      println("12abc".toInt())
  }
  '''),
], [
  Q(('Which keyword declares a variable that can be reassigned?', 'Kata kunci mana yang mendeklarasikan variabel yang bisa diberi nilai baru?'),
    [('var', 'var'), ('val', 'val'), ('const', 'const')], 0,
    ('Prefer val when the value does not change.', 'Utamakan val ketika nilainya tidak berubah.')),
  Q(('What does `val n: String? = null; n?.length ?: 0` give?', 'Apa hasil `val n: String? = null; n?.length ?: 0`?'),
    [('0', '0'), ('null', 'null'), ('A NullPointerException', 'NullPointerException')], 0,
    ('?. gives null, ?: replaces it.', '?. memberi null, ?: menggantinya.')),
  Q(('What is `"4x".toIntOrNull()`?', 'Berapa `"4x".toIntOrNull()`?'),
    [('null', 'null'), ('4', '4'), ('An exception', 'Exception')], 0,
    ('toInt() would throw NumberFormatException.', 'toInt() akan melempar NumberFormatException.')),
  Q(('What happens with `Int.MAX_VALUE + 1`?', 'Apa yang terjadi pada `Int.MAX_VALUE + 1`?'),
    [('It wraps around to a negative number', 'Ia berputar menjadi bilangan negatif'), ('It becomes a Long', 'Ia menjadi Long'), ('It throws', 'Ia melempar exception')], 0,
    ('Use Long for large values.', 'Pakai Long untuk nilai besar.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic with Int and Double, integer division and %, floorDiv and mod, comparison, == versus ===, logical operators, the Elvis operator, ranges with .. and until, and if as an expression.',
   'Aritmetika dengan Int dan Double, pembagian bilangan bulat dan %, floorDiv dan mod, perbandingan, == dibanding ===, operator logika, operator Elvis, range dengan .. dan until, serta if sebagai ekspresi.'),
  20, [
  M('''
  ## Arithmetic

  With two integers, `/` truncates towards zero and `%` has the sign of the left side, as in Java and C: `-7 / 2` is `-3` and `-7 % 2` is `-1`. `floorDiv` and `mod` round down instead. With a `Double` on either side the result is a `Double`. There is no `**`; use `Math.pow` or `Int.pow` from `kotlin.math`.
  ''', '''
  ## Aritmetika

  Dengan dua bilangan bulat, `/` memotong ke arah nol dan `%` mengikuti tanda sisi kiri, seperti di Java dan C: `-7 / 2` adalah `-3` dan `-7 % 2` adalah `-1`. `floorDiv` dan `mod` justru membulatkan ke bawah. Dengan `Double` di salah satu sisi hasilnya `Double`. Tidak ada `**`; pakai `Math.pow` atau `pow` dari `kotlin.math`.
  '''),
  R('''
  import kotlin.math.pow

  fun main() {
      println("${7 + 2} ${7 - 2} ${7 * 2}")
      println("${7 / 2} ${-7 / 2} ${7 % 3} ${-7 % 3} ${(-7).floorDiv(2)} ${(-7).mod(3)}")
      println("${7 / 2.0} ${2.0.pow(10)} ${0.1 + 0.2} ${1.0 / 0}")
      val seconds = 3725
      println("%d:%02d:%02d".format(seconds / 3600, seconds % 3600 / 60, seconds % 60))
  }
  '''),
  M('''
  `0.1 + 0.2` is not exactly `0.3`, as in every language with binary floating point; keep money in whole rupiah as `Long`. `"%d:%02d".format(…)` formats like C's `printf`.

  ## Comparison and equality

  `==` compares **values** (it calls `equals`), so two strings with the same text are equal. `===` checks whether two references point at the **same object**. `<`, `>`, `<=`, `>=` work on numbers, strings and anything `Comparable`, and `compareTo` returns a negative number, zero or a positive number. `&&`, `||` and `!` are the logical operators; `&&` and `||` stop early.
  ''', '''
  `0.1 + 0.2` tidak persis `0.3`, seperti di setiap bahasa dengan floating point biner; simpan uang dalam rupiah bulat sebagai `Long`. `"%d:%02d".format(…)` memformat seperti `printf` di C.

  ## Perbandingan dan kesetaraan

  `==` membandingkan **nilai** (ia memanggil `equals`), jadi dua string dengan teks yang sama dianggap sama. `===` memeriksa apakah dua referensi menunjuk ke **objek yang sama**. `<`, `>`, `<=`, `>=` bekerja pada bilangan, string, dan apa pun yang `Comparable`, dan `compareTo` mengembalikan bilangan negatif, nol, atau positif. `&&`, `||`, dan `!` adalah operator logika; `&&` dan `||` berhenti lebih awal.
  '''),
  R('''
  fun main() {
      val a = "kopi"
      val b = StringBuilder("ko").append("pi").toString()
      println("${a == b} ${a === b}")
      println("${1.compareTo(2)} ${"b".compareTo("a")} ${"apple" < "banana"}")
      val age = 20
      val member = false
      println("${age >= 18 && !member} ${age < 13 || member}")
      println(1 == 1.0.toInt())
  }
  '''),
  M('''
  Kotlin does not let you compare an `Int` with a `Double` using `==` (it does not compile), which avoids a whole class of bugs; convert one side first.

  ## Ranges, if-expressions and the Elvis operator

  `1..5` is a range including 5, `1 until 5` (or `1..<5`) excludes it, `downTo` counts down and `step` skips. `in` tests membership. `if` is an **expression** that returns a value, so there is no separate ternary operator. `a ?: b` gives `a` unless it is `null`. Compound assignments `+=`, `-=`, `*=` and `++`/`--` work on `var`s.
  ''', '''
  Kotlin tidak membolehkan membandingkan `Int` dengan `Double` memakai `==` (tidak bisa dikompilasi), yang menghindari satu golongan bug; ubah salah satu sisinya dulu.

  ## Range, if sebagai ekspresi, dan operator Elvis

  `1..5` adalah range yang mencakup 5, `1 until 5` (atau `1..<5`) tidak mencakupnya, `downTo` menghitung mundur, dan `step` melompati. `in` menguji keanggotaan. `if` adalah **ekspresi** yang mengembalikan nilai, jadi tidak ada operator ternary terpisah. `a ?: b` memberi `a` kecuali nilainya `null`. Assignment gabungan `+=`, `-=`, `*=`, serta `++`/`--` bekerja pada `var`.
  '''),
  R('''
  fun main() {
      val settings = mapOf("theme" to "dark")
      val theme = settings["theme"] ?: "light"
      val lang = settings["lang"] ?: "id"
      println("$theme $lang")

      val stock = 0
      val label = if (stock > 0) "in stock" else "sold out"
      println(label)

      println((1..5).toList())
      println((1 until 5).toList())
      println((10 downTo 1 step 3).toList())
      println("${5 in 1..5} ${'k' in 'a'..'z'}")

      var total = 10_000
      total += 2_500
      total *= 2
      var i = 5
      println("$total ${i++} $i ${++i}")
  }
  '''),
], [
  Q(('What is `-7 / 2` in Kotlin?', 'Berapa `-7 / 2` di Kotlin?'),
    [('-3', '-3'), ('-4', '-4'), ('-3.5', '-3.5')], 0,
    ('(-7).floorDiv(2) gives -4.', '(-7).floorDiv(2) memberi -4.')),
  Q(('What does `===` check?', 'Apa yang diperiksa `===`?'),
    [('Whether two references point at the same object', 'Apakah dua referensi menunjuk ke objek yang sama'), ('Value equality', 'Kesetaraan nilai'), ('Type equality', 'Kesetaraan tipe')], 0,
    ('== compares values.', '== membandingkan nilai.')),
  Q(('How do you write "a if positive, otherwise b" in Kotlin?', 'Bagaimana menulis "a jika positif, selain itu b" di Kotlin?'),
    [('`if (x > 0) a else b`', '`if (x > 0) a else b`'), ('`x > 0 ? a : b`', '`x > 0 ? a : b`'), ('`a if x > 0 else b`', '`a if x > 0 else b`')], 0,
    ('if is an expression.', 'if adalah ekspresi.')),
  Q(('What does `(1 until 4).toList()` return?', 'Apa yang dikembalikan `(1 until 4).toList()`?'),
    [('[1, 2, 3]', '[1, 2, 3]'), ('[1, 2, 3, 4]', '[1, 2, 3, 4]'), ('[0, 1, 2, 3]', '[0, 1, 2, 3]')], 0,
    ('1..4 includes 4.', '1..4 mencakup 4.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('String templates, raw strings with trimIndent, string functions, split and joinToString, substring and indices, StringBuilder and buildString, format, and characters.',
   'String template, raw string dengan trimIndent, fungsi string, split dan joinToString, substring dan indeks, StringBuilder dan buildString, format, dan karakter.'),
  25, [
  M('''
  ## Writing strings

  Strings are immutable. Templates insert values with `$name` or `${expression}`. A **raw string** in triple quotes (`"""…"""`) can span lines and needs no escapes; `trimIndent()` removes the common indentation and `trimMargin()` removes everything up to a `|`. Escapes such as `\\n` and `\\t` work in normal strings.
  ''', '''
  ## Menulis string

  String bersifat immutable. Template menyisipkan nilai dengan `$name` atau `${ekspresi}`. **Raw string** dalam tiga tanda kutip (`"""…"""`) bisa membentang beberapa baris dan tidak butuh escape; `trimIndent()` membuang indentasi yang sama dan `trimMargin()` membuang semua sampai `|`. Escape seperti `\\n` dan `\\t` bekerja di string biasa.
  '''),
  R('''
  fun main() {
      val user = mapOf("name" to "Sari", "city" to "Bandung")
      val items = 3
      println("${user["name"]} from ${user["city"]} has $items items")
      println("tab:\\tend, dollar: \\$items")
      val total = 37_500
      val receipt = """
          Receipt for ${user["name"]}
            Items: $items
          Total: Rp$total
      """.trimIndent()
      println(receipt)
      println("""C:\\Users\\sari has no escapes""")
  }
  '''),
  M('''
  ## String functions

  Functions return new strings: `uppercase()`, `lowercase()`, `trim()`, `replace`, `substring`, `padStart` and `padEnd`. `contains`, `startsWith` and `endsWith` answer yes/no, `indexOf` returns `-1` when nothing is found, and `split` with `joinToString` converts to and from lists. Indexing gives a `Char`: `s[0]`, `s.last()`; `s.length` is the number of UTF-16 units.
  ''', '''
  ## Fungsi string

  Fungsi mengembalikan string baru: `uppercase()`, `lowercase()`, `trim()`, `replace`, `substring`, `padStart`, dan `padEnd`. `contains`, `startsWith`, dan `endsWith` menjawab ya/tidak, `indexOf` mengembalikan `-1` ketika tidak ada yang ditemukan, dan `split` bersama `joinToString` mengubah ke dan dari list. Indeks memberi `Char`: `s[0]`, `s.last()`; `s.length` adalah jumlah unit UTF-16.
  '''),
  R('''
  fun main() {
      val s = "  budi santoso  "
      val name = s.trim()
      println("${s.length} ${name.length}")
      println("${name.uppercase()} | ${name.replaceFirstChar { it.uppercase() }}")
      println(name.split(" ").joinToString(" ") { w -> w.replaceFirstChar { it.uppercase() } })
      println("${name.contains("san")} ${name.startsWith("budi")} ${name.indexOf("x")} ${name.indexOf("san")}")
      println("${name.substring(0, 4)} ${name.takeLast(7)} ${name[0]}${name.last()} ${name.reversed()}")
      println("${"-".repeat(5)} [${"7".padStart(3, '0')}] [${"ab".padEnd(5)}]")

      val csv = "rice,eggs,,tea"
      val parts = csv.split(",")
      println("${parts.size}: $parts")
      println(parts.filter { it.isNotEmpty() }.joinToString(" | "))
  }
  '''),
  M('''
  `replaceFirstChar { it.uppercase() }` capitalises the first letter; the block runs on that character. `split` keeps the empty item between two commas, and `filter { it.isNotEmpty() }` removes it.

  ## Building text and formatting

  Joining strings with `+` in a loop creates a new string every time; `buildString { append(…) }` (a `StringBuilder` underneath) collects text efficiently. `"%-8s%5d %.2f".format(…)` formats like `printf`: `-` left-aligns, a number is the width, `.2f` gives two decimals, and `%,d` adds thousands separators. A `Char` has its own functions: `isDigit()`, `isLetter()`, `code` for its number.
  ''', '''
  `replaceFirstChar { it.uppercase() }` membesarkan huruf pertama; bloknya berjalan pada karakter itu. `split` menyimpan item kosong di antara dua koma, dan `filter { it.isNotEmpty() }` membuangnya.

  ## Menyusun teks dan format

  Menggabungkan string dengan `+` di dalam loop membuat string baru setiap kali; `buildString { append(…) }` (sebuah `StringBuilder` di baliknya) mengumpulkan teks dengan efisien. `"%-8s%5d %.2f".format(…)` memformat seperti `printf`: `-` meratakan ke kiri, bilangan adalah lebarnya, `.2f` memberi dua desimal, dan `%,d` menambahkan pemisah ribuan. `Char` punya fungsinya sendiri: `isDigit()`, `isLetter()`, dan `code` untuk bilangannya.
  '''),
  R('''
  fun main() {
      val line = buildString {
          for (i in 1..5) {
              append(i)
              if (i < 5) append(", ")
          }
      }
      println(line)
      println("[%-8s][%8s][%05d][%.2f]".format("Kopi", "Kopi", 42, 3.14159))
      println("Rp%,d".format(1_250_000).replace(',', '.'))
      val code = "A7x"
      println(code.map { c -> if (c.isDigit()) "digit" else if (c.isUpperCase()) "upper" else "lower" })
      println("${'A'.code} ${'a' + 1} ${"Café".length} ${"Café".uppercase()}")
  }
  '''),
], [
  Q(('What does `"total: $n"` print when n is 5?', 'Apa yang dicetak `"total: $n"` ketika n bernilai 5?'),
    [('total: 5', 'total: 5'), ('total: $n', 'total: $n'), ('An error', 'Error')], 0,
    ('Use ${…} for expressions.', 'Pakai ${…} untuk ekspresi.')),
  Q(('What does `"a,b,,c".split(",")` return?', 'Apa yang dikembalikan `"a,b,,c".split(",")`?'),
    [('[a, b, , c]', '[a, b, , c]'), ('[a, b, c]', '[a, b, c]'), ('"a b c"', '"a b c"')], 0,
    ('filter { it.isNotEmpty() } drops the empty item.', 'filter { it.isNotEmpty() } membuang item kosong.')),
  Q(('Why use buildString in a loop?', 'Mengapa memakai buildString di dalam loop?'),
    [('It appends without creating a new string each time', 'Ia menambah tanpa membuat string baru setiap kali'), ('It is required for templates', 'Wajib untuk template'), ('It sorts text', 'Ia mengurutkan teks')], 0,
    ('Strings are immutable.', 'String bersifat immutable.')),
  Q(('What does `"%05d".format(42)` produce?', 'Apa hasil `"%05d".format(42)`?'),
    [('00042', '00042'), ('42000', '42000'), ('   42', '   42')], 0,
    ('%5d pads with spaces.', '%5d mengisi dengan spasi.')),
])
