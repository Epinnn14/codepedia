import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'kotlin'

exam(L, 'errors', [
  Q(('Does the Kotlin compiler force you to catch exceptions?', 'Apakah compiler Kotlin memaksamu menangkap exception?'),
    [('No, all exceptions are unchecked', 'Tidak, semua exception bersifat unchecked'), ('Yes, like Java', 'Ya, seperti Java'), ('Only IOException', 'Hanya IOException')], 0,
    ('Choose where to handle them.', 'Pilih di mana menanganinya.')),
  Q(('What does `check(stack.isNotEmpty())` throw when the stack is empty?', 'Apa yang dilempar `check(stack.isNotEmpty())` ketika stack kosong?'),
    [('IllegalStateException', 'IllegalStateException'), ('IllegalArgumentException', 'IllegalArgumentException'), ('Nothing', 'Tidak ada')], 0,
    ('require throws IllegalArgumentException.', 'require melempar IllegalArgumentException.')),
  Q(('What is `runCatching { "x".toInt() }.getOrNull()`?', 'Berapa `runCatching { "x".toInt() }.getOrNull()`?'),
    [('null', 'null'), ('0', '0'), ('An exception', 'Exception')], 0,
    ('The failure is captured in the Result.', 'Kegagalannya ditangkap di dalam Result.')),
], [
  T(('Config validator', 'Validator konfigurasi'),
    ('''
    Each line is `key=value`. Write `fun parseLine(line: String): Pair<String, Int>` that throws a custom `ConfigException` with the message `missing '='`, `empty key` or `bad number` (the value must be a whole number from 0 to 65535). Trim spaces around key and value. Catch the exception per line and print `<key> = <value>` or `line <n>: <message>`.
    ''', '''
    Setiap baris berisi `key=value`. Tulis `fun parseLine(line: String): Pair<String, Int>` yang melempar `ConfigException` buatan sendiri dengan pesan `missing '='`, `empty key`, atau `bad number` (nilainya harus bilangan bulat dari 0 sampai 65535). Pangkas spasi di sekitar key dan value. Tangkap exception-nya per baris lalu cetak `<key> = <value>` atau `line <n>: <pesan>`.
    '''),
    '''
    class ConfigException(message: String) : Exception(message)

    fun parseLine(line: String): Pair<String, Int> {
        @TODO@
        return "" to 0
    }

    fun main() {
        for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
        }
    }
    ''',
    '''
    class ConfigException(message: String) : Exception(message)

    fun parseLine(line: String): Pair<String, Int> {
        if ('=' !in line) throw ConfigException("missing '='")
        val key = line.substringBefore('=').trim()
        val value = line.substringAfter('=').trim()
        if (key.isEmpty()) throw ConfigException("empty key")
        val number = value.toIntOrNull()?.takeIf { it in 0..65_535 } ?: throw ConfigException("bad number")
        return key to number
    }

    fun main() {
        for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
            try {
                val (key, value) = parseLine(line)
                println("$key = $value")
            } catch (e: ConfigException) {
                println("line ${i + 1}: ${e.message}")
            }
        }
    }
    ''',
    ct('errors', 0),
    ('''
    **Theory.** A custom exception class lets the caller catch exactly the errors this parser reports, while other exceptions, which would be bugs, still surface. `throw` is an expression, so `?: throw …` turns "not a valid number" into an exception in one line; `takeIf` returns `null` when the range check fails. `substringBefore`/`substringAfter` split at the first `=`.

    **Practice.** The `try` sits inside the loop, so one bad line does not stop the rest.
    ''', '''
    **Teori.** Class exception buatan sendiri membuat pemanggil bisa menangkap tepat error yang dilaporkan parser ini, sementara exception lain, yang berarti bug, tetap muncul. `throw` adalah ekspresi, jadi `?: throw …` mengubah "bukan bilangan yang valid" menjadi exception dalam satu baris; `takeIf` mengembalikan `null` ketika pemeriksaan rentangnya gagal. `substringBefore`/`substringAfter` memecah di `=` pertama.

    **Praktik.** `try` berada di dalam loop, jadi satu baris yang buruk tidak menghentikan sisanya.
    ''')),
  T(('Safe division chain', 'Rantai pembagian aman'),
    ('''
    Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn with integer division. Write `fun chain(words: List<String>): Long` that converts every word with `toLong()` first (throwing `NumberFormatException` for a bad word) and lets a zero divisor throw `ArithmeticException`. Print the result, `invalid` or `undefined`.
    ''', '''
    Setiap baris berisi bilangan awal diikuti para pembagi (bilangan bulat). Bagi bilangan awal dengan setiap pembagi secara berurutan memakai pembagian bilangan bulat. Tulis `fun chain(words: List<String>): Long` yang mengubah setiap kata dengan `toLong()` lebih dulu (melempar `NumberFormatException` untuk kata yang buruk) dan membiarkan pembagi nol melempar `ArithmeticException`. Cetak hasilnya, `invalid`, atau `undefined`.
    '''),
    '''
    fun chain(words: List<String>): Long {
        @TODO@
        return 0
    }

    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val words = line.trim().split(" ")
        }
    }
    ''',
    '''
    fun chain(words: List<String>): Long {
        val nums = words.map { it.toLong() }
        return nums.drop(1).fold(nums.first()) { value, d -> value / d }
    }

    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val words = line.trim().split(" ")
            val result = try {
                chain(words).toString()
            } catch (e: NumberFormatException) {
                "invalid"
            } catch (e: ArithmeticException) {
                "undefined"
            }
            println(result)
        }
    }
    ''',
    ct('errors', 1),
    ('''
    **Theory.** `toLong()` throws `NumberFormatException` for text that is not a number, and dividing a `Long` by zero throws `ArithmeticException`; separate `catch` blocks handle each. Converting every word with `map` before dividing means a bad word is reported even when a zero comes first. Because `try` is an expression, its value is assigned directly.

    **Practice.** `fold` starts from the first number and divides by each remaining one.
    ''', '''
    **Teori.** `toLong()` melempar `NumberFormatException` untuk teks yang bukan bilangan, dan membagi `Long` dengan nol melempar `ArithmeticException`; blok `catch` terpisah menangani masing-masing. Mengubah setiap kata dengan `map` sebelum membagi berarti kata yang buruk tetap dilaporkan walaupun ada nol lebih dulu. Karena `try` adalah ekspresi, nilainya langsung diberikan.

    **Praktik.** `fold` dimulai dari bilangan pertama dan membagi dengan setiap bilangan sisanya.
    ''')),
])

