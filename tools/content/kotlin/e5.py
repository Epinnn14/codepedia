import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'kotlin'

exam(L, 'memory', [
  Q(('After `val b = a` (a MutableList), what does `b.add(1)` change?', 'Setelah `val b = a` (sebuah MutableList), apa yang diubah `b.add(1)`?'),
    [('The one list both refer to', 'Satu list yang dirujuk keduanya'), ('Only b', 'Hanya b'), ('Nothing', 'Tidak ada')], 0,
    ('a.toMutableList() would copy.', 'a.toMutableList() akan menyalin.')),
  Q(('What does `===` check?', 'Apa yang diperiksa `===`?'),
    [('Whether two references point at the same object', 'Apakah dua referensi menunjuk ke objek yang sama'), ('Equal values', 'Nilai yang sama'), ('Equal types', 'Tipe yang sama')], 0,
    ('== calls equals.', '== memanggil equals.')),
  Q(('Who frees objects on the JVM?', 'Siapa yang membebaskan objek di JVM?'),
    [('The garbage collector, once they are unreachable', 'Garbage collector, setelah objeknya tidak terjangkau'), ('You, with free()', 'Kamu, dengan free()'), ('use { }', 'use { }')], 0,
    ('use closes resources, not memory.', 'use menutup sumber daya, bukan memori.')),
], [
  T(('Linked stack', 'Stack berantai'),
    ('''
    Implement a stack of Ints as a linked list: `class Node(val value: Int, val below: Node?)` and `class LinkedStack` holding the top node and a size. Provide `push(v: Int)`, `pop(): Int?` and `peek(): Int?` (both `null` when empty) and a read-only `size`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <size>`. Do not use a collection for the stack.
    ''', '''
    Implementasikan stack berisi Int sebagai linked list: `class Node(val value: Int, val below: Node?)` dan `class LinkedStack` yang memegang node teratas dan ukurannya. Sediakan `push(v: Int)`, `pop(): Int?` dan `peek(): Int?` (keduanya `null` jika kosong), serta `size` yang hanya-baca. Setiap baris input berisi `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <ukuran>`. Jangan memakai koleksi untuk stack-nya.
    '''),
    '''
    class Node(val value: Int, val below: Node?)

    class LinkedStack {
        @TODO@
        val size: Int = 0
    }

    fun main() {
        val stack = LinkedStack()
        for (line in generateSequence(::readlnOrNull)) {
            val parts = line.split(" ")
        }
        println("left ${stack.size}")
    }
    ''',
    '''
    class Node(val value: Int, val below: Node?)

    class LinkedStack {
        private var top: Node? = null
        var size = 0
            private set

        fun push(v: Int) {
            top = Node(v, top)
            size++
        }

        fun pop(): Int? {
            val node = top ?: return null
            top = node.below
            size--
            return node.value
        }

        fun peek(): Int? = top?.value
    }

    fun main() {
        val stack = LinkedStack()
        for (line in generateSequence(::readlnOrNull)) {
            val parts = line.split(" ")
            when (parts[0]) {
                "push" -> stack.push(parts[1].toInt())
                "pop" -> println(stack.pop()?.let { "popped $it" } ?: "empty")
                else -> println(stack.peek()?.let { "peeked $it" } ?: "empty")
            }
        }
        println("left ${stack.size}")
    }
    ''',
    ct('memory', 0),
    ('''
    **Theory.** Each `Node` holds a reference to the node below it, so the stack is a chain of objects on the heap. `push` creates a node pointing at the old top; `pop` moves `top` to `top.below`. The popped node is no longer reachable, so the garbage collector frees it later. Nodes never change; only `top` does.

    **Practice.** `val node = top ?: return null` handles the empty case in one line, and `node` is non-null afterwards.
    ''', '''
    **Teori.** Setiap `Node` memegang referensi ke node di bawahnya, jadi stack-nya adalah rantai objek di heap. `push` membuat node yang menunjuk ke puncak lama; `pop` memindahkan `top` ke `top.below`. Node yang di-pop tidak terjangkau lagi, jadi garbage collector membebaskannya nanti. Node tidak pernah berubah; hanya `top` yang berubah.

    **Praktik.** `val node = top ?: return null` menangani kasus kosong dalam satu baris, dan `node` bukan-null setelahnya.
    ''')),
  T(('Shared playlist', 'Playlist bersama'),
    ('''
    Two users share one list: `val userA = mutableListOf<String>()` and `val userB = userA`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). Always go through the variable of the user named on the line. `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `same <true|false>` from `userA === userB`.
    ''', '''
    Dua pengguna berbagi satu list: `val userA = mutableListOf<String>()` dan `val userB = userA`. Setiap baris input berisi `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). Selalu lewat variabel milik user yang disebut di baris itu. `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `same <true|false>` dari `userA === userB`.
    '''),
    '''
    fun main() {
        val userA = mutableListOf<String>()
        val userB = userA
        for (line in generateSequence(::readlnOrNull)) {
            val parts = line.split(" ", limit = 3)
            val list = if (parts[0] == "a") userA else userB
            @TODO@
        }
        println("same ${userA === userB}")
    }
    ''',
    '''
    fun main() {
        val userA = mutableListOf<String>()
        val userB = userA
        for (line in generateSequence(::readlnOrNull)) {
            val parts = line.split(" ", limit = 3)
            val list = if (parts[0] == "a") userA else userB
            when (parts[1]) {
                "add" -> list.add(parts[2])
                "remove" -> if (!list.remove(parts[2])) println("not found")
                else -> println("${parts[0]}: ${if (list.isEmpty()) "empty" else list.joinToString(", ")}")
            }
        }
        println("same ${userA === userB}")
    }
    ''',
    ct('memory', 1, fix=lambda o: o.replace('owners 3', 'same true')),
    ('''
    **Theory.** `val userB = userA` copies the reference, not the list, so a song added through `b` is visible through `a`, and `===` is true because both names reach the same object. `MutableList.remove` deletes the first match and returns `false` when there was none.

    **Practice.** `split(" ", limit = 3)` stops after three pieces, so a song title with spaces stays whole.
    ''', '''
    **Teori.** `val userB = userA` menyalin referensinya, bukan list-nya, jadi lagu yang ditambah lewat `b` terlihat lewat `a`, dan `===` bernilai true karena kedua nama menjangkau objek yang sama. `MutableList.remove` menghapus kecocokan pertama dan mengembalikan `false` jika tidak ada.

    **Praktik.** `split(" ", limit = 3)` berhenti setelah tiga potong, jadi judul lagu yang berisi spasi tetap utuh.
    ''')),
])

