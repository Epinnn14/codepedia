---
title: Ujian: Pemrograman fungsional
---

<!-- quiz -->
1. Apa tipe `{ x: Int -> x * 2 }`?
   - [x] (Int) -> Int
   - [ ] Int
   - [ ] Unit
   > Tipe fungsi ditulis (param) -> hasil.
2. Apa yang dikembalikan `list.partition { it > 2 }`?
   - [x] Pair: elemen yang cocok dan yang tidak
   - [ ] List yang tersaring
   - [ ] Boolean
   > Bongkar dengan val (a, b) = …
3. Apa yang dikembalikan `maxByOrNull { it.amount }` untuk list kosong?
   - [x] null
   - [ ] Exception
   - [ ] 0
   > maxBy akan melempar exception.
<!-- /quiz -->

<!-- task -->
## Pipeline pesanan

Setiap baris berisi `pelanggan jumlah status`. Dengan fungsi koleksi (tanpa loop indeks atas pesanan), cetak `paid total <jumlah>`, `cancelled <banyak>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama jika seri) atau `largest none`, dan `customers <nama>` berisi pelanggan yang lunas tanpa duplikat, terurut, dan dipisah koma, atau `none`.

```kotlin starter
data class Order(val customer: String, val amount: Long, val status: String)

fun main() {
    val orders = generateSequence(::readlnOrNull).map { line ->
        val (c, a, s) = line.split(" ")
        Order(c, a.toLong(), s)
    }.toList()
    // tulis kodemu di sini
}
```

```kotlin solution
data class Order(val customer: String, val amount: Long, val status: String)

fun main() {
    val orders = generateSequence(::readlnOrNull).map { line ->
        val (c, a, s) = line.split(" ")
        Order(c, a.toLong(), s)
    }.toList()
    val paid = orders.filter { it.status == "paid" }
    val largest = paid.maxByOrNull { it.amount }
    val names = paid.map { it.customer }.distinct().sorted()
    println("paid total ${paid.sumOf { it.amount }}")
    println("cancelled ${orders.count { it.status == "cancelled" }}")
    println(largest?.let { "largest ${it.customer} ${it.amount}" } ?: "largest none")
    println("customers ${if (names.isEmpty()) "none" else names.joinToString(",")}")
}
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Teori.** Setiap fungsi menamai satu langkah: `filter` memilih, `map` mengambil, `distinct` dan `sorted` merapikan, `sumOf` dan `count` meringkas. `maxByOrNull` mengembalikan elemen pertama dengan key terbesar, atau `null` untuk list kosong, jadi kasus "none" terlihat di tipenya.

**Praktik.** Data class mengubah setiap baris menjadi field bernama, sehingga pipeline membaca `it.amount` alih-alih `parts[1]`.
<!-- /task -->

<!-- task -->
## Penyusun fungsi

Baris pertama berisi bilangan `x`; baris kedua berisi daftar langkah dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun list berisi `Pair<String, (Long) -> Long>` dari langkah yang valid (lambda yang menangkap N), sambil mencetak `skip <langkah>` untuk langkah yang tidak dikenal atau salah bentuk, yang tidak dimasukkan. Lalu terapkan fungsinya secara berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`.

```kotlin starter
fun main() {
    var x = readln().toLong()
    val steps = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }
    val pipeline = mutableListOf<Pair<String, (Long) -> Long>>()
    // tulis kodemu di sini
    println("result $x")
}
```

```kotlin solution
fun build(step: String): ((Long) -> Long)? {
    val parts = step.split(":")
    val n = parts.getOrNull(1)?.toLongOrNull()
    return when {
        step == "neg" -> { v -> -v }
        step == "sq" -> { v -> v * v }
        parts.size == 2 && n != null && parts[0] == "add" -> { v -> v + n }
        parts.size == 2 && n != null && parts[0] == "mul" -> { v -> v * n }
        else -> null
    }
}

fun main() {
    var x = readln().toLong()
    val steps = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }
    val pipeline = mutableListOf<Pair<String, (Long) -> Long>>()
    for (step in steps) {
        val fn = build(step)
        if (fn == null) println("skip $step") else pipeline += step to fn
    }
    for ((name, fn) in pipeline) {
        x = fn(x)
        println("$name -> $x")
    }
    println("result $x")
}
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Teori.** `(Long) -> Long` adalah tipe fungsi, dan lambda `{ v -> v + n }` **menangkap** `n`, jadi setiap langkah mengingat bilangannya sendiri setelah `build` selesai. Mengembalikan `null` untuk langkah yang tidak valid menjaga parsing tetap di satu tempat, dan tipe fungsi nullable `((Long) -> Long)?` mendokumentasikannya.

**Praktik.** Menyimpan nama langkah di samping fungsinya dalam `Pair` membuat loop kedua bisa mencetak apa yang diterapkannya.
<!-- /task -->
