import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'kotlin'

exam(L, 'input-output', [
  Q(('What does `readln()` do at the end of input?', 'Apa yang dilakukan `readln()` di akhir input?'),
    [('Throws an exception', 'Melempar exception'), ('Returns null', 'Mengembalikan null'), ('Returns ""', 'Mengembalikan ""')], 0,
    ('readlnOrNull() returns null.', 'readlnOrNull() mengembalikan null.')),
  Q(('What is `"12abc".toIntOrNull()`?', 'Berapa `"12abc".toIntOrNull()`?'),
    [('null', 'null'), ('12', '12'), ('0', '0')], 0,
    ('toInt() would throw.', 'toInt() akan melempar exception.')),
  Q(('What does `"%-6s|".format("ab")` produce?', 'Apa hasil `"%-6s|".format("ab")`?'),
    [('"ab    |"', '"ab    |"'), ('"    ab|"', '"    ab|"'), ('"ab|"', '"ab|"')], 0,
    ('- left-aligns.', '- meratakan ke kiri.')),
], [
  T(('Receipt table', 'Tabel struk'),
    ('''
    Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.
    ''', '''
    Setiap baris input berisi `nama jumlah harga`. Cetak satu baris per barang: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3 kolom, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8 kolom. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 kolom diikuti total keseluruhan rata kanan dalam 8 kolom.
    '''),
    '''
    fun main() {
        var grand = 0L
        for (line in generateSequence(::readlnOrNull)) {
            val (name, qty, price) = line.split(" ")
            @TODO@
        }
        println("-".repeat(20))
    }
    ''',
    '''
    fun main() {
        var grand = 0L
        for (line in generateSequence(::readlnOrNull)) {
            val (name, qty, price) = line.split(" ")
            val total = qty.toLong() * price.toLong()
            grand += total
            println("%-8s%3d %8d".format(name, qty.toInt(), total))
        }
        println("-".repeat(20))
        println("%-12s%8d".format("TOTAL", grand))
    }
    ''',
    ct('input-output', 0),
    ('''
    **Theory.** In a format string the number after `%` is a minimum width: `%8d` pads on the left (right-aligned) and `%-8s` on the right (left-aligned). Longer values are printed in full. `val (name, qty, price) = …` destructures the three words.

    **Practice.** Keeping a running `grand` total while printing each row avoids a second pass.
    ''', '''
    **Teori.** Di string format, bilangan setelah `%` adalah lebar minimum: `%8d` menambah spasi di kiri (rata kanan) dan `%-8s` di kanan (rata kiri). Nilai yang lebih panjang dicetak utuh. `val (name, qty, price) = …` membongkar ketiga kata itu.

    **Praktik.** Menyimpan total berjalan `grand` sambil mencetak setiap baris menghindari pembacaan kedua kalinya.
    ''')),
  T(('Line checker', 'Pemeriksa baris'),
    ('''
    Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (only digits, with an optional leading `-`; no spaces, no `+`). Then print `sum <s>` of the valid numbers.
    ''', '''
    Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` jika bukan bilangan bulat yang bersih (hanya angka, boleh diawali `-`; tanpa spasi, tanpa `+`). Lalu cetak `sum <s>` dari bilangan yang valid.
    '''),
    '''
    val CLEAN_INT = Regex("""-?\\d+""")

    fun main() {
        var sum = 0L
        for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
            val n = i + 1
            @TODO@
        }
        println("sum $sum")
    }
    ''',
    '''
    val CLEAN_INT = Regex("""-?\\d+""")

    fun main() {
        var sum = 0L
        for ((i, line) in generateSequence(::readlnOrNull).withIndex()) {
            val n = i + 1
            val value = if (CLEAN_INT.matches(line)) line.toIntOrNull() else null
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
    }
    ''',
    ct('input-output', 1),
    ('''
    **Theory.** `toIntOrNull()` accepts a leading `+`, which this task forbids, so the regular expression `-?\\d+` decides first; `matches` requires the **whole** line to fit, so spaces are rejected too. `toIntOrNull()` then still guards against numbers too large for an `Int`. A raw string (`"""…"""`) keeps the backslash in `\\d` without escaping.

    **Practice.** `when` without an argument orders the three cases from most specific to the general one.
    ''', '''
    **Teori.** `toIntOrNull()` menerima `+` di depan, yang dilarang soal ini, jadi regular expression `-?\\d+` memutuskan lebih dulu; `matches` mensyaratkan **seluruh** baris cocok, jadi spasi juga ditolak. `toIntOrNull()` lalu tetap menjaga dari bilangan yang terlalu besar untuk `Int`. Raw string (`"""…"""`) mempertahankan backslash di `\\d` tanpa escape.

    **Praktik.** `when` tanpa argumen mengurutkan ketiga kasus dari yang paling spesifik sampai yang umum.
    ''')),
])

