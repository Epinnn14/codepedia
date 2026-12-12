---
title: Pemrograman fungsional
level: advanced
minutes: 25
summary: Lambda dan tipe fungsi, trailing lambda dan it, referensi fungsi, higher-order function, pipeline koleksi dengan map, filter, fold, dan groupBy, scope function, dan sequence malas.
---

## Lambda dan tipe fungsi

Lambda ditulis `{ x: Int -> x * 2 }`, dan variabel bisa menyimpannya dengan **tipe fungsi** seperti `(Int) -> Int`. Ketika lambda punya satu parameter, `it` menamainya. Jika argumen terakhir sebuah panggilan adalah lambda, ia ditulis di luar tanda kurung: `list.map { it * 2 }`. `::nama` merujuk ke fungsi yang sudah ada, dan fungsi bisa menerima dan mengembalikan fungsi lain.

```kotlin run
fun applyTwice(f: (Int) -> Int, x: Int) = f(f(x))

fun multiplier(factor: Int): (Int) -> Int = { x -> x * factor }

fun isLong(s: String) = s.length > 3

fun main() {
    val square: (Int) -> Int = { it * it }
    val rate = 0.11
    val withTax = { price: Int -> Math.round(price * (1 + rate)) }
    val triple = multiplier(3)
    println("${square(5)} ${withTax(10_000)} ${triple(4)}")
    println("${applyTwice(square, 3)} ${applyTwice(triple, 2)}")
    println(listOf("tea", "coffee", "milk").filter(::isLong))
    val addThenSquare = { x: Int -> x + 1 }.andThen(square)
    println(addThenSquare(4))
}

fun <A, B, C> ((A) -> B).andThen(next: (B) -> C): (A) -> C = { a -> next(this(a)) }
```
```output
25 11100 12
81 18
[coffee, milk]
25
```

`multiplier(3)` mengembalikan lambda yang **menangkap** `factor`. Komposisi tidak tersedia bawaan, tetapi extension generik tiga baris sudah menambahkannya.

## Pipeline koleksi

Koleksi Kotlin hadir dengan puluhan fungsi yang menggambarkan *apa* yang terjadi: `filter` memilih, `map` mengubah, `sumOf`, `count`, `maxByOrNull`, dan `fold` meringkas, `groupBy`, `partition`, dan `associate` menata, `distinct` dan `sorted` merapikan. Setiap langkah mengembalikan koleksi baru dan membiarkan aslinya tidak berubah.

<!-- diagram: pipeline -->

```kotlin run
data class Order(val customer: String, val amount: Long, val status: String)

fun main() {
    val orders = listOf(
        Order("ana", 50_000, "paid"),
        Order("budi", 20_000, "cancelled"),
        Order("ana", 75_000, "paid"),
        Order("cici", 30_000, "paid"),
    )
    val (paid, other) = orders.partition { it.status == "paid" }
    println("paid total ${paid.sumOf { it.amount }}")
    println("cancelled ${other.count { it.status == "cancelled" }}")
    println("largest ${paid.maxByOrNull { it.amount }?.let { "${it.customer} ${it.amount}" } ?: "none"}")
    println("customers ${paid.map { it.customer }.distinct().sorted().joinToString(",")}")
    println(orders.fold(0L) { sum, o -> sum + o.amount })
    println(orders.groupBy { it.customer }.mapValues { (_, list) -> list.sumOf { it.amount } })
}
```
```output
paid total 155000
cancelled 1
largest ana 75000
customers ana,cici
175000
{ana=125000, budi=20000, cici=30000}
```

## Scope function dan sequence

`let`, `also`, `apply`, `run`, dan `with` menjalankan sebuah blok dengan sebuah objek: `?.let { }` hanya berjalan untuk nilai bukan-null, `apply { }` mengonfigurasi objek lalu mengembalikannya, `also { }` menambah efek samping seperti logging. Koleksi bersifat **eager**: setiap langkah membangun list penuh. `asSequence()` (atau `generateSequence`) membuat pipeline menjadi **malas**, sehingga elemen mengalir satu per satu dan sequence tanpa akhir bisa bekerja.

```kotlin run
fun main() {
    val name: String? = "sari"
    name?.let { println("Hello, ${it.replaceFirstChar(Char::uppercase)}") }
    val list = mutableListOf<Int>().apply {
        add(3)
        add(1)
    }.also { println("built $it") }
    println(list.sorted())

    val evenSquares = generateSequence(1) { it + 1 }.map { it * it }.filter { it % 2 == 0 }
    println(evenSquares.take(5).toList())
    val fib = generateSequence(0 to 1) { (a, b) -> b to a + b }.map { it.first }
    println(fib.take(10).toList())
}
```
```output
Hello, Sari
built [3, 1]
[1, 3]
[4, 16, 36, 64, 100]
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

<!-- quiz -->
1. Apa `it` di dalam `list.map { it * 2 }`?
   - [x] Parameter tunggal lambda itu
   - [ ] List-nya
   - [ ] Kata kunci untuk loop
   > Beri nama eksplisit ketika lambda-nya memanjang.
2. Apa yang dikembalikan `listOf(1, 2, 3).fold(0) { acc, x -> acc + x }`?
   - [x] 6
   - [ ] [1, 3, 6]
   - [ ] 0
   > sum() melakukan hal yang sama di sini.
3. Kapan `value?.let { … }` menjalankan bloknya?
   - [x] Hanya ketika value bukan null
   - [ ] Selalu
   - [ ] Hanya ketika value bernilai null
   > Di dalamnya, it adalah nilai yang bukan null.
4. Mengapa `generateSequence(1) { it + 1 }.take(5)` bisa selesai?
   - [x] Sequence bersifat malas dan hanya menghitung yang diminta
   - [ ] Kotlin membatasinya otomatis
   - [ ] Tidak selesai
   > List tidak bisa tanpa akhir.
<!-- /quiz -->