exam(L, 'concurrency', [
  Q(('What does `delay` do inside a coroutine?', 'Apa yang dilakukan `delay` di dalam coroutine?'),
    [('Suspends the coroutine without blocking its thread', 'Menangguhkan coroutine tanpa memblokir thread-nya'), ('Blocks the thread', 'Memblokir thread'), ('Ends the coroutine', 'Mengakhiri coroutine')], 0,
    ('Thread.sleep blocks.', 'Thread.sleep memblokir.')),
  Q(('What does `sequence { yield(x) }` build?', 'Apa yang dibangun `sequence { yield(x) }`?'),
    [('A lazy sequence produced by a coroutine that pauses at each yield', 'Sequence malas yang dihasilkan coroutine yang berhenti di setiap yield'), ('A thread', 'Thread'), ('A list', 'List')], 0,
    ('Values are computed on demand.', 'Nilai dihitung sesuai permintaan.')),
  Q(('What does `AtomicInteger.incrementAndGet()` return?', 'Apa yang dikembalikan `AtomicInteger.incrementAndGet()`?'),
    [('The new value', 'Nilai baru'), ('The old value', 'Nilai lama'), ('Unit', 'Unit')], 0,
    ('getAndIncrement returns the old one.', 'getAndIncrement mengembalikan yang lama.')),
], [
  T(('Round-robin scheduler', 'Penjadwal round-robin'),
    ('''
    Simulate cooperative tasks with sequences. Each input line is `name work`. Write `fun job(work: Int): Iterator<Pair<Int, Int>>` using `iterator { yield(…) }` that, for each slice of at most 3 units, yields `ran to left`. The scheduler advances every unfinished job once per round, in input order, and prints `<name> ran <units>, <left> left`; when a slice leaves 0, it also prints `<name> finished at round <r>` and drops the job. Finish with `rounds <r>`.
    ''', '''
    Simulasikan task kooperatif dengan sequence. Setiap baris input berisi `nama kerja`. Tulis `fun job(work: Int): Iterator<Pair<Int, Int>>` memakai `iterator { yield(…) }` yang, untuk setiap potongan paling banyak 3 unit, menghasilkan `ran to left`. Penjadwal memajukan setiap job yang belum selesai sekali per ronde, sesuai urutan input, dan mencetak `<nama> ran <unit>, <sisa> left`; ketika sebuah potongan menyisakan 0, ia juga mencetak `<nama> finished at round <r>` dan membuang job itu. Akhiri dengan `rounds <r>`.
    '''),
    '''
    fun job(work: Int): Iterator<Pair<Int, Int>> = iterator {
        @TODO@
    }

    fun main() {
        val jobs = generateSequence(::readlnOrNull).map { line ->
            val (name, work) = line.split(" ")
            name to job(work.toInt())
        }.toMutableList()
        var round = 0
        println("rounds $round")
    }
    ''',
    '''
    fun job(work: Int): Iterator<Pair<Int, Int>> = iterator {
        var left = work
        while (left > 0) {
            val slice = minOf(3, left)
            left -= slice
            yield(slice to left)
        }
    }

    fun main() {
        val jobs = generateSequence(::readlnOrNull).map { line ->
            val (name, work) = line.split(" ")
            name to job(work.toInt())
        }.toMutableList()
        var round = 0
        while (jobs.isNotEmpty()) {
            round++
            jobs.removeAll { (name, steps) ->
                val (ran, left) = steps.next()
                println("$name ran $ran, $left left")
                if (left == 0) println("$name finished at round $round")
                left == 0
            }
        }
        println("rounds $round")
    }
    ''',
    ct('concurrency', 0),
    ('''
    **Theory.** `iterator { … }` runs its block as a coroutine: `yield` hands out one slice and suspends with `left` remembered, and the next call to `next()` resumes right after it. Advancing every job once per round is cooperative multitasking on one thread, the same idea that coroutines use for real work.

    **Practice.** `removeAll { … }` visits the jobs in order and drops those whose lambda returns `true`, so printing and removing happen in one pass.
    ''', '''
    **Teori.** `iterator { … }` menjalankan bloknya sebagai coroutine: `yield` menyerahkan satu potongan lalu menangguhkan diri dengan `left` tetap diingat, dan panggilan `next()` berikutnya melanjutkan tepat setelahnya. Memajukan setiap job sekali per ronde adalah multitasking kooperatif di satu thread, gagasan yang sama yang dipakai coroutine untuk pekerjaan sungguhan.

    **Praktik.** `removeAll { … }` mengunjungi job secara berurutan dan membuang yang lambda-nya mengembalikan `true`, jadi mencetak dan membuang terjadi dalam satu putaran.
    ''')),
  T(('Atomic counters', 'Penghitung atomik'),
    ('''
    A server counts visits for the pages `/home`, `/shop`, `/cart`, `/help` with one `AtomicInteger` per page, so many threads may update them. Each input line is a path: increment its counter with `incrementAndGet()` and print `<path> #<n>` with the new count, or `<path> 404` for unknown paths. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.
    ''', '''
    Sebuah server menghitung kunjungan untuk halaman `/home`, `/shop`, `/cart`, `/help` dengan satu `AtomicInteger` per halaman, sehingga banyak thread boleh memperbaruinya. Setiap baris input berisi path: tambah penghitungnya dengan `incrementAndGet()` lalu cetak `<path> #<n>` dengan jumlah barunya, atau `<path> 404` untuk path yang tidak dikenal. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah semua>`.
    '''),
    '''
    import java.util.concurrent.atomic.AtomicInteger

    val PAGES = listOf("/home", "/shop", "/cart", "/help")

    fun main() {
        val visits = PAGES.associateWith { AtomicInteger() }
        for (path in generateSequence(::readlnOrNull)) {
            @TODO@
        }
    }
    ''',
    '''
    import java.util.concurrent.atomic.AtomicInteger

    val PAGES = listOf("/home", "/shop", "/cart", "/help")

    fun main() {
        val visits = PAGES.associateWith { AtomicInteger() }
        for (path in generateSequence(::readlnOrNull)) {
            val counter = visits[path]
            println(if (counter == null) "$path 404" else "$path #${counter.incrementAndGet()}")
        }
        for ((page, count) in visits) {
            if (count.get() > 0) println("$page ${count.get()}")
        }
        println("total ${visits.values.sumOf { it.get() }}")
    }
    ''',
    ct('concurrency', 1),
    ('''
    **Theory.** `incrementAndGet()` adds one as a single atomic step and returns the **new** value, so two threads can never both read 1 and write 2. Using that returned value, instead of reading the counter again, gives each request its own number under contention. The map itself is never changed after it is built, so it is safe to share.

    **Practice.** `associateWith` builds the map in the order of `PAGES`, which is also the report order.
    ''', '''
    **Teori.** `incrementAndGet()` menambah satu sebagai satu langkah atomik dan mengembalikan nilai **baru**, jadi dua thread tidak akan sama-sama membaca 1 lalu menulis 2. Memakai nilai yang dikembalikan itu, alih-alih membaca penghitungnya lagi, memberi setiap permintaan nomornya sendiri ketika berebut. Map-nya sendiri tidak pernah diubah setelah dibangun, jadi aman dibagikan.

    **Praktik.** `associateWith` membangun map sesuai urutan `PAGES`, yang juga menjadi urutan laporan.
    ''')),
])

