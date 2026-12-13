---
title: Proyek mini: buku nilai
---

Program lengkap yang memakai isi bab-bab Menengah: list, map, class atau struct, dan error. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku nilai

Simpan nilai-nilai sebuah kelas dan jawab perintah, satu per baris (baris kosong diabaikan).

**Perintah.**

- `add <nama> <nilai>` menambahkan nilai dari 0 sampai 100 untuk seorang siswa, dan membuat siswa itu jika baru pertama kali muncul. Tidak mencetak apa pun.
- `remove <nama>` menghapus siswa dan mencetak `removed <nama>`.
- `top <k>` mencetak `top: ` lalu nama k siswa teratas dalam peringkat, digabung dengan `, `.
- `report` mencetak satu baris per siswa, sesuai urutan peringkat: `<nama> avg <rata-rata> best <nilai tertinggi> n <banyak nilai>`.

Setelah perintah terakhir, cetak `students <banyak siswa>`.

**Peringkat.** Rata-rata tertinggi lebih dulu; rata-rata yang sama diurutkan menurut abjad nama.

**Rata-rata.** Satu angka desimal, setengah dibulatkan ke atas, hanya dengan bilangan bulat: hitung `a10 = (jumlah * 10 + n / 2) / n` dengan pembagian bilangan bulat, lalu cetak `a10 / 10`, titik, dan `a10 % 10`. Nilai 1, 2, dan 2 menghasilkan `1.7`.

**Error** mencetak satu baris, lalu program lanjut ke perintah berikutnya:

- `error: bad score <x>` jika nilainya bukan bilangan bulat dari 0 sampai 100,
- `error: no student <nama>` jika `remove` menyebut siswa yang tidak ada,
- `error: bad number <k>` jika k bukan bilangan bulat minimal 1,
- `error: usage: add <name> <score>` (atau `usage: remove <name>`, `usage: top <k>`) jika banyaknya kata dalam perintah salah,
- `error: unknown command <kata>` untuk perintah lainnya.

`top` dan `report` mencetak `(no students)` jika buku nilainya kosong.

Bangun dari tiga bagian: tipe siswa (nama, nilai, rata-rata, baris laporan), tipe buku nilai yang menyimpan siswa di dalam map, dan fungsi `run` yang menjalankan satu perintah lalu mengembalikan baris-baris untuk dicetak. Laporkan masalah sebagai error (exception, atau nilai error di Go, Rust, C, dan C++) dan cetak semuanya di satu tempat, yaitu loop utama.

```kotlin starter
class GradeException(message: String) : Exception(message)

class Student(val name: String) {
    val scores = mutableListOf<Int>()

    /** Ten times the average, rounded half up: 85.5 is 855. */
    fun average10(): Int {
        // tulis kodemu di sini
        return 0
    }

    fun line(): String {
        // tulis kodemu di sini
        return name
    }
}

class Gradebook {
    val students = mutableMapOf<String, Student>()

    fun add(name: String, text: String) {
        // tulis kodemu di sini
    }

    fun remove(name: String) {
        // tulis kodemu di sini
    }

    fun ranking(): List<Student> {
        // tulis kodemu di sini
        return emptyList()
    }
}

/** Carries out one command and returns the lines to print. */
fun run(book: Gradebook, words: List<String>): List<String> {
    // tulis kodemu di sini
    return emptyList()
}

fun main() {
    val book = Gradebook()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(book, words).forEach(::println)
        } catch (e: GradeException) {
            println("error: ${e.message}")
        }
    }
    println("students ${book.students.size}")
}
```

```kotlin solution
class GradeException(message: String) : Exception(message)

class Student(val name: String) {
    val scores = mutableListOf<Int>()

    /** Ten times the average, rounded half up: 85.5 is 855. */
    fun average10(): Int = (scores.sum() * 10 + scores.size / 2) / scores.size

    fun line(): String {
        val a = average10()
        return "$name avg ${a / 10}.${a % 10} best ${scores.max()} n ${scores.size}"
    }
}

/** The value of a short run of digits, or null. */
fun whole(text: String): Int? = if (text.length in 1..6 && text.all { it.isDigit() }) text.toInt() else null

class Gradebook {
    val students = mutableMapOf<String, Student>()

    fun add(name: String, text: String) {
        val score = whole(text)?.takeIf { it <= 100 } ?: throw GradeException("bad score $text")
        students.getOrPut(name) { Student(name) }.scores += score
    }

    fun remove(name: String) {
        students.remove(name) ?: throw GradeException("no student $name")
    }

    fun ranking(): List<Student> = students.values.sortedWith(compareBy({ -it.average10() }, { it.name }))
}

/** Carries out one command and returns the lines to print. */
fun run(book: Gradebook, words: List<String>): List<String> {
    val command = words[0]
    val args = words.drop(1)
    return when (command) {
        "add" -> {
            if (args.size != 2) throw GradeException("usage: add <name> <score>")
            book.add(args[0], args[1])
            emptyList()
        }
        "remove" -> {
            if (args.size != 1) throw GradeException("usage: remove <name>")
            book.remove(args[0])
            listOf("removed ${args[0]}")
        }
        "top" -> {
            if (args.size != 1) throw GradeException("usage: top <k>")
            val k = whole(args[0])?.takeIf { it >= 1 } ?: throw GradeException("bad number ${args[0]}")
            val names = book.ranking().take(k).map { it.name }
            if (names.isEmpty()) listOf("(no students)") else listOf("top: ${names.joinToString(", ")}")
        }
        "report" -> book.ranking().map { it.line() }.ifEmpty { listOf("(no students)") }
        else -> throw GradeException("unknown command $command")
    }
}

fun main() {
    val book = Gradebook()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(book, words).forEach(::println)
        } catch (e: GradeException) {
            println("error: ${e.message}")
        }
    }
    println("students ${book.students.size}")
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Teori.** Setiap bagian punya satu tugas. Siswa tahu nilai-nilainya sendiri dan cara mendeskripsikan dirinya, jadi aturan pembulatan rata-rata hanya ada di satu method. Buku nilai memiliki map dari nama ke siswa: menambah berarti mencari atau membuat siswanya, menghapus berarti memeriksa namanya ada, dan peringkat adalah pengurutan dengan dua kunci (rata-rata menurun, lalu nama menaik). `run` adalah satu-satunya bagian yang tahu kata-kata perintah, dan ia tidak pernah mencetak error sendiri: ia melaporkannya, lalu loop utama mengubah setiap error menjadi baris `error:`. Karena itu satu perintah yang salah tidak pernah menghentikan program.

**Praktik.** Periksa banyaknya kata sebelum memakainya, dan pastikan nilai hanya berisi angka sebelum diubah menjadi bilangan, supaya `abc` atau `-5` menjadi error yang rapi, bukan crash. Simpan rata-rata sebagai bilangan bulat `a10` sampai saat dicetak; membagi dengan desimal lalu memformatnya membulatkan secara berbeda di tiap bahasa. Untuk peringkat, urutkan berdasarkan rata-rata yang dinegatifkan (atau bandingkan rata-ratanya dengan urutan terbalik), lalu berdasarkan nama.
<!-- /task -->
