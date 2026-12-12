---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Argumen mana yang didahulukan di `assertEquals`?
   - [x] Nilai harapan
   - [ ] Nilai hasil
   - [ ] Pesan
   > Menukarnya membuat pesan kegagalan menyesatkan.
2. Bagaimana menguji bahwa kode melempar exception?
   - [x] `assertFailsWith<SomeException> { … }`
   - [ ] `assertEquals(null, …)`
   - [ ] Tidak bisa
   > Ia mengembalikan exception-nya untuk pemeriksaan lanjutan.
3. Perintah mana yang menjalankan tes proyek Gradle?
   - [x] ./gradlew test
   - [ ] kotlin test
   - [ ] npm test
   > Tes tinggal di src/test/kotlin.
<!-- /quiz -->

<!-- task -->
## Perbaiki pembagi tagihan

`splitBill(total: Long, people: Int): List<Long>?` seharusnya mengembalikan bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak agar jumlah semua bagian sama dengan total, atau `null` untuk 0 orang. Starter berisi versi yang salah dan test runner yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki fungsinya agar semua tes lulus. Lalu, untuk setiap baris input `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris dari runner harus tetap paling awal.

```kotlin starter
fun splitBill(total: Long, people: Int): List<Long>? {
    // tulis kodemu di sini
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
```

```kotlin solution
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
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Teori.** Starter lulus 2 dari 3 tes: kasus yang gagal `splitBill(10, 3)` menunjukkan bahwa sisanya hilang (3 + 3 + 3 = 9). Membagikan `total % people` unit tambahan ke orang-orang pertama membuat jumlah semua bagian pas. List dibandingkan berdasarkan isinya dengan `==`, jadi runner bisa membandingkan hasil utuh.

**Praktik.** `List(people) { i -> … }` membangun setiap bagian dari indeksnya.
<!-- /task -->

<!-- task -->
## Fungsi bantu pemeriksa

Tulis `class Checker` dengan `fun <T> check(name: String, got: T, want: T)` yang mencetak `ok <nama>` ketika nilainya sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan menghitung yang lulus dan gagal, serta `fun summary()` yang mengembalikan `<lulus> passed, <gagal> failed`. Setiap baris input berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` berisi bilangan bulat (yang pertama boleh negatif). Hitung sebagai `Long`, panggil `check`, lalu akhiri dengan ringkasannya.

```kotlin starter
class Checker {
    // tulis kodemu di sini
    fun summary() = ""
}

fun main() {
    val checker = Checker()
    for (line in generateSequence(::readlnOrNull)) {
        val (name, expr, want) = line.split(" ")
    }
    println(checker.summary())
}
```

```kotlin solution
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

val EXPR = Regex("""(-?\d+)([-+*])(-?\d+)""")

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
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Teori.** Pemeriksaan hanya berguna jika kegagalan menampilkan kedua nilai. `==` di fungsi generik memanggil `equals`, yang membandingkan bilangan, string, dan data class berdasarkan nilai. Menyimpan penghitung sebagai property privat sebuah objek menghindari state global.

**Praktik.** `matchEntire(expr)!!.destructured` memecah ekspresi menjadi tiga grup tangkapannya dalam satu baris; `-` opsional di grup pertama membuat `-3+1` terbaca dengan benar.
<!-- /task -->