exam(L, 'testing', [
  Q(('Which argument comes first in `assertEquals`?', 'Argumen mana yang didahulukan di `assertEquals`?'),
    [('The expected value', 'Nilai harapan'), ('The actual value', 'Nilai hasil'), ('A message', 'Pesan')], 0,
    ('Swapping them makes failures misleading.', 'Menukarnya membuat pesan kegagalan menyesatkan.')),
  Q(('How do you test that code throws?', 'Bagaimana menguji bahwa kode melempar exception?'),
    [('`assertFailsWith<SomeException> { … }`', '`assertFailsWith<SomeException> { … }`'), ('`assertEquals(null, …)`', '`assertEquals(null, …)`'), ('You cannot', 'Tidak bisa')], 0,
    ('It returns the exception for more checks.', 'Ia mengembalikan exception-nya untuk pemeriksaan lanjutan.')),
  Q(('Which command runs a Gradle project\'s tests?', 'Perintah mana yang menjalankan tes proyek Gradle?'),
    [('./gradlew test', './gradlew test'), ('kotlin test', 'kotlin test'), ('npm test', 'npm test')], 0,
    ('Tests live in src/test/kotlin.', 'Tes tinggal di src/test/kotlin.')),
], [
  T(('Fix the bill splitter', 'Perbaiki pembagi tagihan'),
    ('''
    `splitBill(total: Long, people: Int): List<Long>?` should return each person's share, where the first `total % people` people pay one more so the shares add up to the total, or `null` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the function so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.
    ''', '''
    `splitBill(total: Long, people: Int): List<Long>?` seharusnya mengembalikan bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak agar jumlah semua bagian sama dengan total, atau `null` untuk 0 orang. Starter berisi versi yang salah dan test runner yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki fungsinya agar semua tes lulus. Lalu, untuk setiap baris input `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris dari runner harus tetap paling awal.
    '''),
    '''
    fun splitBill(total: Long, people: Int): List<Long>? {
        @TODO@
        if (people == 0) return null
        return List(people) { total / people }
    }

    fun runTests(): Int = listOf(
        splitBill(100, 4) == listOf(25L, 25L, 25L, 25L),
        splitBill(10, 3) == listOf(4L, 3L, 3L),
        splitBill(5, 0) == null,
    ).count { it }

    fun main() {
        println("tests ${runTests()}/3")
    }
    ''',
    '''
    fun splitBill(total: Long, people: Int): List<Long>? {
        if (people == 0) return null
        val base = total / people
        val extra = total % people
        return List(people) { i -> if (i < extra) base + 1 else base }
    }

    fun runTests(): Int = listOf(
        splitBill(100, 4) == listOf(25L, 25L, 25L, 25L),
        splitBill(10, 3) == listOf(4L, 3L, 3L),
        splitBill(5, 0) == null,
    ).count { it }

    fun main() {
        println("tests ${runTests()}/3")
        for (line in generateSequence(::readlnOrNull)) {
            val (total, people) = line.split(" ")
            val shares = splitBill(total.toLong(), people.toInt())
            println(shares?.joinToString(" ") ?: "error: no people")
        }
    }
    ''',
    ct('testing', 0),
    ('''
    **Theory.** The starter passed 2 of 3 tests: the failing case `splitBill(10, 3)` shows the remainder was lost (3 + 3 + 3 = 9). Spreading `total % people` extra units over the first people makes the shares add up. Lists compare by content with `==`, so the runner can compare whole results.

    **Practice.** `List(people) { i -> … }` builds each share from its index.
    ''', '''
    **Teori.** Starter lulus 2 dari 3 tes: kasus yang gagal `splitBill(10, 3)` menunjukkan bahwa sisanya hilang (3 + 3 + 3 = 9). Membagikan `total % people` unit tambahan ke orang-orang pertama membuat jumlah semua bagian pas. List dibandingkan berdasarkan isinya dengan `==`, jadi runner bisa membandingkan hasil utuh.

    **Praktik.** `List(people) { i -> … }` membangun setiap bagian dari indeksnya.
    ''')),
  T(('Check helper', 'Fungsi bantu pemeriksa'),
    ('''
    Write `class Checker` with `fun <T> check(name: String, got: T, want: T)` that prints `ok <name>` when the values are equal, or `FAIL <name>: got <got>, want <want>`, and counts passes and failures, plus `fun summary()` returning `<passed> passed, <failed> failed`. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it as a `Long`, call `check`, and finish with the summary.
    ''', '''
    Tulis `class Checker` dengan `fun <T> check(name: String, got: T, want: T)` yang mencetak `ok <nama>` ketika nilainya sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan menghitung yang lulus dan gagal, serta `fun summary()` yang mengembalikan `<lulus> passed, <gagal> failed`. Setiap baris input berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` berisi bilangan bulat (yang pertama boleh negatif). Hitung sebagai `Long`, panggil `check`, lalu akhiri dengan ringkasannya.
    '''),
    '''
    class Checker {
        @TODO@
        fun summary() = ""
    }

    fun main() {
        val checker = Checker()
        for (line in generateSequence(::readlnOrNull)) {
            val (name, expr, want) = line.split(" ")
        }
        println(checker.summary())
    }
    ''',
    '''
    class Checker {
        private var passed = 0
        private var failed = 0

        fun <T> check(name: String, got: T, want: T) {
            if (got == want) {
                passed++
                println("ok $name")
            } else {
                failed++
                println("FAIL $name: got $got, want $want")
            }
        }

        fun summary() = "$passed passed, $failed failed"
    }

    val EXPR = Regex("""(-?\\d+)([-+*])(-?\\d+)""")

    fun evaluate(expr: String): Long {
        val (a, op, b) = EXPR.matchEntire(expr)!!.destructured
        return when (op) {
            "+" -> a.toLong() + b.toLong()
            "-" -> a.toLong() - b.toLong()
            else -> a.toLong() * b.toLong()
        }
    }

    fun main() {
        val checker = Checker()
        for (line in generateSequence(::readlnOrNull)) {
            val (name, expr, want) = line.split(" ")
            checker.check(name, evaluate(expr), want.toLong())
        }
        println(checker.summary())
    }
    ''',
    ct('testing', 1),
    ('''
    **Theory.** A check is useful only if a failure shows both values. `==` in a generic function calls `equals`, which compares numbers, strings and data classes by value. Keeping the counters as private properties of an object avoids global state.

    **Practice.** `matchEntire(expr)!!.destructured` splits the expression into its three captured groups in one line; the first group's optional `-` reads `-3+1` correctly.
    ''', '''
    **Teori.** Pemeriksaan hanya berguna jika kegagalan menampilkan kedua nilai. `==` di fungsi generik memanggil `equals`, yang membandingkan bilangan, string, dan data class berdasarkan nilai. Menyimpan penghitung sebagai property privat sebuah objek menghindari state global.

    **Praktik.** `matchEntire(expr)!!.destructured` memecah ekspresi menjadi tiga grup tangkapannya dalam satu baris; `-` opsional di grup pertama membuat `-3+1` terbaca dengan benar.
    ''')),
])

