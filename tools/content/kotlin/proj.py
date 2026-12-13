import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('kotlin', 'Kotlin', 'kotlin',
  [('**`Task`** is a class with read-only properties for its fields (only `done` is a `var`) and two functions, `line` and `json`, that show it.',
    '**`Task`** adalah class dengan property hanya-baca untuk field-nya (hanya `done` yang berupa `var`) dan dua fungsi, `line` dan `json`, yang menampilkannya.'),
   ('**`TaskList`** owns a private map of tasks keyed by id: adding, finding, removing, sorting and counting. It never prints; when something is wrong it throws a `TaskException`.',
    '**`TaskList`** memiliki map tugas privat yang key-nya id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ketika ada yang salah ia melempar `TaskException`.'),
   ('**`run`** turns one command into the lines to print. It is the only place that knows the command names.',
    '**`run`** mengubah satu perintah menjadi baris-baris untuk dicetak. Hanya di sinilah nama-nama perintah dikenal.'),
   ('**`main`** reads lines with `generateSequence(::readlnOrNull)`, prints each command after `>`, and catches `TaskException` to print an `error:` line.',
    '**`main`** membaca baris dengan `generateSequence(::readlnOrNull)`, mencetak setiap perintah setelah `>`, dan menangkap `TaskException` untuk mencetak baris `error:`.')],
  [('`fun main`, `println`, the `//` comment block at the top', '`fun main`, `println`, blok komentar `//` di bagian atas'),
   ('top-level `val` maps `PRIORITIES` and `MARKS`, `var nextId`', '`val` tingkat atas berupa map `PRIORITIES` dan `MARKS`, `var nextId`'),
   ('the rounded percentage in `stats` with integer division, `&&` and `||`', 'persentase yang dibulatkan di `stats` dengan pembagian bilangan bulat, `&&` dan `||`'),
   ('`"%3d …".format`, string templates, `startsWith`, `removePrefix`, `lowercase`, `drop(1)`', '`"%3d …".format`, string template, `startsWith`, `removePrefix`, `lowercase`, `drop(1)`'),
   ('`generateSequence(::readlnOrNull)`, `split(Regex("\\\\s+"))`, `toIntOrNull`', '`generateSequence(::readlnOrNull)`, `split(Regex("\\\\s+"))`, `toIntOrNull`'),
   ('`when` with string branches in `run`, `when` without a subject in `add`, `if` as an expression', '`when` dengan cabang string di `run`, `when` tanpa subjek di `add`, `if` sebagai ekspresi'),
   ('`for` over words and lines, `continue` in `main`', '`for` atas kata dan baris, `continue` di `main`'),
   ('functions `run` and `show`, expression bodies, `buildString` in `jsonString`', 'fungsi `run` dan `show`, badan ekspresi, `buildString` di `jsonString`'),
   ('lists of words, tags and output lines, `firstOrNull`, `ifEmpty`', 'list berisi kata, tag, dan baris output, `firstOrNull`, `ifEmpty`'),
   ('the `linkedMapOf` of tasks keyed by id and `groupingBy { }.eachCount()` for tag counts', '`linkedMapOf` tugas yang key-nya id dan `groupingBy { }.eachCount()` untuk hitungan tag'),
   ('the `Task` and `TaskList` classes, a primary constructor, `private val`', 'class `Task` dan `TaskList`, konstruktor primer, `private val`'),
   ('`show` takes any `List<Task>`; the same idea scales to an interface with `line()`', '`show` menerima `List<Task>` apa pun; gagasan yang sama bisa menjadi interface dengan `line()`'),
   ('the custom `TaskException`, `throw` as an expression after `?:`, one `try`/`catch` in `main`', '`TaskException` buatan sendiri, `throw` sebagai ekspresi setelah `?:`, satu `try`/`catch` di `main`'),
   ('one file with top-level declarations; a real project splits them by package', 'satu file dengan deklarasi tingkat atas; proyek sungguhan memecahnya per package'),
   ('JSON built by hand with escaping, the job kotlinx.serialization does in larger programs', 'JSON yang dibangun manual dengan escape, pekerjaan yang dilakukan kotlinx.serialization di program yang lebih besar'),
   ('`filter`, `map`, `sortedWith(compareBy(…))`, `count`, `flatMap`, `?.let`', '`filter`, `map`, `sortedWith(compareBy(…))`, `count`, `flatMap`, `?.let`'),
   ('`sorted()` returns the same `Task` objects, so `done` changes the stored task', '`sorted()` mengembalikan objek `Task` yang sama, jadi `done` mengubah tugas yang tersimpan'),
   ('one thread: each command finishes before the next', 'satu thread: setiap perintah selesai sebelum berikutnya'),
   ('`TaskList` never prints, so it is easy to test with kotlin.test', '`TaskList` tidak pernah mencetak, sehingga mudah diuji dengan kotlin.test'),
   ('`val` by default, a private setter for `nextId` through `private var`, nullable types instead of sentinels', '`val` sebagai bawaan, `nextId` yang dijaga dengan `private var`, tipe nullable alih-alih nilai penanda')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. Each word is checked in turn by a `when` without a subject: a `#` followed by text is a tag, a `!` followed by a known priority sets it, and anything else is part of the title. The three results come back as a `Triple` and are unpacked in one line.',
               '`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran oleh `when` tanpa subjek: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. Ketiga hasil dikembalikan sebagai `Triple` dan dibongkar dalam satu baris.'),
        code=('''
        val PRIORITIES = setOf("high", "normal", "low")

        fun splitAdd(line: String): Triple<String, List<String>, String> {
            val title = mutableListOf<String>()
            val tags = mutableListOf<String>()
            var priority = "normal"
            for (w in line.split(" ")) {
                val rest = w.drop(1)
                when {
                    w.startsWith("#") && rest.isNotEmpty() -> tags += rest
                    w.startsWith("!") && rest in PRIORITIES -> priority = rest
                    else -> title += w
                }
            }
            return Triple(title.joinToString(" "), tags, priority)
        }

        fun main() {
            for (line in listOf("Buy rice #home !high", "Pay 100! bill # !soon")) {
                val (title, tags, priority) = splitAdd(line)
                println("\\"$title\\" tags=${tags.size} priority=$priority")
            }
        }
        ''', '''
        val PRIORITAS = setOf("high", "normal", "low")

        fun pisahAdd(baris: String): Triple<String, List<String>, String> {
            val judul = mutableListOf<String>()
            val tag = mutableListOf<String>()
            var prioritas = "normal"
            for (k in baris.split(" ")) {
                val sisa = k.drop(1)
                when {
                    k.startsWith("#") && sisa.isNotEmpty() -> tag += sisa
                    k.startsWith("!") && sisa in PRIORITAS -> prioritas = sisa
                    else -> judul += k
                }
            }
            return Triple(judul.joinToString(" "), tag, prioritas)
        }

        fun main() {
            for (baris in listOf("Beli beras #rumah !high", "Bayar 100! tagihan # !segera")) {
                val (judul, tag, prioritas) = pisahAdd(baris)
                println("\\"$judul\\" tag=${tag.size} prioritas=$prioritas")
            }
        }
        '''),
        after=('The second line shows the edge cases: `100!` and `!soon` are not priorities and a lone `#` is not a tag, so all three stay in the title.',
               'Baris kedua menunjukkan kasus tepian: `100!` dan `!segera` bukan prioritas dan `#` sendirian bukan tag, jadi ketiganya tetap di judul.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. `compareBy` takes several selectors and compares by the next one only on a tie, so one line expresses all three rules.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `compareBy` menerima beberapa selektor dan baru membandingkan dengan selektor berikutnya jika seri, jadi satu baris mengungkapkan ketiga aturan itu.'),
        code=('''
        data class T(val id: Int, val done: Boolean, val rank: Int)

        fun main() {
            val tasks = listOf(T(1, true, 0), T(2, false, 1), T(4, false, 2), T(5, false, 0))
            println(tasks.sortedWith(compareBy({ it.done }, { it.rank }, { it.id })).map { it.id })
        }
        ''', '''
        data class T(val id: Int, val selesai: Boolean, val urutan: Int)

        fun main() {
            val tugas = listOf(T(1, true, 0), T(2, false, 1), T(4, false, 2), T(5, false, 0))
            println(tugas.sortedWith(compareBy({ it.selesai }, { it.urutan }, { it.id })).map { it.id })
        }
        '''),
        after=('`Boolean` is `Comparable` with `false` before `true`, so `{ it.done }` puts unfinished tasks first without turning the flag into a number.',
               '`Boolean` bersifat `Comparable` dengan `false` sebelum `true`, jadi `{ it.selesai }` menaruh tugas yang belum selesai lebih dulu tanpa mengubah penanda itu menjadi bilangan.'))],
  [('Add a `rename <id> <new title>` command. Reuse `get`, and decide whether an empty new title should throw a `TaskException`.',
    'Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get`, dan putuskan apakah judul baru yang kosong harus melempar `TaskException`.'),
   ('Turn `Task` into a `data class` with `val done` and make `done` replace the stored task with `copy(done = true)` (lessons 11 and 20).',
    'Ubah `Task` menjadi `data class` dengan `val done` lalu buat `done` mengganti tugas yang tersimpan dengan `copy(done = true)` (pelajaran 11 dan 20).'),
   ('Save the tasks to `tasks.json` after each change and load them at start with kotlinx.serialization; treat a missing file as an empty list (lesson 15).',
    'Simpan tugas ke `tasks.json` setelah setiap perubahan dan muat saat mulai dengan kotlinx.serialization; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).'),
   ('Move `Task` and `TaskList` into their own package, and write kotlin.test tests for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan `Task` dan `TaskList` ke package tersendiri, lalu tulis tes kotlin.test untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
