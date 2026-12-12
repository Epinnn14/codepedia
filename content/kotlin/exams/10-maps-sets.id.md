---
title: Ujian: Map dan set
---

<!-- quiz -->
1. Apa yang dilakukan `map.getValue("x")` untuk key yang tidak ada?
   - [x] Melempar NoSuchElementException
   - [ ] Mengembalikan null
   - [ ] Mengembalikan 0
   > map["x"] mengembalikan null.
2. Urutan mana yang dijaga `mutableMapOf()`?
   - [x] Urutan penyisipan
   - [ ] Terurut menurut key
   - [ ] Tanpa urutan
   > toSortedMap() mengurutkan menurut key.
3. Apa yang dikembalikan `setOf(1, 2) intersect setOf(2, 3)`?
   - [x] [2]
   - [ ] [1, 2, 3]
   - [ ] [1, 3]
   > union dan subtract adalah yang lain.
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca seluruh teks. Hitung kata tanpa membedakan huruf besar/kecil, dengan kata adalah deretan huruf ASCII (karakter lain memisahkan kata). Cetak 3 kata paling sering sebagai `<kata> <jumlah>` dalam huruf kecil, seri diurutkan menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.

```kotlin starter
fun main() {
    val text = generateSequence(::readlnOrNull).joinToString("\n")
    // tulis kodemu di sini
}
```

```kotlin solution
fun main() {
    val text = generateSequence(::readlnOrNull).joinToString("\n")
    val counts = Regex("[a-z]+").findAll(text.lowercase()).map { it.value }.groupingBy { it }.eachCount()
    counts.entries
        .sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key })
        .take(3)
        .forEach { (word, n) -> println("$word $n") }
}
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Teori.** `Regex("[a-z]+").findAll` mengembalikan setiap deretan huruf di teks yang sudah dikecilkan, jadi `dog's` memberi `dog` dan `s`. `groupingBy { it }.eachCount()` membangun hitungannya dalam satu panggilan. Mengurutkan entri berdasarkan jumlah (menurun) lalu berdasarkan kata, kemudian mengambil tiga, memberi jawabannya.

**Praktik.** Entri map bisa dibongkar menjadi `(word, n)` di dalam lambda.
<!-- /task -->

<!-- task -->
## Irisan kelas

Baris pertama berisi daftar siswa kelas A, baris kedua kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing dengan nama terurut dan dipisah `, `, atau `-` jika kosong. Pakai set.

```kotlin starter
fun readSet(): Set<String> = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }.toSet()

fun main() {
    val a = readSet()
    val b = readSet()
    // tulis kodemu di sini
}
```

```kotlin solution
fun readSet(): Set<String> = (readlnOrNull() ?: "").split(" ").filter { it.isNotEmpty() }.toSet()

fun show(names: Set<String>) = if (names.isEmpty()) "-" else names.sorted().joinToString(", ")

fun main() {
    val a = readSet()
    val b = readSet()
    println("both: ${show(a intersect b)}")
    println("only A: ${show(a - b)}")
    println("only B: ${show(b - a)}")
}
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Teori.** `toSet()` membuang duplikat, jadi `x x y` menjadi `{x, y}`. `intersect` dan `-` mengembalikan set **baru** dan membiarkan `a` dan `b` tidak berubah, jadi ketiga baris memakai set aslinya. Baris yang tidak ada memberi `null` dari `readlnOrNull()`, dan `?: ""` mengubahnya menjadi set kosong.

**Praktik.** Satu fungsi bantu `show` menangani pengurutan, penggabungan, dan kasus `-`.
<!-- /task -->
