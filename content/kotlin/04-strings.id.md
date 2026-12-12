---
title: String dan teks
level: beginner
minutes: 25
summary: String template, raw string dengan trimIndent, fungsi string, split dan joinToString, substring dan indeks, StringBuilder dan buildString, format, dan karakter.
---

## Menulis string

String bersifat immutable. Template menyisipkan nilai dengan `$name` atau `${ekspresi}`. **Raw string** dalam tiga tanda kutip (`"""…"""`) bisa membentang beberapa baris dan tidak butuh escape; `trimIndent()` membuang indentasi yang sama dan `trimMargin()` membuang semua sampai `|`. Escape seperti `\n` dan `\t` bekerja di string biasa.

```kotlin run
fun main() {
    val user = mapOf("name" to "Sari", "city" to "Bandung")
    val items = 3
    println("${user["name"]} from ${user["city"]} has $items items")
    println("tab:\tend, dollar: \$items")
    val total = 37_500
    val receipt = """
        Receipt for ${user["name"]}
          Items: $items
        Total: Rp$total
    """.trimIndent()
    println(receipt)
    println("""C:\Users\sari has no escapes""")
}
```
```output
Sari from Bandung has 3 items
tab:	end, dollar: $items
Receipt for Sari
  Items: 3
Total: Rp37500
C:\Users\sari has no escapes
```

## Fungsi string

Fungsi mengembalikan string baru: `uppercase()`, `lowercase()`, `trim()`, `replace`, `substring`, `padStart`, dan `padEnd`. `contains`, `startsWith`, dan `endsWith` menjawab ya/tidak, `indexOf` mengembalikan `-1` ketika tidak ada yang ditemukan, dan `split` bersama `joinToString` mengubah ke dan dari list. Indeks memberi `Char`: `s[0]`, `s.last()`; `s.length` adalah jumlah unit UTF-16.

```kotlin run
fun main() {
    val s = "  budi santoso  "
    val name = s.trim()
    println("${s.length} ${name.length}")
    println("${name.uppercase()} | ${name.replaceFirstChar { it.uppercase() }}")
    println(name.split(" ").joinToString(" ") { w -> w.replaceFirstChar { it.uppercase() } })
    println("${name.contains("san")} ${name.startsWith("budi")} ${name.indexOf("x")} ${name.indexOf("san")}")
    println("${name.substring(0, 4)} ${name.takeLast(7)} ${name[0]}${name.last()} ${name.reversed()}")
    println("${"-".repeat(5)} [${"7".padStart(3, '0')}] [${"ab".padEnd(5)}]")

    val csv = "rice,eggs,,tea"
    val parts = csv.split(",")
    println("${parts.size}: $parts")
    println(parts.filter { it.isNotEmpty() }.joinToString(" | "))
}
```
```output
16 12
BUDI SANTOSO | Budi santoso
Budi Santoso
true true -1 5
budi santoso bo osotnas idub
----- [007] [ab   ]
4: [rice, eggs, , tea]
rice | eggs | tea
```

`replaceFirstChar { it.uppercase() }` membesarkan huruf pertama; bloknya berjalan pada karakter itu. `split` menyimpan item kosong di antara dua koma, dan `filter { it.isNotEmpty() }` membuangnya.

## Menyusun teks dan format

Menggabungkan string dengan `+` di dalam loop membuat string baru setiap kali; `buildString { append(…) }` (sebuah `StringBuilder` di baliknya) mengumpulkan teks dengan efisien. `"%-8s%5d %.2f".format(…)` memformat seperti `printf`: `-` meratakan ke kiri, bilangan adalah lebarnya, `.2f` memberi dua desimal, dan `%,d` menambahkan pemisah ribuan. `Char` punya fungsinya sendiri: `isDigit()`, `isLetter()`, dan `code` untuk bilangannya.

```kotlin run
fun main() {
    val line = buildString {
        for (i in 1..5) {
            append(i)
            if (i < 5) append(", ")
        }
    }
    println(line)
    println("[%-8s][%8s][%05d][%.2f]".format("Kopi", "Kopi", 42, 3.14159))
    println("Rp%,d".format(1_250_000).replace(',', '.'))
    val code = "A7x"
    println(code.map { c -> if (c.isDigit()) "digit" else if (c.isUpperCase()) "upper" else "lower" })
    println("${'A'.code} ${'a' + 1} ${"Café".length} ${"Café".uppercase()}")
}
```
```output
1, 2, 3, 4, 5
[Kopi    ][    Kopi][00042][3.14]
Rp1.250.000
[upper, digit, lower]
65 b 4 CAFÉ
```

<!-- quiz -->
1. Apa yang dicetak `"total: $n"` ketika n bernilai 5?
   - [x] total: 5
   - [ ] total: $n
   - [ ] Error
   > Pakai ${…} untuk ekspresi.
2. Apa yang dikembalikan `"a,b,,c".split(",")`?
   - [x] [a, b, , c]
   - [ ] [a, b, c]
   - [ ] "a b c"
   > filter { it.isNotEmpty() } membuang item kosong.
3. Mengapa memakai buildString di dalam loop?
   - [x] Ia menambah tanpa membuat string baru setiap kali
   - [ ] Wajib untuk template
   - [ ] Ia mengurutkan teks
   > String bersifat immutable.
4. Apa hasil `"%05d".format(42)`?
   - [x] 00042
   - [ ] 42000
   - [ ]    42
   > %5d mengisi dengan spasi.
<!-- /quiz -->
