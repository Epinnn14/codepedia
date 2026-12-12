---
title: Pengenalan dan program pertama
level: beginner
minutes: 15
summary: Untuk apa Kotlin dibuat, fun main dan println, string template, error kompilasi, dan exception yang menghentikan program.
---

## Apa itu Kotlin

Kotlin adalah bahasa bertipe statis buatan JetBrains yang berjalan di Java Virtual Machine (JVM), di browser (Kotlin/JS dan Wasm), dan secara native. Kotlin adalah bahasa yang dianjurkan untuk aplikasi Android, dan dipakai untuk back end dengan Spring Boot dan Ktor. Kotlin bekerja dengan setiap pustaka Java, tetapi lebih ringkas dan lebih aman: tipe disimpulkan sendiri, `null` adalah bagian dari sistem tipe, serta data class, extension function, dan coroutine sudah tersedia.

Kotlin belum bisa berjalan di dalam tab browser, jadi di halaman ini programmu dikirim ke **layanan compiler JetBrains** (yang ada di balik play.kotlinlang.org), dikompilasi untuk JVM, lalu dijalankan di sana. Ini butuh koneksi internet, dan folder kerja di server bersifat hanya-baca; pelajaran file memakai folder sementara sebagai gantinya.

<!-- diagram: how-code-runs -->

## Program pertamamu

Program Kotlin dimulai dari `fun main()`. `println` mencetak nilai dan baris baru, `print` mencetak tanpa baris baru. String bisa berisi **template**: `$name` menyisipkan variabel dan `${ekspresi}` menyisipkan ekspresi apa pun. Pernyataan tidak butuh titik koma.

```kotlin run
fun main() {
    println("hello what can we build now?")
    val year = 2026
    println("20 lessons in $year")
    println("next year is ${year + 1}")
    print("no newline, ")
    println("then one")
    println(listOf(3, 1, 2).sorted())
}
```
```output
hello what can we build now?
20 lessons in 2026
next year is 2027
no newline, then one
[1, 2, 3]
```

`val` mendeklarasikan nilai yang tidak bisa diberi nilai baru. `listOf(3, 1, 2).sorted()` menunjukkan bahwa koleksi tercetak dengan rapi tanpa kode tambahan.

## Komentar dan error kompilasi

Komentar `//` berlaku sampai akhir baris, `/* … */` bisa membentang beberapa baris, dan `/** … */` di atas fungsi adalah komentar KDoc yang ditampilkan editor sebagai bantuan. Kotlin dikompilasi sebelum berjalan: compiler memeriksa setiap tipe dan menolak program dengan menyebut file, baris, kolom, dan masalahnya. Tidak ada yang berjalan sampai programnya berhasil dikompilasi.

```kotlin run
/** Adds 11% tax to a price in rupiah. */
fun withTax(price: Int): Int {
    return price + price * 11 / 100
}

fun main() {
    println("start")
    val total = withTax("12500")
    println(total)
}
```
```output
Main.kt:8:25: error: Argument type mismatch: actual type is 'String', but 'Int' was expected.
```

`withTax` mengharapkan `Int`, dan `"12500"` adalah `String`, jadi compiler berhenti di baris 8. `start` tidak pernah tercetak.

## Exception

Beberapa kesalahan baru bisa ditemukan ketika program berjalan: membagi bilangan bulat dengan nol, membaca melewati ujung list, mengubah `"abc"` menjadi bilangan. Kotlin melaporkannya dengan **melempar exception**. Jika tidak ada yang menangkapnya (pelajaran 13), program berhenti dan mencetak tipe exception, pesannya, dan baris tempat terjadinya. Output yang sudah tercetak sebelum titik itu tetap ada.

```kotlin run
fun main() {
    val prices = listOf(12500, 5000, 0)
    for (p in prices) {
        println("per item: ${100000 / p}")
    }
    println("never printed")
}
```
```output
per item: 8
per item: 20
Exception in thread "main" java.lang.ArithmeticException: / by zero
    at main (Main.kt:4)
```

Dua baris pertama tercetak, lalu `100000 / 0` melempar `ArithmeticException` dan program berhenti di baris 4.

## Cara membaca kursus ini

Setiap pelajaran punya program pendek yang bisa kamu jalankan dan ubah, serta kuis. Di akhir setiap bab, ujian berisi pertanyaan dan soal coding dengan tes; kamu lulus dengan nilai 100%, dan setiap jawaban, benar atau salah, dilengkapi penjelasan.

<!-- quiz -->
1. Di mana program Kotlin dimulai?
   - [x] Di `fun main()`
   - [ ] Di baris pertama file
   - [ ] Di `class Main`
   > main juga bisa menerima args: Array<String>.
2. Apa yang dicetak `println("sum ${2 + 3}")`?
   - [x] sum 5
   - [ ] sum ${2 + 3}
   - [ ] sum 23
   > $name bisa dipakai untuk variabel biasa.
3. Sebuah program punya error tipe di baris 20. Apakah baris 1 sampai 19 berjalan?
   - [x] Tidak, tidak ada yang berjalan sampai programnya berhasil dikompilasi
   - [ ] Ya
   - [ ] Hanya baris println
   > Exception berbeda: output sebelumnya tetap ada.
4. Apa arti `val`?
   - [x] Nilai yang tidak bisa diberi nilai baru
   - [ ] Variabel yang bisa berubah
   - [ ] Konstanta yang diketahui saat kompilasi
   > var bisa diberi nilai baru; const val ditentukan saat kompilasi.
<!-- /quiz -->
