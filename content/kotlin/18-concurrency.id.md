---
title: Coroutine dan konkurensi
level: advanced
minutes: 30
summary: Coroutine dengan runBlocking, launch, dan async, suspend function dan delay, structured concurrency dengan coroutineScope, Dispatchers, state bersama dengan Mutex dan atomic, channel, dan Flow.
---

## Coroutine

Jawaban Kotlin untuk konkurensi adalah **coroutine** (pustaka `kotlinx.coroutines`): task ringan yang bisa berhenti sejenak tanpa memblokir thread. `suspend fun` boleh berhenti sejenak, misalnya di `delay(ms)` atau panggilan jaringan. `runBlocking { }` memulai dunia coroutine dari `main`, `launch { }` memulai task yang tidak mengembalikan apa pun, dan `async { }` task yang mengembalikan `Deferred` yang `await()`-nya memberi hasilnya. Puluhan ribu coroutine bisa berjalan di beberapa thread saja.

<!-- diagram: event-loop -->

```kotlin run
import kotlinx.coroutines.*

suspend fun fetch(name: String, ms: Long): String {
    delay(ms) // pauses this coroutine, not the thread
    return "$name done"
}

fun main() = runBlocking {
    val start = System.currentTimeMillis()
    val a = async { fetch("prices", 300) }
    val b = async { fetch("stock", 300) }
    println("${a.await()}, ${b.await()}")
    println("both in parallel: ${System.currentTimeMillis() - start < 550}")

    val jobs = List(10_000) { i -> launch { delay(100); if (i == 9_999) println("last of 10000 coroutines") } }
    jobs.joinAll()
}
```
```output
prices done, stock done
both in parallel: true
last of 10000 coroutines
```

Kedua fetch itu menunggu bersamaan, jadi totalnya sekitar 300 ms, bukan 600. `runBlocking` menunggu setiap coroutine anaknya sebelum kembali: itulah **structured concurrency**. `coroutineScope { }` melakukan hal yang sama di dalam suspend function, dan jika satu anak gagal, saudaranya dibatalkan.

## State bersama

Coroutine di `Dispatchers.Default` benar-benar berjalan paralel di beberapa thread, jadi state bersama yang bisa diubah butuh perlindungan: `AtomicInteger` untuk satu penghitung, `Mutex` dengan `withLock { }` untuk pembaruan yang lebih besar, atau membatasinya ke satu coroutine. Thread JVM biasa (`thread { }`) dan `synchronized` juga bekerja di Kotlin.

```kotlin run
import kotlinx.coroutines.*
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import java.util.concurrent.atomic.AtomicInteger

fun main() = runBlocking {
    var unsafe = 0
    val atomic = AtomicInteger()
    var guarded = 0
    val mutex = Mutex()
    coroutineScope {
        repeat(100) {
            launch(Dispatchers.Default) {
                repeat(1_000) {
                    unsafe++
                    atomic.incrementAndGet()
                    mutex.withLock { guarded++ }
                }
            }
        }
    }
    println("atomic ${atomic.get()} guarded $guarded unsafe<=100000 ${unsafe <= 100_000}")
}
```
```output
atomic 100000 guarded 100000 unsafe<=100000 true
```

`unsafe++` terdiri dari baca, tambah, dan tulis; dua thread bisa saling menyela dan kehilangan pembaruan, jadi nilai akhirnya biasanya di bawah 100.000 dan berubah dari satu jalan ke jalan berikutnya. Penghitung atomic dan yang dilindungi mutex selalu tepat.

## Channel dan Flow

`Channel` mengoper nilai antar coroutine, seperti antrean dengan `send` dan `receive` yang bisa berhenti sejenak. `Flow` adalah deret asinkron yang dingin: `flow { emit(x) }` menghasilkan nilai ketika dikumpulkan, dan operator seperti `map`, `filter`, dan `take` bekerja seperti pada sequence.

```kotlin run
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.flow.*

fun ticks(): Flow<Int> = flow {
    var n = 0
    while (true) {
        delay(10)
        emit(++n)
    }
}

fun main() = runBlocking {
    val jobs = Channel<String>()
    launch {
        for (file in listOf("a.jpg", "b.jpg", "c.jpg")) jobs.send(file)
        jobs.close()
    }
    for (file in jobs) println("resize $file")

    println(ticks().map { it * it }.filter { it % 2 == 1 }.take(3).toList())
}
```
```output
resize a.jpg
resize b.jpg
resize c.jpg
[1, 9, 25]
```

<!-- quiz -->
1. Apa yang dilakukan `delay(100)` di dalam coroutine?
   - [x] Menghentikan coroutine sejenak tanpa memblokir thread
   - [ ] Memblokir thread
   - [ ] Memulai thread baru
   > Thread.sleep akan memblokir.
2. Apa beda `launch` dan `async`?
   - [x] async mengembalikan Deferred dengan hasil; launch mengembalikan Job
   - [ ] Tidak ada
   - [ ] launch berjalan di komputer lain
   > await() membaca hasilnya.
3. Apa yang dijamin structured concurrency?
   - [x] Sebuah scope menunggu coroutine anaknya, dan kegagalan membatalkan saudaranya
   - [ ] Coroutine berjalan berurutan
   - [ ] Tidak ada
   > Tidak ada coroutine yang bocor.
4. Bagaimana membuat `counter++` aman antar coroutine di Dispatchers.Default?
   - [x] Pakai AtomicInteger atau Mutex
   - [ ] Pakai var alih-alih val
   - [ ] Selalu aman
   > Mereka berjalan di beberapa thread.
<!-- /quiz -->