exam(L, 'conditionals', [
  Q(('What does `when (x) { 1, 2 -> "small" else -> "big" }` give for 2?', 'Apa hasil `when (x) { 1, 2 -> "small" else -> "big" }` untuk 2?'),
    [('"small"', '"small"'), ('"big"', '"big"'), ('A compile error', 'Error kompilasi')], 0,
    ('A branch can list several values.', 'Sebuah cabang bisa berisi beberapa nilai.')),
  Q(('Is a `when` used as an expression allowed without `else`?', 'Apakah `when` yang dipakai sebagai ekspresi boleh tanpa `else`?'),
    [('Only when the compiler can prove every case is covered', 'Hanya jika compiler bisa membuktikan semua kasus tercakup'), ('Always', 'Selalu'), ('Never', 'Tidak pernah')], 0,
    ('Enums and sealed types qualify.', 'Enum dan sealed type memenuhi syarat.')),
  Q(('What happens after `if (x is String)` inside the block?', 'Apa yang terjadi setelah `if (x is String)` di dalam bloknya?'),
    [('x is smart-cast to String', 'x di-smart-cast menjadi String'), ('Nothing', 'Tidak ada'), ('x becomes null', 'x menjadi null')], 0,
    ('No explicit cast is needed.', 'Tidak perlu cast eksplisit.')),
], [
  T(('Grade letters', 'Huruf nilai'),
    ('''
    Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`. Use `when` with ranges.
    ''', '''
    Setiap baris berisi sebuah nilai. Cetak `<baris> <huruf>` dengan 85 sampai 100 adalah `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Nilai di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`. Pakai `when` dengan range.
    '''),
    '''
    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val score = line.trim().toIntOrNull()
            @TODO@
        }
    }
    ''',
    '''
    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val score = line.trim().toIntOrNull()
            val grade = when (score) {
                in 85..100 -> "A"
                in 70..84 -> "B"
                in 55..69 -> "C"
                in 0..54 -> "D"
                else -> "invalid"
            }
            println("${line.trim()} $grade")
        }
    }
    ''',
    ct('conditionals', 0),
    ('''
    **Theory.** `in 85..100` tests whether the score lies in the range. A line that is not a number gives `null` from `toIntOrNull()`, and `null` is in no range, so it falls to `else` together with out-of-range scores. `when` is an expression, so its value goes straight into `grade`.

    **Practice.** Writing every range in full makes the boundaries easy to check.
    ''', '''
    **Teori.** `in 85..100` menguji apakah nilainya berada di dalam range. Baris yang bukan bilangan memberi `null` dari `toIntOrNull()`, dan `null` tidak berada di range mana pun, jadi ia jatuh ke `else` bersama nilai di luar rentang. `when` adalah ekspresi, jadi nilainya langsung masuk ke `grade`.

    **Praktik.** Menulis setiap range secara lengkap membuat batasnya mudah diperiksa.
    ''')),
  T(('Calculator commands', 'Perintah kalkulator'),
    ('''
    Each line is `a op b` with integers and an operator `+ - * / %`, separated by spaces. Use `when` on the operator to print the result. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.
    ''', '''
    Setiap baris berisi `a op b` dengan bilangan bulat dan operator `+ - * / %`, dipisah spasi. Pakai `when` pada operator untuk mencetak hasilnya. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.
    '''),
    '''
    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val (left, op, right) = line.split(" ")
            val a = left.toLong()
            val b = right.toLong()
            @TODO@
        }
    }
    ''',
    '''
    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val (left, op, right) = line.split(" ")
            val a = left.toLong()
            val b = right.toLong()
            val result = when {
                (op == "/" || op == "%") && b == 0L -> "error: division by zero"
                op == "+" -> a + b
                op == "-" -> a - b
                op == "*" -> a * b
                op == "/" -> a / b
                op == "%" -> a % b
                else -> "error: unknown operator $op"
            }
            println(result)
        }
    }
    ''',
    ct('conditionals', 1),
    ('''
    **Theory.** Putting the zero check first means the `/` and `%` branches never see a zero divisor; `when` evaluates only the branch it picks. Kotlin's integer `/` truncates towards zero (`-9 / 2` is `-4`) and `%` keeps the sign of the left operand (`-9 % 2` is `-1`).

    **Practice.** The branches return a `Long` or a `String`, so `result` has the common type `Any` and `println` prints either.
    ''', '''
    **Teori.** Menaruh pemeriksaan nol di awal berarti cabang `/` dan `%` tidak pernah menerima pembagi nol; `when` hanya mengevaluasi cabang yang dipilihnya. `/` pada bilangan bulat di Kotlin memotong ke arah nol (`-9 / 2` adalah `-4`) dan `%` mengikuti tanda operand kiri (`-9 % 2` adalah `-1`).

    **Praktik.** Cabang-cabangnya mengembalikan `Long` atau `String`, jadi `result` bertipe bersama `Any` dan `println` mencetak keduanya.
    ''')),
])

