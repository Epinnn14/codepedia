---
title: Proyek mini: buku kas dengan undo
---

Program lengkap yang memakai isi bab-bab Mahir: fungsi sebagai nilai, referensi dan salinan, serta menjaga data tetap benar saat ada yang gagal. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku kas dengan undo

Kelola rekening sebuah toko kecil dan jawab perintah, satu per baris (baris kosong diabaikan). Setiap rekening adalah list perubahan bertanda; saldonya adalah jumlah semua perubahan itu.

**Perintah.**

- `open <nama> <jumlah>` membuka rekening dengan perubahan pertama `+jumlah`.
- `deposit <nama> <jumlah>` menambahkan `+jumlah`; `withdraw <nama> <jumlah>` menambahkan `-jumlah`.
- `transfer <dari> <ke> <jumlah>` menambahkan `-jumlah` ke rekening pertama dan `+jumlah` ke rekening kedua.
- `undo` membatalkan perintah terakhir yang mengubah sesuatu dan mencetak `undone <perintah itu>`, kata-katanya digabung dengan satu spasi. Beberapa `undo` berturut-turut mundur lebih jauh.
- `history <nama>` mencetak `<nama>: ` lalu perubahan beserta tandanya, digabung dengan `, `, misalnya `sari: +100, -30, +20`.
- `report` mencetak `<nama> <saldo>` untuk setiap rekening, saldo tertinggi lebih dulu dan saldo yang sama diurutkan menurut abjad, lalu `total <jumlah semua saldo>`. Jika belum ada rekening, cetak `(no accounts)`.

Perintah yang mengubah data (open, deposit, withdraw, transfer) tidak mencetak apa pun. Setelah perintah terakhir, cetak `accounts <banyak rekening>`.

**Error** mencetak satu baris, tidak mengubah apa pun, dan tidak bisa di-undo. Periksa dengan urutan ini:

1. `error: unknown command <kata>`,
2. `error: usage: <perintah dan kata-katanya>` jika banyaknya kata salah, misalnya `usage: transfer <from> <to> <amount>` atau `usage: undo`,
3. `error: bad amount <x>` jika jumlahnya bukan bilangan bulat 1 sampai 999999 yang hanya ditulis dengan angka,
4. `error: account exists <nama>` (open), `error: no account <nama>` (perintah lainnya, nama pertama lebih dulu),
5. `error: same account` jika transfer menyebut rekening yang sama dua kali,
6. `error: insufficient funds <nama>` jika withdraw atau transfer membuat saldo menjadi negatif,
7. `error: nothing to undo`.

Bangun `undo` dari snapshot: sebelum sebuah perintah mengubah apa pun, simpan salinan semua rekening bersama perintahnya, lalu `undo` mengembalikan salinan terakhir. Salinannya harus dalam (salin list-nya juga, bukan hanya map-nya), kalau tidak perubahan berikutnya ikut masuk ke salinan. Pakai alat fungsional bahasamu (map, filter, sum, sort dengan key) untuk `history` dan `report`.

```kotlin starter
class LedgerException(message: String) : Exception(message)

val COMMANDS = mapOf(
    "open" to ("open <name> <amount>" to 2),
    "deposit" to ("deposit <name> <amount>" to 2),
    "withdraw" to ("withdraw <name> <amount>" to 2),
    "transfer" to ("transfer <from> <to> <amount>" to 3),
    "undo" to ("undo" to 0),
    "history" to ("history <name>" to 1),
    "report" to ("report" to 0),
)

/** A whole number from 1 to 999999, written with digits only. */
fun amount(text: String): Int {
    // tulis kodemu di sini
    return 0
}

typealias Accounts = MutableMap<String, MutableList<Int>> // name -> signed changes

class Ledger {
    var accounts: Accounts = mutableMapOf()
    val undo = ArrayDeque<Pair<String, Accounts>>() // command line, accounts before it

    /** A deep copy: the lists are copied too, so later changes cannot reach it. */
    fun snapshot(): Accounts {
        // tulis kodemu di sini
        return accounts
    }

    fun balance(name: String): Int {
        // tulis kodemu di sini
        return 0
    }

    fun ranking(): List<String> {
        // tulis kodemu di sini
        return emptyList()
    }
}

/** Carries out one command and returns the lines to print. */
fun run(ledger: Ledger, words: List<String>): List<String> {
    // tulis kodemu di sini
    return emptyList()
}

fun main() {
    val ledger = Ledger()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(ledger, words).forEach(::println)
        } catch (e: LedgerException) {
            println("error: ${e.message}")
        }
    }
    println("accounts ${ledger.accounts.size}")
}
```

