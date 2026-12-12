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

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa Kotlin ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `TaskList.add(words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di Kotlin:** `when` tanpa subjek memilih kelompoknya, `tags += ...` menambah ke list yang bisa diubah, dan `Task(nextId++, ...)` memberikan id sekaligus menaikkan penghitungnya.

### 2. Mencari tugas lewat id-nya: `TaskList.get(text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di Kotlin:** `digits.all { it.isDigit() }` dan `toIntOrNull()` mengembalikan `null` alih-alih melempar exception, dan `id?.let { tasks[it] } ?: throw TaskException(...)` mengubah setiap kegagalan menjadi error yang sama.

### 3. Menampilkan tugas sebagai satu baris: `Task.line()`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di Kotlin:** `"%3d %s %s %s%s".format(...)` menyusun barisnya dan `joinToString(" ") { "#$it" }` membangun tag-nya.

### 4. Urutan tampilan: `TaskList.sorted()`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di Kotlin:** `sortedWith(compareBy({ it.done }, { PRIORITIES.getValue(it.priority) }, { it.id }))`: setiap selektor baru dipakai jika selektor sebelumnya seri, dan `false` datang sebelum `true`.

### 5. Mencari: `find in run()`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di Kotlin:** `filter { word in it.title.lowercase() || it.hasTag(word) }`; `in` memanggil `contains` untuk teks maupun list.

### 6. Statistik: `TaskList.stats()`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di Kotlin:** `(100 * done + total / 2) / total` membulatkan dengan bilangan bulat, `groupingBy { it }.eachCount()` menghitung tag-nya, dan `compareBy({ -it.value }, { it.key })` mengurutkannya.

### 7. Ekspor sebagai JSON: `Task.json() and jsonString()`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di Kotlin:** `buildString` dengan `when` atas setiap karakter meng-escape teksnya tanpa pustaka tambahan.

### 8. Menjalankan satu perintah: `run(tasks, command, args)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di Kotlin:** `when` adalah ekspresi, jadi `return when (command) { ... }` mengembalikan baris dari cabang yang berjalan; `first ?: throw ...` menangani argumen yang tidak ada.

### 9. Loop utama: `main()`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di Kotlin:** `generateSequence(::readlnOrNull)` membaca baris sampai input habis, `split(Regex("\\s+"))` memecah, dan `try`/`catch (e: TaskException)` mencetak baris error-nya.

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