exam(L, 'loops', [
  Q(('How many times does `for (i in 1..10 step 3)` run?', 'Berapa kali `for (i in 1..10 step 3)` berjalan?'),
    [('4', '4'), ('3', '3'), ('10', '10')], 0,
    ('i is 1, 4, 7 and 10.', 'i bernilai 1, 4, 7, dan 10.')),
  Q(('What does `repeat(3) { … }` do?', 'Apa yang dilakukan `repeat(3) { … }`?'),
    [('Runs the block 3 times', 'Menjalankan blok 3 kali'), ('Repeats a string', 'Mengulang string'), ('Loops forever', 'Mengulang selamanya')], 0,
    ('The block receives the index 0, 1, 2.', 'Bloknya menerima indeks 0, 1, 2.')),
  Q(('What does `continue` do?', 'Apa yang dilakukan `continue`?'),
    [('Skips to the next iteration', 'Melompat ke iterasi berikutnya'), ('Leaves the loop', 'Keluar dari loop'), ('Restarts the loop', 'Mengulang loop')], 0,
    ('break leaves the loop.', 'break keluar dari loop.')),
], [
  T(('Multiplication table', 'Tabel perkalian'),
    ('''
    Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.
    ''', '''
    Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap bilangan rata kanan dalam 4 kolom.
    '''),
    '''
    fun main() {
        val n = readln().toInt()
        @TODO@
    }
    ''',
    '''
    fun main() {
        val n = readln().toInt()
        for (row in 1..n) {
            println((1..n).joinToString("") { col -> "%4d".format(row * col) })
        }
    }
    ''',
    ct('loops', 0),
    ('''
    **Theory.** The `for` loop walks the rows and `(1..n).joinToString` builds the cells of one row, so the inner work runs n × n times. Building a row as one string and printing it once keeps cells and newlines together.

    **Practice.** `"%4d"` right-aligns each product so the columns line up.
    ''', '''
    **Teori.** Loop `for` menelusuri baris dan `(1..n).joinToString` membangun sel-sel satu baris, jadi pekerjaan di dalamnya berjalan n × n kali. Membangun satu baris sebagai satu string lalu mencetaknya sekali menjaga sel dan baris barunya tetap bersama.

    **Praktik.** `"%4d"` meratakan setiap hasil kali ke kanan sehingga kolomnya sejajar.
    ''')),
  T(('Collatz steps', 'Langkah Collatz'),
    ('''
    Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`. Values can grow beyond 2 billion.
    ''', '''
    Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`. Nilainya bisa melebihi 2 miliar.
    '''),
    '''
    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val start = line.toLong()
            @TODO@
        }
    }
    ''',
    '''
    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val start = line.toLong()
            var n = start
            var peak = start
            var steps = 0
            while (n != 1L) {
                n = if (n % 2 == 0L) n / 2 else 3 * n + 1
                peak = maxOf(peak, n)
                steps++
            }
            println("$start: $steps steps, peak $peak")
        }
    }
    ''',
    ct('loops', 1),
    ('''
    **Theory.** A `while` loop fits when the number of iterations is unknown; the condition is checked first, so a start of 1 runs zero steps. `Long` keeps `3n + 1` from overflowing, and comparing with `1L` keeps both sides `Long`.

    **Practice.** `maxOf(peak, n)` updates the peak on every step without storing the sequence.
    ''', '''
    **Teori.** Loop `while` cocok ketika jumlah iterasi tidak diketahui; kondisinya diperiksa lebih dulu, jadi awal 1 berjalan nol langkah. `Long` mencegah `3n + 1` meluap, dan membandingkan dengan `1L` menjaga kedua sisi tetap `Long`.

    **Praktik.** `maxOf(peak, n)` memperbarui puncak di setiap langkah tanpa menyimpan deretnya.
    ''')),
])

