import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'kotlin'

exam(L, 'collections', [
  Q(('What does `listOf(1, 2)[5]` do?', 'Apa yang dilakukan `listOf(1, 2)[5]`?'),
    [('Throws IndexOutOfBoundsException', 'Melempar IndexOutOfBoundsException'), ('Returns null', 'Mengembalikan null'), ('Returns 0', 'Mengembalikan 0')], 0,
    ('getOrNull(5) returns null.', 'getOrNull(5) mengembalikan null.')),
  Q(('Which creates a list you can add to?', 'Mana yang membuat list yang bisa ditambah?'),
    [('mutableListOf()', 'mutableListOf()'), ('listOf()', 'listOf()'), ('emptyList()', 'emptyList()')], 0,
    ('List is a read-only interface.', 'List adalah interface hanya-baca.')),
  Q(('What does `compareByDescending<P> { it.score }.thenBy { it.name }` sort by?', 'Berdasarkan apa `compareByDescending<P> { it.score }.thenBy { it.name }` mengurutkan?'),
    [('Score from high to low, then name', 'Skor dari tinggi ke rendah, lalu nama'), ('Name, then score', 'Nama, lalu skor'), ('Score from low to high', 'Skor dari rendah ke tinggi')], 0,
    ('thenBy breaks ties.', 'thenBy memutus seri.')),
], [
  T(('Leaderboard', 'Papan peringkat'),
    ('''
    Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).
    ''', '''
    Setiap baris berisi `nama skor`. Cetak pemain yang diurutkan berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat sesuai jumlahnya (1, 2, 2, 4).
    '''),
    '''
    data class Player(val name: String, val score: Int)

    fun main() {
        val players = generateSequence(::readlnOrNull).map { line ->
            val (name, score) = line.split(" ")
            Player(name, score.toInt())
        }.toList()
        @TODO@
    }
    ''',
    '''
    data class Player(val name: String, val score: Int)

    fun main() {
        val players = generateSequence(::readlnOrNull).map { line ->
            val (name, score) = line.split(" ")
            Player(name, score.toInt())
        }.toList()
        val ranked = players.sortedWith(compareByDescending<Player> { it.score }.thenBy { it.name })
        var rank = 0
        ranked.forEachIndexed { i, p ->
            if (i == 0 || p.score != ranked[i - 1].score) rank = i + 1
            println("$rank. ${p.name} ${p.score}")
        }
    }
    ''',
    ct('collections', 0),
    ('''
    **Theory.** `compareByDescending { it.score }.thenBy { it.name }` builds one comparator from two keys: score from high to low, then name. A rank changes only when the score changes, and then it jumps to the position `i + 1`, which skips the shared places.

    **Practice.** `sortedWith` returns a new list, so `players` keeps the input order.
    ''', '''
    **Teori.** `compareByDescending { it.score }.thenBy { it.name }` membangun satu comparator dari dua key: skor dari tinggi ke rendah, lalu nama. Peringkat hanya berubah ketika skornya berubah, lalu ia melompat ke posisi `i + 1`, yang melewati tempat yang dipakai bersama.

    **Praktik.** `sortedWith` mengembalikan list baru, jadi `players` tetap mengikuti urutan input.
    ''')),
  T(('Rotate and window', 'Rotasi dan jendela'),
    ('''
    The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.
    ''', '''
    Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang dirotasi ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 bilangan berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai bilangan yang dipisah spasi.
    '''),
    '''
    fun main() {
        val nums = readln().split(" ").map { it.toInt() }
        val k = readln().toInt()
        @TODO@
    }
    ''',
    '''
    fun main() {
        val nums = readln().split(" ").map { it.toInt() }
        val k = readln().toInt()
        val shift = k % nums.size
        println((nums.drop(shift) + nums.take(shift)).joinToString(" "))
        println(if (nums.size < 3) "too short" else nums.windowed(3).maxOf { it.sum() })
    }
    ''',
    ct('collections', 1),
    ('''
    **Theory.** `k % nums.size` removes full turns, so rotating by 5 on 2 items is the same as rotating by 1. `drop` and `take` return new lists and `+` joins them, leaving `nums` unchanged for the second part. `windowed(3)` lists every run of three neighbours, and `maxOf { it.sum() }` picks the best window.

    **Practice.** Starting from the windows themselves, not from 0, handles lists of only negative numbers.
    ''', '''
    **Teori.** `k % nums.size` membuang putaran penuh, jadi rotasi 5 pada 2 item sama dengan rotasi 1. `drop` dan `take` mengembalikan list baru dan `+` menggabungkannya, sehingga `nums` tidak berubah untuk bagian kedua. `windowed(3)` mendaftar setiap deret tiga tetangga, dan `maxOf { it.sum() }` memilih jendela terbaik.

    **Praktik.** Memulai dari jendela itu sendiri, bukan dari 0, menangani list yang isinya bilangan negatif semua.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('What does `map.getValue("x")` do for a missing key?', 'Apa yang dilakukan `map.getValue("x")` untuk key yang tidak ada?'),
    [('Throws NoSuchElementException', 'Melempar NoSuchElementException'), ('Returns null', 'Mengembalikan null'), ('Returns 0', 'Mengembalikan 0')], 0,
    ('map["x"] returns null.', 'map["x"] mengembalikan null.')),
  Q(('Which order does `mutableMapOf()` keep?', 'Urutan mana yang dijaga `mutableMapOf()`?'),
    [('Insertion order', 'Urutan penyisipan'), ('Sorted by key', 'Terurut menurut key'), ('No order', 'Tanpa urutan')], 0,
    ('toSortedMap() sorts by key.', 'toSortedMap() mengurutkan menurut key.')),
  Q(('What does `setOf(1, 2) intersect setOf(2, 3)` return?', 'Apa yang dikembalikan `setOf(1, 2) intersect setOf(2, 3)`?'),
    [('[2]', '[2]'), ('[1, 2, 3]', '[1, 2, 3]'), ('[1, 3]', '[1, 3]')], 0,
    ('union and subtract are the others.', 'union dan subtract adalah yang lain.')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>` in lower case, ties broken alphabetically. Print fewer if there are fewer distinct words.
    ''', '''
    Baca seluruh teks. Hitung kata tanpa membedakan huruf besar/kecil, dengan kata adalah deretan huruf ASCII (karakter lain memisahkan kata). Cetak 3 kata paling sering sebagai `<kata> <jumlah>` dalam huruf kecil, seri diurutkan menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.
    '''),
    '''
    fun main() {
        val text = generateSequence(::readlnOrNull).joinToString("\\n")
        @TODO@
    }
    ''',
    '''
    fun main() {
        val text = generateSequence(::readlnOrNull).joinToString("\\n")
        val counts = Regex("[a-z]+").findAll(text.lowercase()).map { it.value }.groupingBy { it }.eachCount()
        counts.entries
            .sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key })
            .take(3)
            .forEach { (word, n) -> println("$word $n") }
    }
    ''',
    ct('maps-sets', 0),
    ('''
    **Theory.** `Regex("[a-z]+").findAll` returns every run of letters in the lower-cased text, so `dog's` gives `dog` and `s`. `groupingBy { it }.eachCount()` builds the counts in one call. Sorting the entries by count (descending) and then by word, and taking three, gives the answer.

    **Practice.** A map entry can be destructured into `(word, n)` in the lambda.
    ''', '''
    **Teori.** `Regex("[a-z]+").findAll` mengembalikan setiap deretan huruf di teks yang sudah dikecilkan, jadi `dog's` memberi `dog` dan `s`. `groupingBy { it }.eachCount()` membangun hitungannya dalam satu panggilan. Mengurutkan entri berdasarkan jumlah (menurun) lalu berdasarkan kata, kemudian mengambil tiga, memberi jawabannya.

    **Praktik.** Entri map bisa dibongkar menjadi `(word, n)` di dalam lambda.
    ''')),
  T(('Class overlap', 'Irisan kelas'),
    ('''
    The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use sets.
    ''', '''
    Baris pertama berisi daftar siswa kelas A, baris kedua kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing dengan nama terurut dan dipisah `, `, atau `-` jika kosong. Pakai set.
    '''),
    '''
    fun readSet(): Set<String> = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }.toSet()

    fun main() {
        val a = readSet()
        val b = readSet()
        @TODO@
    }
    ''',
    '''
    fun readSet(): Set<String> = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }.toSet()

    fun show(names: Set<String>) = if (names.isEmpty()) "-" else names.sorted().joinToString(", ")

    fun main() {
        val a = readSet()
        val b = readSet()
        println("both: ${show(a intersect b)}")
        println("only A: ${show(a - b)}")
        println("only B: ${show(b - a)}")
    }
    ''',
    ct('maps-sets', 1),
    ('''
    **Theory.** `toSet()` drops duplicates, so `x x y` becomes `{x, y}`. `intersect` and `-` return **new** sets and leave `a` and `b` unchanged, so all three lines use the original sets. A missing line gives `null` from `readlnOrNull()`, and `?: ""` turns it into an empty set.

    **Practice.** One `show` helper handles sorting, joining and the `-` case.
    ''', '''
    **Teori.** `toSet()` membuang duplikat, jadi `x x y` menjadi `{x, y}`. `intersect` dan `-` mengembalikan set **baru** dan membiarkan `a` dan `b` tidak berubah, jadi ketiga baris memakai set aslinya. Baris yang tidak ada memberi `null` dari `readlnOrNull()`, dan `?: ""` mengubahnya menjadi set kosong.

    **Praktik.** Satu fungsi bantu `show` menangani pengurutan, penggabungan, dan kasus `-`.
    ''')),
])

