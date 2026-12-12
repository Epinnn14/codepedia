---
title: Catatan Tugas dalam Kotlin
level: intermediate
minutes: 20
summary: Program daftar tugas lengkap yang memakai sebagian besar isi dua puluh pelajaran, dengan peta dari setiap bagian kode kembali ke pelajarannya.
---

## Apa yang dilakukan program ini

Catatan Tugas adalah daftar tugas yang kamu kendalikan dengan perintah yang diketik. Program membaca satu perintah per baris, mencetak hasilnya, dan menyimpan tugas di memori. Program yang sama ada di setiap bahasa di situs ini, dengan perintah yang sama, sehingga kamu bisa membandingkan cara tiap bahasa memecahkan masalah yang sama.

Perintahnya berbahasa Inggris, seperti kebanyakan program sungguhan:

| Perintah | Fungsinya |
| --- | --- |
| `add Beli beras #rumah !high` | menambah tugas; kata yang diawali `#` adalah tag, `!high` atau `!low` mengatur prioritas |
| `list` atau `list #rumah` | menampilkan tugas, yang belum selesai lebih dulu, lalu menurut prioritas |
| `done 1`, `undo 1` | menandai tugas selesai atau belum selesai |
| `remove 1` | menghapus tugas |
| `find beras` | mencari di judul dan tag |
| `stats` | menghitung tugas menurut status dan tag |
| `export` | mencetak setiap tugas sebagai satu baris JSON |
| `help` | menampilkan daftar perintah |

Baris yang diawali `//` diabaikan, jadi kamu bisa menaruh catatan di input. Kesalahan seperti `done 9` atau perintah yang tidak dikenal mencetak baris `error:` dan program tetap berjalan.

## Cara program disusun

Program dipecah sehingga setiap bagian punya satu tugas:

1. **`Task`** adalah class dengan property hanya-baca untuk field-nya (hanya `done` yang berupa `var`) dan dua fungsi, `line` dan `json`, yang menampilkannya.
2. **`TaskList`** memiliki map tugas privat yang key-nya id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ketika ada yang salah ia melempar `TaskException`.
3. **`run`** mengubah satu perintah menjadi baris-baris untuk dicetak. Hanya di sinilah nama-nama perintah dikenal.
4. **`main`** membaca baris dengan `generateSequence(::readlnOrNull)`, mencetak setiap perintah setelah `>`, dan menangkap `TaskException` untuk mencetak baris `error:`.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `fun main`, `println`, blok komentar `//` di bagian atas | [Pengenalan dan program pertama](#/kotlin/intro) |
| `val` tingkat atas berupa map `PRIORITIES` dan `MARKS`, `var nextId` | [Variabel dan tipe](#/kotlin/variables) |
| persentase yang dibulatkan di `stats` dengan pembagian bilangan bulat, `&&` dan `||` | [Operator dan ekspresi](#/kotlin/operators) |
| `"%3d …".format`, string template, `startsWith`, `removePrefix`, `lowercase`, `drop(1)` | [String dan teks](#/kotlin/strings) |
| `generateSequence(::readlnOrNull)`, `split(Regex("\\s+"))`, `toIntOrNull` | [Input dan output](#/kotlin/input-output) |
| `when` dengan cabang string di `run`, `when` tanpa subjek di `add`, `if` sebagai ekspresi | [Percabangan](#/kotlin/conditionals) |
| `for` atas kata dan baris, `continue` di `main` | [Perulangan](#/kotlin/loops) |
| fungsi `run` dan `show`, badan ekspresi, `buildString` di `jsonString` | [Fungsi](#/kotlin/functions) |
| list berisi kata, tag, dan baris output, `firstOrNull`, `ifEmpty` | [List dan array](#/kotlin/collections) |
| `linkedMapOf` tugas yang key-nya id dan `groupingBy { }.eachCount()` untuk hitungan tag | [Map dan set](#/kotlin/maps-sets) |
| class `Task` dan `TaskList`, konstruktor primer, `private val` | [Class dan objek](#/kotlin/oop) |
| `show` menerima `List<Task>` apa pun; gagasan yang sama bisa menjadi interface dengan `line()` | [Interface, sealed type, dan generik](#/kotlin/interfaces) |
| `TaskException` buatan sendiri, `throw` sebagai ekspresi setelah `?:`, satu `try`/`catch` di `main` | [Error dan exception](#/kotlin/errors) |
| satu file dengan deklarasi tingkat atas; proyek sungguhan memecahnya per package | [Package, visibilitas, dan Gradle](#/kotlin/modules) |
| JSON yang dibangun manual dengan escape, pekerjaan yang dilakukan kotlinx.serialization di program yang lebih besar | [File dan path](#/kotlin/files) |
| `filter`, `map`, `sortedWith(compareBy(…))`, `count`, `flatMap`, `?.let` | [Pemrograman fungsional](#/kotlin/functional) |
| `sorted()` mengembalikan objek `Task` yang sama, jadi `done` mengubah tugas yang tersimpan | [Memori, referensi, dan penyalinan](#/kotlin/memory) |
| satu thread: setiap perintah selesai sebelum berikutnya | [Coroutine dan konkurensi](#/kotlin/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji dengan kotlin.test | [Testing dan debugging](#/kotlin/testing) |
| `val` sebagai bawaan, `nextId` yang dijaga dengan `private var`, tipe nullable alih-alih nilai penanda | [Idiom dan gaya](#/kotlin/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran oleh `when` tanpa subjek: `#` yang diikuti teks adalah tag, `!` yang diikuti prioritas yang dikenal mengaturnya, dan selain itu menjadi bagian judul. Ketiga hasil dikembalikan sebagai `Triple` dan dibongkar dalam satu baris.

```kotlin run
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
        println("\"$judul\" tag=${tag.size} prioritas=$prioritas")
    }
}
```
```output
"Beli beras" tag=1 prioritas=high
"Bayar 100! tagihan # !segera" tag=0 prioritas=normal
```

Baris kedua menunjukkan kasus tepian: `100!` dan `!segera` bukan prioritas dan `#` sendirian bukan tag, jadi ketiganya tetap di judul.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `compareBy` menerima beberapa selektor dan baru membandingkan dengan selektor berikutnya jika seri, jadi satu baris mengungkapkan ketiga aturan itu.

```kotlin run
data class T(val id: Int, val selesai: Boolean, val urutan: Int)

fun main() {
    val tugas = listOf(T(1, true, 0), T(2, false, 1), T(4, false, 2), T(5, false, 0))
    println(tugas.sortedWith(compareBy({ it.selesai }, { it.urutan }, { it.id })).map { it.id })
}
```
```output
[5, 2, 4, 1]
```

`Boolean` bersifat `Comparable` dengan `false` sebelum `true`, jadi `{ it.selesai }` menaruh tugas yang belum selesai lebih dulu tanpa mengubah penanda itu menjadi bilangan.

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Pakai ulang `get`, dan putuskan apakah judul baru yang kosong harus melempar `TaskException`.
2. Ubah `Task` menjadi `data class` dengan `val done` lalu buat `done` mengganti tugas yang tersimpan dengan `copy(done = true)` (pelajaran 11 dan 20).
3. Simpan tugas ke `tasks.json` setelah setiap perubahan dan muat saat mulai dengan kotlinx.serialization; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).
4. Pindahkan `Task` dan `TaskList` ke package tersendiri, lalu tulis tes kotlin.test untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