exam(L, 'functions', [
  Q(('What does `fun square(x: Int) = x * x` declare?', 'Apa yang dideklarasikan `fun square(x: Int) = x * x`?'),
    [('A function with an expression body; Int is inferred', 'Fungsi dengan badan ekspresi; Int disimpulkan'), ('A variable', 'Variabel'), ('A lambda only', 'Hanya lambda')], 0,
    ('Same as { return x * x }.', 'Sama dengan { return x * x }.')),
  Q(('How do you write an extension function for String?', 'Bagaimana menulis extension function untuk String?'),
    [('`fun String.initials(): String = …`', '`fun String.initials(): String = …`'), ('`extend String { … }`', '`extend String { … }`'), ('`String.prototype.initials = …`', '`String.prototype.initials = …`')], 0,
    ('Inside, this is the string.', 'Di dalamnya, this adalah string-nya.')),
  Q(('What does a return type of `Stats?` mean?', 'Apa arti tipe kembalian `Stats?`?'),
    [('The function may return null', 'Fungsi itu boleh mengembalikan null'), ('It returns a list', 'Ia mengembalikan list'), ('It never returns', 'Ia tidak pernah kembali')], 0,
    ('Callers must handle null.', 'Pemanggil harus menangani null.')),
], [
  T(('Prime checker', 'Pemeriksa bilangan prima'),
    ('''
    Write `fun isPrime(n: Long): Boolean` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.
    ''', '''
    Tulis `fun isPrime(n: Long): Boolean` lalu pakai: untuk setiap bilangan input `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua bilangan, cetak `primes: <jumlah>`.
    '''),
    '''
    fun isPrime(n: Long): Boolean {
        @TODO@
        return false
    }

    fun main() {
        var count = 0
        for (line in generateSequence(::readlnOrNull)) {
            val n = line.toLong()
        }
        println("primes: $count")
    }
    ''',
    '''
    fun isPrime(n: Long): Boolean {
        if (n < 2) return false
        var d = 2L
        while (d * d <= n) {
            if (n % d == 0L) return false
            d++
        }
        return true
    }

    fun main() {
        var count = 0
        for (line in generateSequence(::readlnOrNull)) {
            val n = line.toLong()
            if (isPrime(n)) {
                count++
                println("$n prime")
            } else {
                println("$n not prime")
            }
        }
        println("primes: $count")
    }
    ''',
    ct('functions', 0),
    ('''
    **Theory.** A divisor larger than √n would pair with one smaller than √n, so testing up to `d * d <= n` is enough: about 31,623 steps for 1,000,000,007. `return false` stops at the first divisor. Using `Long` for `d` keeps `d * d` from overflowing.

    **Practice.** An early `return` for `n < 2` handles 0 and 1 before the loop.
    ''', '''
    **Teori.** Pembagi yang lebih besar dari √n pasti berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji sampai `d * d <= n` sudah cukup: sekitar 31.623 langkah untuk 1.000.000.007. `return false` berhenti di pembagi pertama. Memakai `Long` untuk `d` mencegah `d * d` meluap.

    **Praktik.** `return` lebih awal untuk `n < 2` menangani 0 dan 1 sebelum loop.
    ''')),
  T(('Min, max and mean', 'Minimum, maksimum, dan rata-rata'),
    ('''
    Write `data class Stats(val min: Int, val max: Int, val mean: Double)` and `fun stats(values: List<Int>): Stats?` returning `null` for an empty list. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.
    ''', '''
    Tulis `data class Stats(val min: Int, val max: Int, val mean: Double)` dan `fun stats(values: List<Int>): Stats?` yang mengembalikan `null` untuk list kosong. Setiap baris input berisi bilangan bulat dipisah spasi (boleh tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu angka desimal, atau `empty`.
    '''),
    '''
    data class Stats(val min: Int, val max: Int, val mean: Double)

    fun stats(values: List<Int>): Stats? {
        @TODO@
        return null
    }

    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val values = line.split(" ").filter { it.isNotEmpty() }.map { it.toInt() }
        }
    }
    ''',
    '''
    data class Stats(val min: Int, val max: Int, val mean: Double)

    fun stats(values: List<Int>): Stats? =
        if (values.isEmpty()) null else Stats(values.min(), values.max(), values.average())

    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val values = line.split(" ").filter { it.isNotEmpty() }.map { it.toInt() }
            val s = stats(values)
            println(if (s == null) "empty" else "min=${s.min} max=${s.max} mean=%.1f".format(s.mean))
        }
    }
    ''',
    ct('functions', 1),
    ('''
    **Theory.** `Stats?` makes "no result" part of the type, so the compiler forces the caller to handle `null` before reading `s.min`. `min()` and `max()` throw on an empty list, which is why the empty check comes first. A data class gives a small result type with named fields in one line.

    **Practice.** After `if (s == null) … else …`, `s` is smart-cast to `Stats` in the `else` branch.
    ''', '''
    **Teori.** `Stats?` menjadikan "tidak ada hasil" bagian dari tipenya, jadi compiler memaksa pemanggil menangani `null` sebelum membaca `s.min`. `min()` dan `max()` melempar exception pada list kosong, itulah sebabnya pemeriksaan kosong didahulukan. Data class memberi tipe hasil kecil dengan field bernama dalam satu baris.

    **Praktik.** Setelah `if (s == null) … else …`, `s` di-smart-cast menjadi `Stats` di cabang `else`.
    ''')),
])