exam(L, 'modules', [
  Q(('Where is a `private` top-level function visible?', 'Di mana fungsi tingkat atas yang `private` terlihat?'),
    [('Only in its file', 'Hanya di file-nya'), ('In its package', 'Di package-nya'), ('Everywhere', 'Di mana saja')], 0,
    ('internal means the whole module.', 'internal berarti seluruh modul.')),
  Q(('What does an `object` declaration create?', 'Apa yang dibuat deklarasi `object`?'),
    [('A single instance, usable by its name', 'Satu instance, bisa dipakai lewat namanya'), ('A class you instantiate with new', 'Class yang dibuat dengan new'), ('An interface', 'Interface')], 0,
    ('Good for grouping helpers.', 'Cocok untuk mengelompokkan fungsi bantu.')),
  Q(('Which file declares a Gradle project\'s dependencies?', 'File mana yang mendeklarasikan dependensi proyek Gradle?'),
    [('build.gradle.kts', 'build.gradle.kts'), ('settings.json', 'settings.json'), ('Main.kt', 'Main.kt')], 0,
    ('Libraries come from Maven Central.', 'Pustaka berasal dari Maven Central.')),
], [
  T(('Temperature module', 'Modul suhu'),
    ('''
    Write `object Temperature` with `cToF`, `fToC` and `cToK` (all `Double -> Double`) and a `private fun round1` used by all three to round to one decimal (halves up). Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.
    ''', '''
    Tulis `object Temperature` dengan `cToF`, `fToC`, dan `cToK` (semuanya `Double -> Double`) serta `private fun round1` yang dipakai ketiganya untuk membulatkan ke satu desimal (setengah ke atas). Setiap baris input berisi bilangan dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.
    '''),
    '''
    object Temperature {
        @TODO@
    }

    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val (value, conversion) = line.split(" ")
        }
    }
    ''',
    '''
    object Temperature {
        fun cToF(c: Double) = round1(c * 9 / 5 + 32)
        fun fToC(f: Double) = round1((f - 32) * 5 / 9)
        fun cToK(c: Double) = round1(c + 273.15)

        private fun round1(x: Double) = Math.round(x * 10) / 10.0
    }

    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val (value, conversion) = line.split(" ")
            val x = value.toDouble()
            val result = when (conversion) {
                "C>F" -> Temperature.cToF(x)
                "F>C" -> Temperature.fToC(x)
                "C>K" -> Temperature.cToK(x)
                else -> null
            }
            println(result?.let { "%.1f".format(it) } ?: "unsupported")
        }
    }
    ''',
    ct('modules', 0),
    ('''
    **Theory.** An `object` groups related functions under one name, much like a module, and `private fun round1` keeps the helper out of its public surface: callers cannot depend on it. `Math.round(x * 10) / 10.0` rounds to one decimal with halves going up.

    **Practice.** `when … else -> null` plus `?.let … ?: "unsupported"` handles the unknown conversion without a separate flag.
    ''', '''
    **Teori.** `object` mengelompokkan fungsi yang berkaitan di bawah satu nama, mirip sebuah modul, dan `private fun round1` menjauhkan fungsi bantu itu dari permukaan publiknya: pemanggil tidak bisa bergantung padanya. `Math.round(x * 10) / 10.0` membulatkan ke satu desimal dengan setengah ke atas.

    **Praktik.** `when … else -> null` ditambah `?.let … ?: "unsupported"` menangani konversi yang tidak dikenal tanpa penanda terpisah.
    ''')),
  T(('Inventory class', 'Class inventaris'),
    ('''
    Write `class Inventory` with a `private val stock = sortedMapOf<String, Int>()` and public `fun add(item: String, qty: Int)`, `fun take(item: String, qty: Int): Boolean` (false and no change if not enough) and `fun report(): String` (`item:qty` pairs joined by spaces, sorted, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.
    ''', '''
    Tulis `class Inventory` dengan `private val stock = sortedMapOf<String, Int>()` dan fungsi publik `fun add(item: String, qty: Int)`, `fun take(item: String, qty: Int): Boolean` (false dan tidak berubah jika stok kurang), serta `fun report(): String` (pasangan `item:jumlah` digabung spasi, terurut, item yang nol dibuang, atau `empty`). Baris input berisi `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.
    '''),
    '''
    class Inventory {
        @TODO@
        fun report(): String = "empty"
    }

    fun main() {
        val inventory = Inventory()
        for (line in generateSequence(::readlnOrNull)) {
            val (command, item, qty) = line.split(" ")
        }
        println(inventory.report())
    }
    ''',
    '''
    class Inventory {
        private val stock = sortedMapOf<String, Int>()

        fun add(item: String, qty: Int) {
            stock[item] = (stock[item] ?: 0) + qty
        }

        fun take(item: String, qty: Int): Boolean {
            val have = stock[item] ?: 0
            if (have < qty) return false
            if (have == qty) stock.remove(item) else stock[item] = have - qty
            return true
        }

        fun report(): String =
            if (stock.isEmpty()) "empty" else stock.entries.joinToString(" ") { "${it.key}:${it.value}" }
    }

    fun main() {
        val inventory = Inventory()
        for (line in generateSequence(::readlnOrNull)) {
            val (command, item, qty) = line.split(" ")
            if (command == "add") inventory.add(item, qty.toInt())
            else if (!inventory.take(item, qty.toInt())) println("no")
        }
        println(inventory.report())
    }
    ''',
    ct('modules', 1),
    ('''
    **Theory.** The map is `private`, so the only way to change stock is through `add` and `take`, which keep the rule "never below zero". Removing an item when it reaches zero means `report` never filters. `sortedMapOf` keeps keys in order, so the report is sorted for free.

    **Practice.** `stock[item] ?: 0` reads a missing item as zero without a separate check.
    ''', '''
    **Teori.** Map-nya `private`, jadi satu-satunya cara mengubah stok adalah lewat `add` dan `take`, yang menjaga aturan "tidak pernah di bawah nol". Menghapus item ketika mencapai nol berarti `report` tidak pernah menyaring. `sortedMapOf` menjaga key tetap terurut, jadi laporannya otomatis terurut.

    **Praktik.** `stock[item] ?: 0` membaca item yang tidak ada sebagai nol tanpa pemeriksaan terpisah.
    ''')),
])

