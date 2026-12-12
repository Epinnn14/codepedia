---
title: Ujian: Coroutine dan konkurensi
---

<!-- quiz -->
1. Apa yang dilakukan `delay` di dalam coroutine?
   - [x] Menangguhkan coroutine tanpa memblokir thread-nya
   - [ ] Memblokir thread
   - [ ] Mengakhiri coroutine
   > Thread.sleep memblokir.
2. Apa yang dibangun `sequence { yield(x) }`?
   - [x] Sequence malas yang dihasilkan coroutine yang berhenti di setiap yield
   - [ ] Thread
   - [ ] List
   > Nilai dihitung sesuai permintaan.
3. Apa yang dikembalikan `AtomicInteger.incrementAndGet()`?
   - [x] Nilai baru
   - [ ] Nilai lama
   - [ ] Unit
   > getAndIncrement mengembalikan yang lama.
<!-- /quiz -->

<!-- task -->
## Penjadwal round-robin

Simulasikan task kooperatif dengan sequence. Setiap baris input berisi `nama kerja`. Tulis `fun job(work: Int): Iterator<Pair<Int, Int>>` memakai `iterator { yield(…) }` yang, untuk setiap potongan paling banyak 3 unit, menghasilkan `ran to left`. Penjadwal memajukan setiap job yang belum selesai sekali per ronde, sesuai urutan input, dan mencetak `<nama> ran <unit>, <sisa> left`; ketika sebuah potongan menyisakan 0, ia juga mencetak `<nama> finished at round <r>` dan membuang job itu. Akhiri dengan `rounds <r>`.

```kotlin starter
fun job(work: Int): Iterator<Pair<Int, Int>> = iterator {
    // tulis kodemu di sini
}

fun main() {
    val jobs = generateSequence(::readlnOrNull).map { line ->
        val (name, work) = line.split(" ")
        name to job(work.toInt())
    }.toMutableList()
    var round = 0
    println("rounds $round")
}
```

```kotlin solution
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
```

```tests
in:
a 4
b 2
out:
a ran 3, 1 left
b ran 2, 0 left
b finished at round 1
a ran 1, 0 left
a finished at round 2
rounds 2
---
in:
solo 7
out:
solo ran 3, 4 left
solo ran 3, 1 left
solo ran 1, 0 left
solo finished at round 3
rounds 3
---
in:
x 3
y 3
z 1
out:
x ran 3, 0 left
x finished at round 1
y ran 3, 0 left
y finished at round 1
z ran 1, 0 left
z finished at round 1
rounds 1
```

<!-- explain -->
**Teori.** `iterator { … }` menjalankan bloknya sebagai coroutine: `yield` menyerahkan satu potongan lalu menangguhkan diri dengan `left` tetap diingat, dan panggilan `next()` berikutnya melanjutkan tepat setelahnya. Memajukan setiap job sekali per ronde adalah multitasking kooperatif di satu thread, gagasan yang sama yang dipakai coroutine untuk pekerjaan sungguhan.

**Praktik.** `removeAll { … }` mengunjungi job secara berurutan dan membuang yang lambda-nya mengembalikan `true`, jadi mencetak dan membuang terjadi dalam satu putaran.
<!-- /task -->

<!-- task -->
## Penghitung atomik

Sebuah server menghitung kunjungan untuk halaman `/home`, `/shop`, `/cart`, `/help` dengan satu `AtomicInteger` per halaman, sehingga banyak thread boleh memperbaruinya. Setiap baris input berisi path: tambah penghitungnya dengan `incrementAndGet()` lalu cetak `<path> #<n>` dengan jumlah barunya, atau `<path> 404` untuk path yang tidak dikenal. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah semua>`.

```kotlin starter
import java.util.concurrent.atomic.AtomicInteger

val PAGES = listOf("/home", "/shop", "/cart", "/help")

fun main() {
    val visits = PAGES.associateWith { AtomicInteger() }
    for (path in generateSequence(::readlnOrNull)) {
        // tulis kodemu di sini
    }
}
```

```kotlin solution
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
```

```tests
in:
/home
/shop
/home
out:
/home #1
/shop #1
/home #2
/home 2
/shop 1
total 3
---
in:
/admin
out:
/admin 404
total 0
---
in:
/help
/cart
/x
/help
out:
/help #1
/cart #1
/x 404
/help #2
/cart 1
/help 2
total 3
```

<!-- explain -->
**Teori.** `incrementAndGet()` menambah satu sebagai satu langkah atomik dan mengembalikan nilai **baru**, jadi dua thread tidak akan sama-sama membaca 1 lalu menulis 2. Memakai nilai yang dikembalikan itu, alih-alih membaca penghitungnya lagi, memberi setiap permintaan nomornya sendiri ketika berebut. Map-nya sendiri tidak pernah diubah setelah dibangun, jadi aman dibagikan.

**Praktik.** `associateWith` membangun map sesuai urutan `PAGES`, yang juga menjadi urutan laporan.
<!-- /task -->
