import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'kotlin'

exam(L, 'intro', [
  Q(('Which function prints a value followed by a newline?', 'Fungsi mana yang mencetak nilai diikuti baris baru?'),
    [('println', 'println'), ('print', 'print'), ('echo', 'echo')], 0,
    ('print does not add a newline.', 'print tidak menambahkan baris baru.')),
  Q(('What does `"${1 + 2} items"` evaluate to?', 'Apa hasil evaluasi `"${1 + 2} items"`?'),
    [('"3 items"', '"3 items"'), ('"${1 + 2} items"', '"${1 + 2} items"'), ('"12 items"', '"12 items"')], 0,
    ('Templates evaluate the expression.', 'Template mengevaluasi ekspresinya.')),
  Q(('A program has a type error. What runs?', 'Sebuah program punya error tipe. Apa yang berjalan?'),
    [('Nothing; it must compile first', 'Tidak ada; ia harus dikompilasi dulu'), ('Everything before the error', 'Semua sebelum error itu'), ('Everything except that line', 'Semua kecuali baris itu')], 0,
    ('Runtime exceptions are different.', 'Exception saat berjalan berbeda.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to Kotlin.` and `<name> has <n> characters.` where `n` is the name's length.
    ''', '''
    Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Kotlin.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.
    '''),
    '''
    fun main() {
        val name = readln()
        @TODO@
        println(name)
    }
    ''',
    '''
    fun main() {
        val name = readln()
        println("Hello, $name!")
        println("Welcome to Kotlin.")
        println("$name has ${name.length} characters.")
    }
    ''',
    ct('intro', 0, fix=lambda o: o.replace('C++', 'Kotlin')),
    ('''
    **Theory.** `readln()` returns the whole line without its newline, so names with spaces stay intact. A template inserts a variable with `$name` and any expression with `${…}`, such as `${name.length}`.

    **Practice.** `val` is right here: the name never changes after it is read.
    ''', '''
    **Teori.** `readln()` mengembalikan seluruh baris tanpa baris barunya, jadi nama berspasi tetap utuh. Template menyisipkan variabel dengan `$name` dan ekspresi apa pun dengan `${…}`, seperti `${name.length}`.

    **Praktik.** `val` tepat di sini: namanya tidak pernah berubah setelah dibaca.
    ''')),
  T(('Name in a box', 'Nama dalam kotak'),
    ('''
    Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.
    ''', '''
    Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.
    '''),
    '''
    fun main() {
        val name = readln()
        @TODO@
        println("| $name |")
    }
    ''',
    '''
    fun main() {
        val name = readln()
        val edge = "+" + "-".repeat(name.length + 2) + "+"
        println(edge)
        println("| $name |")
        println(edge)
    }
    ''',
    ct('intro', 1),
    ('''
    **Theory.** `"-".repeat(n)` builds a string of one repeated piece, and `+` joins strings. Building the edge once and printing it twice keeps the top and bottom identical.

    **Practice.** Naming the value for what it is (`edge`) makes the three output lines easy to read.
    ''', '''
    **Teori.** `"-".repeat(n)` membangun string berisi satu potongan yang diulang, dan `+` menggabungkan string. Membangun garis tepi sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

    **Praktik.** Menamai nilai sesuai isinya (`edge`) membuat tiga baris output mudah dibaca.
    ''')),
])

exam(L, 'variables', [
  Q(('What is the type of `val n = 3_000_000_000`?', 'Apa tipe `val n = 3_000_000_000`?'),
    [('Long, because it does not fit in an Int', 'Long, karena tidak muat di Int'), ('Int', 'Int'), ('Double', 'Double')], 0,
    ('Literals that fit stay Int.', 'Literal yang muat tetap Int.')),
  Q(('Can a variable of type `String` hold null?', 'Bisakah variabel bertipe `String` menyimpan null?'),
    [('No, only String? can', 'Tidak, hanya String? yang bisa'), ('Yes', 'Ya'), ('Only inside functions', 'Hanya di dalam fungsi')], 0,
    ('The ? makes a type nullable.', '? membuat sebuah tipe nullable.')),
  Q(('Does `val x: Long = 5; val y: Int = x` compile?', 'Apakah `val x: Long = 5; val y: Int = x` bisa dikompilasi?'),
    [('No, numbers are never converted implicitly', 'Tidak, bilangan tidak pernah diubah secara implisit'), ('Yes', 'Ya'), ('Only with var', 'Hanya dengan var')], 0,
    ('Write x.toInt().', 'Tulis x.toInt().')),
], [
  T(('Shopping total', 'Total belanja'),
    ('''
    The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion.
    ''', '''
    Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah), dan `total <s + t>`. Subtotal bisa melebihi 4 miliar.
    '''),
    '''
    fun main() {
        val price = readln().toLong()
        val qty = readln().toInt()
        @TODO@
    }
    ''',
    '''
    fun main() {
        val price = readln().toLong()
        val qty = readln().toInt()
        val subtotal = price * qty
        val tax = subtotal * 11 / 100
        println("subtotal $subtotal")
        println("tax $tax")
        println("total ${subtotal + tax}")
    }
    ''',
    ct('variables', 0),
    ('''
    **Theory.** `Int` holds up to about 2.1 billion, so the price is read as `Long`; `price * qty` is then computed as `Long` because one side is `Long`. Integer division drops the fraction, which rounds down for positive numbers.

    **Practice.** Multiply before dividing (`subtotal * 11 / 100`) so the fraction is dropped only once.
    ''', '''
    **Teori.** `Int` menampung sampai sekitar 2,1 miliar, jadi harga dibaca sebagai `Long`; `price * qty` lalu dihitung sebagai `Long` karena salah satu sisinya `Long`. Pembagian bilangan bulat membuang pecahan, yang berarti membulatkan ke bawah untuk bilangan positif.

    **Praktik.** Kalikan sebelum membagi (`subtotal * 11 / 100`) agar pecahan hanya dibuang sekali.
    ''')),
  T(('Swap and describe', 'Tukar dan jelaskan'),
    ('''
    Read two integers `a` and `b` (may be negative) into `var`s. Swap them and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.
    ''', '''
    Baca dua bilangan bulat `a` dan `b` (boleh negatif) ke dalam `var`. Tukar keduanya lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata>` dengan rata-rata satu angka di belakang koma.
    '''),
    '''
    fun main() {
        var a = readln().toInt()
        var b = readln().toInt()
        @TODO@
        println("a=$a b=$b")
    }
    ''',
    '''
    fun main() {
        var a = readln().toInt()
        var b = readln().toInt()
        a = b.also { b = a }
        println("a=$a b=$b")
        println("sum=${a + b} average=%.1f".format((a + b) / 2.0))
    }
    ''',
    ct('variables', 1),
    ('''
    **Theory.** `a = b.also { b = a }` evaluates `b` first, runs the block (which sets `b` to the old `a`), and then assigns the remembered value to `a`: a swap without a temporary variable. Dividing by `2.0` makes it a `Double` division; `(a + b) / 2` would drop the `.5`.

    **Practice.** `"%.1f".format(…)` prints exactly one digit after the point, so `3` becomes `3.0`.
    ''', '''
    **Teori.** `a = b.also { b = a }` mengevaluasi `b` lebih dulu, menjalankan bloknya (yang mengisi `b` dengan `a` lama), lalu memberikan nilai yang diingat itu ke `a`: pertukaran tanpa variabel sementara. Membagi dengan `2.0` membuatnya pembagian `Double`; `(a + b) / 2` akan membuang `.5`.

    **Praktik.** `"%.1f".format(…)` mencetak tepat satu angka di belakang titik, jadi `3` menjadi `3.0`.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `-7 % 3` in Kotlin?', 'Berapa `-7 % 3` di Kotlin?'),
    [('-1', '-1'), ('2', '2'), ('1', '1')], 0,
    ('(-7).mod(3) gives 2.', '(-7).mod(3) memberi 2.')),
  Q(('What does `"a" == "a"` compare?', 'Apa yang dibandingkan `"a" == "a"`?'),
    [('Values, with equals', 'Nilai, dengan equals'), ('References only', 'Hanya referensi'), ('Lengths', 'Panjang')], 0,
    ('=== compares references.', '=== membandingkan referensi.')),
  Q(('What does `x ?: 0` give when x is null?', 'Apa hasil `x ?: 0` ketika x bernilai null?'),
    [('0', '0'), ('null', 'null'), ('An exception', 'Exception')], 0,
    ('This is the Elvis operator.', 'Ini adalah operator Elvis.')),
], [
  T(('Time split', 'Memecah waktu'),
    ('''
    Read a number of seconds (0 or more, fits in an Int). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.
    ''', '''
    Baca jumlah detik (0 atau lebih, muat di Int). Cetak sebagai `H:MM:SS` dengan jam tanpa nol di depan, sedangkan menit dan detik dua digit.
    '''),
    '''
    fun main() {
        val total = readln().toInt()
        @TODO@
    }
    ''',
    '''
    fun main() {
        val total = readln().toInt()
        val hours = total / 3600
        val minutes = total % 3600 / 60
        val seconds = total % 60
        println("%d:%02d:%02d".format(hours, minutes, seconds))
    }
    ''',
    ct('operators', 0),
    ('''
    **Theory.** `/` on integers gives the whole quotient and `%` the remainder. `total % 3600` is what is left after whole hours, and dividing that by 60 gives the minutes; `/` and `%` have the same precedence and run left to right.

    **Practice.** `%02d` pads an integer to two digits with a leading zero.
    ''', '''
    **Teori.** `/` pada bilangan bulat memberi hasil bagi bulat dan `%` sisanya. `total % 3600` adalah sisa setelah jam penuh, dan membaginya dengan 60 memberi menit; `/` dan `%` punya prioritas yang sama dan berjalan dari kiri ke kanan.

    **Praktik.** `%02d` melengkapi bilangan bulat menjadi dua digit dengan nol di depan.
    ''')),
  T(('Safe add', 'Penjumlahan aman'),
    ('''
    Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in a `UByte` (at most `UByte.MAX_VALUE`), otherwise `a+b=overflow`.
    ''', '''
    Setiap baris berisi dua bilangan `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` jika jumlahnya muat di `UByte` (paling banyak `UByte.MAX_VALUE`), selain itu `a+b=overflow`.
    '''),
    '''
    fun main() {
        while (true) {
            val line = readlnOrNull() ?: break
            val (a, b) = line.split(" ").map { it.toInt() }
            @TODO@
        }
    }
    ''',
    '''
    fun main() {
        while (true) {
            val line = readlnOrNull() ?: break
            val (a, b) = line.split(" ").map { it.toInt() }
            val sum = a + b
            if (sum > UByte.MAX_VALUE.toInt()) {
                println("$a+$b=overflow")
            } else {
                println("$a+$b=$sum ${if (sum % 2 == 0) "even" else "odd"}")
            }
        }
    }
    ''',
    ct('operators', 1),
    ('''
    **Theory.** The numbers are added as `Int`, so the sum itself never overflows; comparing it with `UByte.MAX_VALUE.toInt()` (255) decides whether it would fit in one unsigned byte. Converting `256.toUByte()` would silently wrap to 0, which is why the check comes first.

    **Practice.** Because `if` is an expression, the parity word is chosen inside the template.
    ''', '''
    **Teori.** Bilangan-bilangan itu dijumlahkan sebagai `Int`, jadi jumlahnya sendiri tidak pernah meluap; membandingkannya dengan `UByte.MAX_VALUE.toInt()` (255) menentukan apakah ia muat di satu byte tanpa tanda. Mengubah `256.toUByte()` akan diam-diam berputar ke 0, itulah sebabnya pemeriksaan didahulukan.

    **Praktik.** Karena `if` adalah ekspresi, kata paritas dipilih di dalam template.
    ''')),
])

exam(L, 'strings', [
  Q(('Can you change a character with `s[0] = \'X\'`?', 'Bisakah mengubah karakter dengan `s[0] = \'X\'`?'),
    [('No, strings are immutable', 'Tidak, string bersifat immutable'), ('Yes', 'Ya'), ('Only for var strings', 'Hanya untuk string var')], 0,
    ('Build a new string instead.', 'Bangun string baru sebagai gantinya.')),
  Q(('What does `"budi".replaceFirstChar { it.uppercase() }` return?', 'Apa yang dikembalikan `"budi".replaceFirstChar { it.uppercase() }`?'),
    [('"Budi"', '"Budi"'), ('"BUDI"', '"BUDI"'), ('"budI"', '"budI"')], 0,
    ('It leaves the rest unchanged.', 'Ia membiarkan sisanya tidak berubah.')),
  Q(('What does `"a  b".split(" ")` return?', 'Apa yang dikembalikan `"a  b".split(" ")`?'),
    [('[a, , b]', '[a, , b]'), ('[a, b]', '[a, b]'), ('"a b"', '"a b"')], 0,
    ('Split on Regex(" +") to merge runs of spaces.', 'Pecah dengan Regex(" +") untuk menyatukan deretan spasi.')),
], [
  T(('Initials and title case', 'Inisial dan huruf kapital'),
    ('''
    Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.
    ''', '''
    Baca nama lengkap (huruf ASCII, kata dipisah satu spasi atau lebih). Cetak nama dengan huruf awal kapital (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.
    '''),
    '''
    fun main() {
        val words = readln().trim().split(Regex(" +"))
        @TODO@
    }
    ''',
    '''
    fun main() {
        val words = readln().trim().split(Regex(" +"))
        println(words.joinToString(" ") { w -> w.lowercase().replaceFirstChar { it.uppercaseChar() } })
        println(words.joinToString("") { "${it[0].uppercaseChar()}." })
    }
    ''',
    ct('strings', 0),
    ('''
    **Theory.** `trim()` removes the spaces at both ends and `split(Regex(" +"))` splits on runs of spaces, so there are never empty words. Each word is lowered first and then its first letter raised, which turns `NURHALIZA` into `Nurhaliza`.

    **Practice.** `joinToString` with a transform builds and joins in one call.
    ''', '''
    **Teori.** `trim()` membuang spasi di kedua ujung dan `split(Regex(" +"))` memecah pada deretan spasi, jadi tidak pernah ada kata kosong. Setiap kata dikecilkan dulu lalu huruf pertamanya dibesarkan, yang mengubah `NURHALIZA` menjadi `Nurhaliza`.

    **Praktik.** `joinToString` dengan transformasi membangun dan menggabungkan dalam satu panggilan.
    ''')),
  T(('Palindrome check', 'Cek palindrom'),
    ('''
    Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.
    ''', '''
    Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan huruf besar/kecil. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.
    '''),
    '''
    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            @TODO@
        }
    }
    ''',
    '''
    fun main() {
        for (line in generateSequence(::readlnOrNull)) {
            val kept = line.filter { it.isLetterOrDigit() }.lowercase()
            println(if (kept == kept.reversed()) "yes" else "no")
        }
    }
    ''',
    ct('strings', 1),
    ('''
    **Theory.** `filter { it.isLetterOrDigit() }` keeps only the characters that matter and `lowercase()` removes the case difference. Comparing the result with its `reversed()` answers the question in one expression; `==` on strings compares their contents.

    **Practice.** `generateSequence(::readlnOrNull)` turns the input into a sequence of lines that ends at `null`.
    ''', '''
    **Teori.** `filter { it.isLetterOrDigit() }` hanya menyimpan karakter yang penting dan `lowercase()` menghapus perbedaan huruf besar/kecil. Membandingkan hasilnya dengan `reversed()`-nya menjawab pertanyaan dalam satu ekspresi; `==` pada string membandingkan isinya.

    **Praktik.** `generateSequence(::readlnOrNull)` mengubah input menjadi sequence berisi baris yang berakhir di `null`.
    ''')),
])