exam(L, 'files', [
  Q(('What does `use { }` do for a writer?', 'Apa yang dilakukan `use { }` untuk sebuah writer?'),
    [('Closes it at the end of the block, even after an exception', 'Menutupnya di akhir blok, bahkan setelah exception'), ('Opens it twice', 'Membukanya dua kali'), ('Deletes the file', 'Menghapus file-nya')], 0,
    ('Like try-with-resources.', 'Seperti try-with-resources.')),
  Q(('What does `File(p).writeText(t)` do to an existing file?', 'Apa yang dilakukan `File(p).writeText(t)` terhadap file yang sudah ada?'),
    [('Replaces its content', 'Mengganti isinya'), ('Appends to it', 'Menambah di akhirnya'), ('Throws', 'Melempar exception')], 0,
    ('appendText adds to the end.', 'appendText menambah di akhir.')),
  Q(('Why read a big file with `useLines`?', 'Mengapa membaca file besar dengan `useLines`?'),
    [('It reads lazily, one line at a time, and closes the file', 'Ia membaca secara malas, satu baris setiap kali, lalu menutup file-nya'), ('It sorts lines', 'Ia mengurutkan baris'), ('It is required', 'Wajib')], 0,
    ('readLines loads everything.', 'readLines memuat semuanya.')),
], [
  T(('Save and reload notes', 'Simpan dan muat ulang catatan'),
    ('''
    Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` in the temporary folder (`System.getProperty("java.io.tmpdir")`) as `<n>. <text>`. Then append the line `(<count> notes)` to the file. Finally read the file back and print it exactly.
    ''', '''
    Tulis setiap baris input yang tidak kosong (setelah spasi di kedua ujung dipangkas) ke `notes.txt` di folder sementara (`System.getProperty("java.io.tmpdir")`) sebagai `<n>. <teks>`. Lalu tambahkan baris `(<jumlah> notes)` ke file itu. Terakhir baca kembali file-nya lalu cetak persis.
    '''),
    '''
    import java.io.File

    fun main() {
        val file = File(System.getProperty("java.io.tmpdir"), "notes.txt")
        val notes = generateSequence(::readlnOrNull).map { it.trim() }.filter { it.isNotEmpty() }.toList()
        @TODO@
    }
    ''',
    '''
    import java.io.File

    fun main() {
        val file = File(System.getProperty("java.io.tmpdir"), "notes.txt")
        val notes = generateSequence(::readlnOrNull).map { it.trim() }.filter { it.isNotEmpty() }.toList()
        file.bufferedWriter().use { out ->
            notes.forEachIndexed { i, text -> out.write("${i + 1}. $text\\n") }
        }
        file.appendText("(${notes.size} notes)\\n")
        print(file.readText())
    }
    ''',
    ct('files', 0),
    ('''
    **Theory.** `bufferedWriter().use { }` creates or replaces the file and closes it at the end of the block, so everything is on disk before the next step. `appendText` opens the existing file, adds to its end and closes it. Reading it back shows what was actually stored.

    **Practice.** `print` (not `println`) prints the file exactly, because its last line already ends with a newline.
    ''', '''
    **Teori.** `bufferedWriter().use { }` membuat atau mengganti file dan menutupnya di akhir blok, jadi semuanya sudah ada di disk sebelum langkah berikutnya. `appendText` membuka file yang sudah ada, menambah di ujungnya, lalu menutupnya. Membacanya kembali menunjukkan apa yang benar-benar tersimpan.

    **Praktik.** `print` (bukan `println`) mencetak file-nya persis, karena baris terakhirnya sudah diakhiri baris baru.
    ''')),
  T(('CSV summary', 'Ringkasan CSV'),
    ('''
    The input is CSV text with a header `city,temp`. Save it to `temps.csv` in the temporary folder, then read it back with `useLines`, skipping the header. A line must have exactly two fields: a city and a number; anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.
    ''', '''
    Input berupa teks CSV dengan header `city,temp`. Simpan ke `temps.csv` di folder sementara, lalu baca kembali dengan `useLines`, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan bilangan; selain itu dihitung buruk. Cetak `<kota> avg <rata>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.
    '''),
    '''
    import java.io.File

    fun main() {
        val file = File(System.getProperty("java.io.tmpdir"), "temps.csv")
        file.writeText(generateSequence(::readlnOrNull).joinToString("\\n", postfix = "\\n"))
        val temps = sortedMapOf<String, MutableList<Double>>()
        var bad = 0
        @TODO@
        println("bad lines: $bad")
    }
    ''',
    '''
    import java.io.File

    fun main() {
        val file = File(System.getProperty("java.io.tmpdir"), "temps.csv")
        file.writeText(generateSequence(::readlnOrNull).joinToString("\\n", postfix = "\\n"))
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
    ''',
    ct('files', 1),
    ('''
    **Theory.** `useLines` gives a lazy sequence of lines and closes the file afterwards; `drop(1)` skips the header. `fields.size == 2` catches rows with too few or too many fields, and `toDoubleOrNull()` rejects non-numbers. `getOrPut` creates the list for a new city on first use.

    **Practice.** A `sortedMapOf` keeps the cities in order, so printing needs no extra sort.
    ''', '''
    **Teori.** `useLines` memberi sequence baris yang malas dan menutup file setelahnya; `drop(1)` melewati header. `fields.size == 2` menangkap baris dengan field yang terlalu sedikit atau terlalu banyak, dan `toDoubleOrNull()` menolak yang bukan bilangan. `getOrPut` membuat list untuk kota baru pada pemakaian pertama.

    **Praktik.** `sortedMapOf` menjaga kota tetap terurut, jadi mencetaknya tidak butuh pengurutan tambahan.
    ''')),
])