```kotlin solution
class LedgerException(message: String) : Exception(message)

val COMMANDS = mapOf(
    "open" to ("open <name> <amount>" to 2),
    "deposit" to ("deposit <name> <amount>" to 2),
    "withdraw" to ("withdraw <name> <amount>" to 2),
    "transfer" to ("transfer <from> <to> <amount>" to 3),
    "undo" to ("undo" to 0),
    "history" to ("history <name>" to 1),
    "report" to ("report" to 0),
)

/** A whole number from 1 to 999999, written with digits only. */
fun amount(text: String): Int {
    val n = if (text.length in 1..6 && text.all { it.isDigit() }) text.toInt() else 0
    if (n < 1) throw LedgerException("bad amount $text")
    return n
}

typealias Accounts = MutableMap<String, MutableList<Int>> // name -> signed changes

class Ledger {
    var accounts: Accounts = mutableMapOf()
    val undo = ArrayDeque<Pair<String, Accounts>>() // command line, accounts before it

    /** A deep copy: the lists are copied too, so later changes cannot reach it. */
    fun snapshot(): Accounts = accounts.mapValues { it.value.toMutableList() }.toMutableMap()

    fun balance(name: String): Int = accounts.getValue(name).sum()

    fun changes(name: String): MutableList<Int> = accounts[name] ?: throw LedgerException("no account $name")

    fun ranking(): List<String> = accounts.keys.sortedWith(compareBy({ -balance(it) }, { it }))
}

/** Carries out one command and returns the lines to print. */
fun run(ledger: Ledger, words: List<String>): List<String> {
    val command = words[0]
    val args = words.drop(1)
    val (usage, size) = COMMANDS[command] ?: throw LedgerException("unknown command $command")
    if (args.size != size) throw LedgerException("usage: $usage")
    val acc = ledger.accounts
    when (command) {
        "undo" -> {
            val (line, before) = ledger.undo.removeLastOrNull() ?: throw LedgerException("nothing to undo")
            ledger.accounts = before
            return listOf("undone $line")
        }
        "history" -> return listOf("${args[0]}: " + ledger.changes(args[0]).joinToString(", ") { if (it > 0) "+$it" else "$it" })
        "report" -> {
            if (acc.isEmpty()) return listOf("(no accounts)")
            return ledger.ranking().map { "$it ${ledger.balance(it)}" } + "total ${acc.keys.sumOf { ledger.balance(it) }}"
        }
    }
    val a = amount(args.last())
    val before = ledger.snapshot()
    when (command) {
        "open" -> {
            if (args[0] in acc) throw LedgerException("account exists ${args[0]}")
            acc[args[0]] = mutableListOf(a)
        }
        "deposit" -> ledger.changes(args[0]) += a
        "withdraw" -> {
            val c = ledger.changes(args[0])
            if (ledger.balance(args[0]) < a) throw LedgerException("insufficient funds ${args[0]}")
            c += -a
        }
        else -> {
            val from = ledger.changes(args[0])
            val to = ledger.changes(args[1])
            if (args[0] == args[1]) throw LedgerException("same account")
            if (ledger.balance(args[0]) < a) throw LedgerException("insufficient funds ${args[0]}")
            from += -a
            to += a
        }
    }
    ledger.undo.addLast(words.joinToString(" ") to before)
    return emptyList()
}

fun main() {
    val ledger = Ledger()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(ledger, words).forEach(::println)
        } catch (e: LedgerException) {
            println("error: ${e.message}")
        }
    }
    println("accounts ${ledger.accounts.size}")
}
```

```tests
in:
open sari 100
open budi 50
deposit budi 70
withdraw sari 30
transfer budi sari 20
history sari
history budi
report
out:
sari: +100, -30, +20
budi: +50, +70, -20
budi 100
sari 90
total 190
accounts 2
---
in:
open ana 10
withdraw ana 11
transfer ana ana 5
transfer ana zed 5
deposit zed 1
open ana 5
deposit ana -3
deposit ana 0
withdraw  ana  4
history ana
fly away
out:
error: insufficient funds ana
error: same account
error: no account zed
error: no account zed
error: account exists ana
error: bad amount -3
error: bad amount 0
ana: +10, -4
error: unknown command fly
accounts 1
---
in:
undo
open x 5
open y 5
deposit x 10
undo
undo
report
history y
undo
report
undo
out:
error: nothing to undo
undone deposit x 10
undone open y 5
x 5
total 5
error: no account y
undone open x 5
(no accounts)
error: nothing to undo
accounts 0
---
in:
open a 7
open b 9
open c 7
transfer b c 2
report
undo extra
report now
history
transfer a b
undo
report
out:
c 9
a 7
b 7
total 23
error: usage: undo
error: usage: report
error: usage: history <name>
error: usage: transfer <from> <to> <amount>
undone transfer b c 2
b 9
a 7
c 7
total 23
accounts 3
```

<!-- explain -->
**Teori.** `undo` bisa bekerja karena setiap perubahan didahului snapshot seluruh buku kas, dan snapshot hanya aman jika tidak berbagi apa pun dengan data yang sedang dipakai. Map menyimpan referensi ke list-listnya: menyalin map saja menghasilkan map baru yang menunjuk ke list yang sama, sehingga deposit berikutnya ikut mengubah salinan "lama", dan `undo` mengembalikan keadaan yang sudah berisi perubahan itu. Salinan dalam (deep copy) juga menyalin setiap list. (Di C array berada di dalam struct, jadi menyalin struct sudah merupakan salinan dalam; di PHP array disalin saat di-assign; di Rust `clone` menyalin semua yang dimilikinya.) Ide kedua adalah memeriksa semuanya sebelum mengubah apa pun: transfer yang gagal di tengah jalan akan membuat uang hilang, jadi semua pemeriksaan dijalankan dulu dan kedua perubahan terjadi bersamaan di akhir.

**Praktik.** Ikuti urutan pemeriksaan persis seperti di daftar; tes bergantung padanya, dan itu urutan yang diharapkan pembaca (apakah ini perintah, apakah lengkap, apakah jumlahnya masuk akal, apakah rekeningnya ada, apakah uangnya cukup). Ambil snapshot sebelum perubahan pertama, tetapi simpan ke tumpukan undo hanya setelah perintahnya berhasil, supaya perintah yang gagal tidak pernah bisa di-undo. Saldo adalah `sum` dari perubahan, `history` adalah `map` dari setiap perubahan ke teks bertanda yang digabung dengan `, `, dan peringkat adalah satu pengurutan dengan dua kunci: saldo yang dinegatifkan, lalu nama.
<!-- /task -->
