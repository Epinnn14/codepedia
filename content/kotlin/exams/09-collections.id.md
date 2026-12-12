---
title: Ujian: List dan array
---

<!-- quiz -->
1. Apa yang dilakukan `listOf(1, 2)[5]`?
   - [x] Melempar IndexOutOfBoundsException
   - [ ] Mengembalikan null
   - [ ] Mengembalikan 0
   > getOrNull(5) mengembalikan null.
2. Mana yang membuat list yang bisa ditambah?
   - [x] mutableListOf()
   - [ ] listOf()
   - [ ] emptyList()
   > List adalah interface hanya-baca.
3. Berdasarkan apa `compareByDescending<P> { it.score }.thenBy { it.name }` mengurutkan?
   - [x] Skor dari tinggi ke rendah, lalu nama
   - [ ] Nama, lalu skor
   - [ ] Skor dari rendah ke tinggi
   > thenBy memutus seri.
<!-- /quiz -->

<!-- task -->
## Papan peringkat

Setiap baris berisi `nama skor`. Cetak pemain yang diurutkan berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat sesuai jumlahnya (1, 2, 2, 4).

```kotlin starter
data class Player(val name: String, val score: Int)

fun main() {
    val players = generateSequence(::readlnOrNull).map { line ->
        val (name, score) = line.split(" ")
        Player(name, score.toInt())
    }.toList()
    // tulis kodemu di sini
}
```

```kotlin solution
data class Player(val name: String, val score: Int)

fun main() {
    val players = generateSequence(::readlnOrNull).map { line ->
        val (name, score) = line.split(" ")
        Player(name, score.toInt())
    }.toList()
    val ranked = players.sortedWith(compareByDescending<Player> { it.score }.thenBy { it.name })
    var rank = 0
    ranked.forEachIndexed { i, p ->
        if (i == 0 || p.score != ranked[i - 1].score) rank = i + 1
        println("$rank. ${p.name} ${p.score}")
    }
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Teori.** `compareByDescending { it.score }.thenBy { it.name }` membangun satu comparator dari dua key: skor dari tinggi ke rendah, lalu nama. Peringkat hanya berubah ketika skornya berubah, lalu ia melompat ke posisi `i + 1`, yang melewati tempat yang dipakai bersama.

**Praktik.** `sortedWith` mengembalikan list baru, jadi `players` tetap mengikuti urutan input.
<!-- /task -->

<!-- task -->
## Rotasi dan jendela

Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang dirotasi ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 bilangan berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai bilangan yang dipisah spasi.

```kotlin starter
fun main() {
    val nums = readln().split(" ").map { it.toInt() }
    val k = readln().toInt()
    // tulis kodemu di sini
}
```

```kotlin solution
fun main() {
    val nums = readln().split(" ").map { it.toInt() }
    val k = readln().toInt()
    val shift = k % nums.size
    println((nums.drop(shift) + nums.take(shift)).joinToString(" "))
    println(if (nums.size < 3) "too short" else nums.windowed(3).maxOf { it.sum() })
}
```

```tests
in:
1 2 3 4 5
2
out:
3 4 5 1 2
12
---
in:
4 -1
5
out:
-1 4
too short
---
in:
-3 -2 -9 -1
4
out:
-3 -2 -9 -1
-12
```

<!-- explain -->
**Teori.** `k % nums.size` membuang putaran penuh, jadi rotasi 5 pada 2 item sama dengan rotasi 1. `drop` dan `take` mengembalikan list baru dan `+` menggabungkannya, sehingga `nums` tidak berubah untuk bagian kedua. `windowed(3)` mendaftar setiap deret tiga tetangga, dan `maxOf { it.sum() }` memilih jendela terbaik.

**Praktik.** Memulai dari jendela itu sendiri, bukan dari 0, menangani list yang isinya bilangan negatif semua.
<!-- /task -->