exam(L, 'functional', [
  Q(('What is the type of `{ x: Int -> x * 2 }`?', 'Apa tipe `{ x: Int -> x * 2 }`?'),
    [('(Int) -> Int', '(Int) -> Int'), ('Int', 'Int'), ('Unit', 'Unit')], 0,
    ('Function types are written (params) -> result.', 'Tipe fungsi ditulis (param) -> hasil.')),
  Q(('What does `list.partition { it > 2 }` return?', 'Apa yang dikembalikan `list.partition { it > 2 }`?'),
    [('A pair: matching and non-matching elements', 'Pair: elemen yang cocok dan yang tidak'), ('A filtered list', 'List yang tersaring'), ('A Boolean', 'Boolean')], 0,
    ('Destructure it with val (a, b) = …', 'Bongkar dengan val (a, b) = …')),
  Q(('What does `maxByOrNull { it.amount }` return for an empty list?', 'Apa yang dikembalikan `maxByOrNull { it.amount }` untuk list kosong?'),
    [('null', 'null'), ('An exception', 'Exception'), ('0', '0')], 0,
    ('maxBy would throw.', 'maxBy akan melempar exception.')),
], [
  T(('Order pipeline', 'Pipeline pesanan'),
    ('''
    Each line is `customer amount status`. Using collection functions (no index loops over the orders), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.
    ''', '''
    Setiap baris berisi `pelanggan jumlah status`. Dengan fungsi koleksi (tanpa loop indeks atas pesanan), cetak `paid total <jumlah>`, `cancelled <banyak>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama jika seri) atau `largest none`, dan `customers <nama>` berisi pelanggan yang lunas tanpa duplikat, terurut, dan dipisah koma, atau `none`.
    '''),
    '''
    data class Order(val customer: String, val amount: Long, val status: String)

    fun main() {
        val orders = generateSequence(::readlnOrNull).map { line ->
            val (c, a, s) = line.split(" ")
            Order(c, a.toLong(), s)
        }.toList()
        @TODO@
    }
    ''',
    '''
    data class Order(val customer: String, val amount: Long, val status: String)

    fun main() {
        val orders = generateSequence(::readlnOrNull).map { line ->
            val (c, a, s) = line.split(" ")
            Order(c, a.toLong(), s)
        }.toList()
        val paid = orders.filter { it.status == "paid" }
        val largest = paid.maxByOrNull { it.amount }
        val names = paid.map { it.customer }.distinct().sorted()
        println("paid total ${paid.sumOf { it.amount }}")
        println("cancelled ${orders.count { it.status == "cancelled" }}")
        println(largest?.let { "largest ${it.customer} ${it.amount}" } ?: "largest none")
        println("customers ${if (names.isEmpty()) "none" else names.joinToString(",")}")
    }
    ''',
    ct('functional', 0),
    ('''
    **Theory.** Each function names one step: `filter` selects, `map` extracts, `distinct` and `sorted` clean up, `sumOf` and `count` reduce. `maxByOrNull` returns the first element with the largest key, or `null` for an empty list, so the "none" case is visible in the type.

    **Practice.** A data class turns each line into named fields, so the pipeline reads `it.amount` instead of `parts[1]`.
    ''', '''
    **Teori.** Setiap fungsi menamai satu langkah: `filter` memilih, `map` mengambil, `distinct` dan `sorted` merapikan, `sumOf` dan `count` meringkas. `maxByOrNull` mengembalikan elemen pertama dengan key terbesar, atau `null` untuk list kosong, jadi kasus "none" terlihat di tipenya.

    **Praktik.** Data class mengubah setiap baris menjadi field bernama, sehingga pipeline membaca `it.amount` alih-alih `parts[1]`.
    ''')),
  T(('Function composer', 'Penyusun fungsi'),
    ('''
    The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build a list of `Pair<String, (Long) -> Long>` from the valid steps (lambdas capturing N), printing `skip <step>` for unknown or malformed steps, which are left out. Then apply the functions in order, printing `<step> -> <value>` after each, and finally `result <value>`.
    ''', '''
    Baris pertama berisi bilangan `x`; baris kedua berisi daftar langkah dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun list berisi `Pair<String, (Long) -> Long>` dari langkah yang valid (lambda yang menangkap N), sambil mencetak `skip <langkah>` untuk langkah yang tidak dikenal atau salah bentuk, yang tidak dimasukkan. Lalu terapkan fungsinya secara berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`.
    '''),
    '''
    fun main() {
        var x = readln().toLong()
        val steps = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }
        val pipeline = mutableListOf<Pair<String, (Long) -> Long>>()
        @TODO@
        println("result $x")
    }
    ''',
    '''
    fun build(step: String): ((Long) -> Long)? {
        val parts = step.split(":")
        val n = parts.getOrNull(1)?.toLongOrNull()
        return when {
            step == "neg" -> { v -> -v }
            step == "sq" -> { v -> v * v }
            parts.size == 2 && n != null && parts[0] == "add" -> { v -> v + n }
            parts.size == 2 && n != null && parts[0] == "mul" -> { v -> v * n }
            else -> null
        }
    }

    fun main() {
        var x = readln().toLong()
        val steps = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }
        val pipeline = mutableListOf<Pair<String, (Long) -> Long>>()
        for (step in steps) {
            val fn = build(step)
            if (fn == null) println("skip $step") else pipeline += step to fn
        }
        for ((name, fn) in pipeline) {
            x = fn(x)
            println("$name -> $x")
        }
        println("result $x")
    }
    ''',
    ct('functional', 1),
    ('''
    **Theory.** `(Long) -> Long` is a function type, and the lambda `{ v -> v + n }` **captures** `n`, so each step remembers its own number after `build` returns. Returning `null` for an invalid step keeps parsing in one place, and the nullable function type `((Long) -> Long)?` documents that.

    **Practice.** Storing the step name next to the function in a `Pair` lets the second loop print what it applies.
    ''', '''
    **Teori.** `(Long) -> Long` adalah tipe fungsi, dan lambda `{ v -> v + n }` **menangkap** `n`, jadi setiap langkah mengingat bilangannya sendiri setelah `build` selesai. Mengembalikan `null` untuk langkah yang tidak valid menjaga parsing tetap di satu tempat, dan tipe fungsi nullable `((Long) -> Long)?` mendokumentasikannya.

    **Praktik.** Menyimpan nama langkah di samping fungsinya dalam `Pair` membuat loop kedua bisa mencetak apa yang diterapkannya.
    ''')),
])