exam(L, 'oop', [
  Q(('What does `var balance = 0L; private set` inside a class mean?', 'Apa arti `var balance = 0L; private set` di dalam class?'),
    [('Readable everywhere, changeable only inside the class', 'Bisa dibaca di mana saja, hanya bisa diubah di dalam class'), ('Private to read and write', 'Privat untuk dibaca dan ditulis'), ('A constant', 'Konstanta')], 0,
    ('This protects the class rules.', 'Ini melindungi aturan class.')),
  Q(('What do two data class objects with equal properties give with `==`?', 'Apa hasil `==` untuk dua objek data class dengan property yang sama?'),
    [('true', 'true'), ('false', 'false'), ('A compile error', 'Error kompilasi')], 0,
    ('=== would be false: two objects.', '=== akan false: dua objek.')),
  Q(('What lets `Money(1) + Money(2)` compile?', 'Apa yang membuat `Money(1) + Money(2)` bisa dikompilasi?'),
    [('An `operator fun plus` in Money', '`operator fun plus` di Money'), ('Nothing, it always works', 'Tidak ada, selalu bisa'), ('Making Money a data class', 'Menjadikan Money data class')], 0,
    ('Operators map to named functions.', 'Operator dipetakan ke fungsi bernama.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Write `class Account(val owner: String)` with `var balance: Long` that has a `private set`, `fun deposit(amount: Long)` and `fun withdraw(amount: Long): Boolean` (returns false and changes nothing when funds are short). The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.
    ''', '''
    Tulis `class Account(val owner: String)` dengan `var balance: Long` yang punya `private set`, `fun deposit(amount: Long)`, dan `fun withdraw(amount: Long): Boolean` (mengembalikan false dan tidak mengubah apa pun jika dana kurang). Baris input pertama adalah pemilik; baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.
    '''),
    '''
    class Account(val owner: String) {
        @TODO@
        val balance: Long = 0
    }

    fun main() {
        val account = Account(readln())
        for (line in generateSequence(::readlnOrNull)) {
            val (command, amount) = line.split(" ")
        }
        println("${account.owner}: ${account.balance}")
    }
    ''',
    '''
    class Account(val owner: String) {
        var balance: Long = 0
            private set

        fun deposit(amount: Long) {
            balance += amount
        }

        fun withdraw(amount: Long): Boolean {
            if (amount > balance) return false
            balance -= amount
            return true
        }
    }

    fun main() {
        val account = Account(readln())
        for (line in generateSequence(::readlnOrNull)) {
            val (command, amount) = line.split(" ")
            val ok = if (command == "deposit") {
                account.deposit(amount.toLong())
                true
            } else {
                account.withdraw(amount.toLong())
            }
            println(if (ok) "ok ${account.balance}" else "error: insufficient funds (${account.balance})")
        }
        println("${account.owner}: ${account.balance}")
    }
    ''',
    ct('oop', 0),
    ('''
    **Theory.** With `private set`, code outside the class can read `balance` but not assign it, so the only way to lower it is `withdraw`, which refuses to go below zero: encapsulation. `val owner` in the constructor is a read-only property.

    **Practice.** Returning `Boolean` from `withdraw` lets the caller decide what to print; the class never prints.
    ''', '''
    **Teori.** Dengan `private set`, kode di luar class bisa membaca `balance` tetapi tidak bisa memberinya nilai, jadi satu-satunya cara menurunkannya adalah `withdraw`, yang menolak turun di bawah nol: enkapsulasi. `val owner` di constructor adalah property hanya-baca.

    **Praktik.** Mengembalikan `Boolean` dari `withdraw` membuat pemanggil yang memutuskan apa yang dicetak; class-nya tidak pernah mencetak.
    ''')),
  T(('Money type', 'Tipe uang'),
    ('''
    Write `data class Money(val amount: Long) : Comparable<Money>` with `operator fun plus`, `operator fun times(n: Int)`, `compareTo`, and a `toString()` that returns `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.
    ''', '''
    Tulis `data class Money(val amount: Long) : Comparable<Money>` dengan `operator fun plus`, `operator fun times(n: Int)`, `compareTo`, dan `toString()` yang mengembalikan `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris input berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah semua>` dan `max <baris terbesar>`.
    '''),
    '''
    data class Money(val amount: Long) {
        @TODO@
    }

    fun main() {
        val lines = mutableListOf<Money>()
        for (line in generateSequence(::readlnOrNull)) {
            val (price, qty) = line.split(" ")
        }
    }
    ''',
    '''
    data class Money(val amount: Long) : Comparable<Money> {
        operator fun plus(other: Money) = Money(amount + other.amount)
        operator fun times(n: Int) = Money(amount * n)
        override fun compareTo(other: Money) = amount.compareTo(other.amount)
        override fun toString() = "Rp" + amount.toString().reversed().chunked(3).joinToString(".").reversed()
    }

    fun main() {
        val lines = mutableListOf<Money>()
        for (line in generateSequence(::readlnOrNull)) {
            val (price, qty) = line.split(" ")
            val unit = Money(price.toLong())
            val total = unit * qty.toInt()
            lines += total
            println("$qty x $unit = $total")
        }
        println("total ${lines.fold(Money(0)) { sum, m -> sum + m }}")
        println("max ${lines.max()}")
    }
    ''',
    ct('oop', 1),
    ('''
    **Theory.** `operator fun plus` and `times` give `Money` the `+` and `*` operators, each returning a new value. Implementing `Comparable<Money>` is what `max()` needs. The thousands separator is built by reversing the digits, cutting them into groups of three with `chunked(3)`, joining with `.` and reversing back, which works whatever the server's locale is.

    **Practice.** `fold(Money(0)) { sum, m -> sum + m }` sums the lines with the `+` you defined.
    ''', '''
    **Teori.** `operator fun plus` dan `times` memberi `Money` operator `+` dan `*`, masing-masing mengembalikan nilai baru. Mengimplementasikan `Comparable<Money>` itulah yang dibutuhkan `max()`. Pemisah ribuan dibangun dengan membalik digit, memotongnya per tiga dengan `chunked(3)`, menggabungkan dengan `.`, lalu membaliknya kembali, yang bekerja apa pun locale server-nya.

    **Praktik.** `fold(Money(0)) { sum, m -> sum + m }` menjumlahkan baris dengan `+` yang kamu definisikan.
    ''')),
])

exam(L, 'interfaces', [
  Q(('Can an interface provide a method body?', 'Bisakah interface menyediakan badan method?'),
    [('Yes, as a default implementation', 'Ya, sebagai implementasi bawaan'), ('No', 'Tidak'), ('Only for abstract classes', 'Hanya untuk class abstrak')], 0,
    ('Implementing classes may override it.', 'Class yang mengimplementasikan boleh meng-override-nya.')),
  Q(('What does `fun <T : Comparable<T>> largest(items: List<T>)` allow inside?', 'Apa yang diizinkan `fun <T : Comparable<T>> largest(items: List<T>)` di dalamnya?'),
    [('Comparing items with < and >', 'Membandingkan item dengan < dan >'), ('Adding items with +', 'Menjumlahkan item dengan +'), ('Nothing more', 'Tidak ada tambahan')], 0,
    ('The upper bound promises compareTo.', 'Batas atas menjanjikan compareTo.')),
  Q(('How do Kotlin strings "Ada" and "ada" compare?', 'Bagaimana string Kotlin "Ada" dan "ada" dibandingkan?'),
    [('By character codes, so "ada" is larger', 'Berdasarkan kode karakter, jadi "ada" lebih besar'), ('Equal', 'Sama'), ('By length', 'Berdasarkan panjang')], 0,
    ('compareTo(other, ignoreCase = true) ignores case.', 'compareTo(other, ignoreCase = true) mengabaikan huruf besar/kecil.')),
], [
  T(('Priced items', 'Barang berharga'),
    ('''
    Write `interface Priced` with `val price: Long`, `val label: String` and a default `fun line() = "<label>: <price>"`. Implement it in `class Food(name, cost)` (label is the name) and `class Ticket(event, seats, each)` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them in a `List<Priced>`, print each `line()`, then `total <sum>`.
    ''', '''
    Tulis `interface Priced` dengan `val price: Long`, `val label: String`, dan `fun line() = "<label>: <harga>"` bawaan. Implementasikan di `class Food(name, cost)` (label adalah namanya) dan `class Ticket(event, seats, each)` (label `<acara> x<kursi>`, harga kursi × harga satuan). Baris input berisi `food NAMA HARGA` atau `ticket ACARA KURSI SATUAN`. Simpan di `List<Priced>`, cetak setiap `line()`, lalu `total <jumlah>`.
    '''),
    '''
    interface Priced {
        @TODO@
    }

    fun main() {
        val items = mutableListOf<Priced>()
        for (line in generateSequence(::readlnOrNull)) {
            val p = line.split(" ")
        }
    }
    ''',
    '''
    interface Priced {
        val price: Long
        val label: String
        fun line() = "$label: $price"
    }

    class Food(name: String, cost: Long) : Priced {
        override val label = name
        override val price = cost
    }

    class Ticket(private val event: String, private val seats: Int, private val each: Long) : Priced {
        override val label get() = "$event x$seats"
        override val price get() = seats * each
    }

    fun main() {
        val items = mutableListOf<Priced>()
        for (line in generateSequence(::readlnOrNull)) {
            val p = line.split(" ")
            items += if (p[0] == "food") Food(p[1], p[2].toLong()) else Ticket(p[1], p[2].toInt(), p[3].toLong())
        }
        items.forEach { println(it.line()) }
        println("total ${items.sumOf { it.price }}")
    }
    ''',
    ct('interfaces', 0),
    ('''
    **Theory.** The interface declares two abstract properties and a default `line()` written only in terms of them. `Food` stores its values, while `Ticket` computes them with getters, yet code holding a `List<Priced>` treats both the same. New kinds of item need no change to `line()` or the total.

    **Practice.** `override val price get() = …` computes the value on each read, so it stays consistent with `seats` and `each`.
    ''', '''
    **Teori.** Interface itu mendeklarasikan dua property abstrak dan `line()` bawaan yang hanya ditulis dengan keduanya. `Food` menyimpan nilainya, sedangkan `Ticket` menghitungnya dengan getter, tetapi kode yang memegang `List<Priced>` memperlakukan keduanya sama. Jenis barang baru tidak butuh perubahan pada `line()` atau total.

    **Praktik.** `override val price get() = …` menghitung nilainya setiap kali dibaca, jadi tetap konsisten dengan `seats` dan `each`.
    ''')),
  T(('Generic largest', 'Terbesar generik'),
    ('''
    Write `fun <T : Comparable<T>> largest(items: List<T>): T?` returning the largest element (the first one on ties) or `null` for an empty list, without using `max`. The input has three lines: integers, then decimals, then words (any may be empty). Print `largest: <value>` or `largest: none` for each line.
    ''', '''
    Tulis `fun <T : Comparable<T>> largest(items: List<T>): T?` yang mengembalikan elemen terbesar (yang pertama jika seri) atau `null` untuk list kosong, tanpa memakai `max`. Input terdiri dari tiga baris: bilangan bulat, lalu bilangan desimal, lalu kata (setiap baris boleh kosong). Cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.
    '''),
    '''
    fun <T : Comparable<T>> largest(items: List<T>): T? {
        @TODO@
        return null
    }

    fun words() = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }

    fun main() {
        val ints = words().map { it.toInt() }
        val doubles = words().map { it.toDouble() }
        val texts = words()
    }
    ''',
    '''
    fun <T : Comparable<T>> largest(items: List<T>): T? {
        var best: T? = null
        for (item in items) {
            if (best == null || item > best) best = item
        }
        return best
    }

    fun words() = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }

    fun main() {
        val ints = words().map { it.toInt() }
        val doubles = words().map { it.toDouble() }
        val texts = words()
        for (best in listOf(largest(ints), largest(doubles), largest(texts))) {
            println("largest: ${best ?: "none"}")
        }
    }
    ''',
    ct('interfaces', 1),
    ('''
    **Theory.** The upper bound `T : Comparable<T>` is what allows `item > best` inside the generic function; `Int`, `Double` and `String` all qualify. Strings compare by character codes, so `ada` is larger than `Ada`. Replacing only when strictly greater keeps the first element on ties, and the nullable return type covers the empty list.

    **Practice.** `best ?: "none"` prints the fallback only for `null`.
    ''', '''
    **Teori.** Batas atas `T : Comparable<T>` itulah yang mengizinkan `item > best` di dalam fungsi generik; `Int`, `Double`, dan `String` semuanya memenuhi syarat. String dibandingkan berdasarkan kode karakter, jadi `ada` lebih besar daripada `Ada`. Mengganti hanya ketika benar-benar lebih besar mempertahankan elemen pertama jika seri, dan tipe kembalian nullable mencakup list kosong.

    **Praktik.** `best ?: "none"` mencetak nilai cadangan hanya untuk `null`.
    ''')),
])