exam(L, 'idioms', [
  Q(('Which should be the default for variables and collections?', 'Mana yang sebaiknya menjadi bawaan untuk variabel dan koleksi?'),
    [('val and read-only collections', 'val dan koleksi hanya-baca'), ('var and mutable collections', 'var dan koleksi yang bisa diubah'), ('lateinit var', 'lateinit var')], 0,
    ('Mutability where state really changes.', 'Mutabilitas di tempat state memang berubah.')),
  Q(('How do you "change" one field of a data class value?', 'Bagaimana "mengubah" satu field dari nilai data class?'),
    [('`value.copy(field = x)`', '`value.copy(field = x)`'), ('Assign to a val', 'Memberi nilai ke val'), ('Use a setter', 'Memakai setter')], 0,
    ('copy returns a new object.', 'copy mengembalikan objek baru.')),
  Q(('What replaces overloads for optional parameters in Kotlin?', 'Apa yang menggantikan overload untuk parameter opsional di Kotlin?'),
    [('Default and named arguments', 'Argumen bawaan dan bernama'), ('Builders only', 'Hanya builder'), ('vararg', 'vararg')], 0,
    ('Callers name what they change.', 'Pemanggil menyebut nama yang mereka ubah.')),
], [
  T(('Refactor to idioms', 'Refaktor ke idiom'),
    ('''
    The starter works but is written like Java 1.4 (index loop, a magic sentinel for the maximum, string concatenation). Rewrite `fun summary(nums: List<Long>): String` with collection functions and a template. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that are whole numbers, and print the summary.
    ''', '''
    Starter-nya berjalan tetapi ditulis seperti Java 1.4 (loop indeks, bilangan ajaib sebagai penanda maksimum, penggabungan string). Tulis ulang `fun summary(nums: List<Long>): String` dengan fungsi koleksi dan template. Ia mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berisi `-` jika kosong. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat, lalu cetak ringkasannya.
    '''),
    '''
    fun summary(nums: List<Long>): String {
        @TODO@
        var sum = 0L
        var max = -999_999_999_999L
        var evens = 0
        for (i in 0 until nums.size) {
            sum = sum + nums[i]
            if (nums[i] > max) max = nums[i]
            if (nums[i] % 2 == 0L) evens = evens + 1
        }
        val maxText = if (max == -999_999_999_999L) "-" else max.toString()
        return "count=" + nums.size + " sum=" + sum + " max=" + maxText + " evens=" + evens
    }

    fun main() {
        val nums = mutableListOf<Long>()
        for (line in generateSequence(::readlnOrNull)) {
            val value = line.trim().toLongOrNull()
            if (value != null) nums.add(value)
        }
        println(summary(nums))
    }
    ''',
    '''
    fun summary(nums: List<Long>): String =
        "count=${nums.size} sum=${nums.sum()} max=${nums.maxOrNull() ?: "-"} evens=${nums.count { it % 2 == 0L }}"

    fun main() {
        val nums = generateSequence(::readlnOrNull).mapNotNull { it.trim().toLongOrNull() }.toList()
        println(summary(nums))
    }
    ''',
    ct('idioms', 0),
    ('''
    **Theory.** The sentinel `-999_999_999_999` is a bug waiting to happen: a list that really contains that number would print `-`. `maxOrNull()` returns `null` for an empty list and `?: "-"` states the real condition. `sum()`, `count { }` and `mapNotNull` (map and drop `null`s) each name what the old loop did by hand.

    **Practice.** One template replaces a chain of `+` and keeps the output format in one place.
    ''', '''
    **Teori.** Penanda `-999_999_999_999` adalah bug yang tinggal menunggu waktu: list yang benar-benar berisi bilangan itu akan mencetak `-`. `maxOrNull()` mengembalikan `null` untuk list kosong dan `?: "-"` menyatakan kondisi sebenarnya. `sum()`, `count { }`, dan `mapNotNull` (map lalu buang `null`) masing-masing menamai apa yang dilakukan loop lama secara manual.

    **Praktik.** Satu template menggantikan rantai `+` dan menjaga format output di satu tempat.
    ''')),
  T(('Orders with defaults', 'Pesanan dengan nilai bawaan'),
    ('''
    Define `data class Order(val item: String = "unknown", val qty: Int = 1, val express: Boolean = false, val note: String? = null)` with a `toString()` returning `<qty>x <item>`, followed by ` (express)` when express is true, then ` - <note>` when a note is present. Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); start from `Order()` and apply each valid pair with `copy`. Unknown keys and bad values (`qty` must be an integer, `express` must be `true` or `false`) are ignored.
    ''', '''
    Definisikan `data class Order(val item: String = "unknown", val qty: Int = 1, val express: Boolean = false, val note: String? = null)` dengan `toString()` yang mengembalikan `<qty>x <item>`, diikuti ` (express)` jika express bernilai true, lalu ` - <note>` jika ada catatan. Setiap baris input berisi pasangan `key=value` dipisah spasi (`item`, `qty`, `express`, `note`); mulai dari `Order()` lalu terapkan setiap pasangan yang valid dengan `copy`. Key yang tidak dikenal dan nilai yang buruk (`qty` harus bilangan bulat, `express` harus `true` atau `false`) diabaikan.
    '''),
    '''
    data class Order(val item: String = "unknown") {
        @TODO@
    }

    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            var order = Order()
            println(order)
        }
    }
    ''',
    '''
    data class Order(val item: String = "unknown", val qty: Int = 1, val express: Boolean = false, val note: String? = null) {
        override fun toString() = buildString {
            append("${qty}x $item")
            if (express) append(" (express)")
            note?.let { append(" - $it") }
        }
    }

    fun Order.apply(key: String, value: String): Order = when (key) {
        "item" -> copy(item = value)
        "note" -> copy(note = value)
        "qty" -> value.toIntOrNull()?.let { copy(qty = it) } ?: this
        "express" -> value.toBooleanStrictOrNull()?.let { copy(express = it) } ?: this
        else -> this
    }

    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val order = line.split(" ").filter { '=' in it }.fold(Order()) { o, pair ->
                o.apply(pair.substringBefore('='), pair.substringAfter('='))
            }
            println(order)
        }
    }
    ''',
    ct('idioms', 1),
    ('''
    **Theory.** Default parameter values put the defaults in one place, and `copy(field = …)` "changes" an immutable data class by building a new one. `toIntOrNull()` and `toBooleanStrictOrNull()` return `null` for bad values, so `?.let { copy(…) } ?: this` keeps the order unchanged in that case. `fold` threads the order through every pair.

    **Practice.** An extension function (`Order.apply`) keeps the parsing rule next to the type without changing the class.
    ''', '''
    **Teori.** Nilai bawaan parameter menaruh semua nilai bawaan di satu tempat, dan `copy(field = …)` "mengubah" data class yang immutable dengan membangun yang baru. `toIntOrNull()` dan `toBooleanStrictOrNull()` mengembalikan `null` untuk nilai yang buruk, jadi `?.let { copy(…) } ?: this` membiarkan pesanannya tidak berubah dalam kasus itu. `fold` meneruskan pesanan melewati setiap pasangan.

    **Praktik.** Extension function (`Order.apply`) menaruh aturan parsing di samping tipenya tanpa mengubah class-nya.
    ''')),
])
