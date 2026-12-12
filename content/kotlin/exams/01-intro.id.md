---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Fungsi mana yang mencetak nilai diikuti baris baru?
   - [x] println
   - [ ] print
   - [ ] echo
   > print tidak menambahkan baris baru.
2. Apa hasil evaluasi `"${1 + 2} items"`?
   - [x] "3 items"
   - [ ] "${1 + 2} items"
   - [ ] "12 items"
   > Template mengevaluasi ekspresinya.
3. Sebuah program punya error tipe. Apa yang berjalan?
   - [x] Tidak ada; ia harus dikompilasi dulu
   - [ ] Semua sebelum error itu
   - [ ] Semua kecuali baris itu
   > Exception saat berjalan berbeda.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Kotlin.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.

```kotlin starter
fun main() {
    val name = readln()
    // tulis kodemu di sini
    println(name)
}
```

```kotlin solution
fun main() {
    val name = readln()
    println("Hello, $name!")
    println("Welcome to Kotlin.")
    println("$name has ${name.length} characters.")
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Kotlin.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Kotlin.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to Kotlin.
Al has 2 characters.
```

<!-- explain -->
**Teori.** `readln()` mengembalikan seluruh baris tanpa baris barunya, jadi nama berspasi tetap utuh. Template menyisipkan variabel dengan `$name` dan ekspresi apa pun dengan `${…}`, seperti `${name.length}`.

**Praktik.** `val` tepat di sini: namanya tidak pernah berubah setelah dibaca.
<!-- /task -->

<!-- task -->
## Nama dalam kotak

Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.

```kotlin starter
fun main() {
    val name = readln()
    // tulis kodemu di sini
    println("| $name |")
}
```

```kotlin solution
fun main() {
    val name = readln()
    val edge = "+" + "-".repeat(name.length + 2) + "+"
    println(edge)
    println("| $name |")
    println(edge)
}
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Teori.** `"-".repeat(n)` membangun string berisi satu potongan yang diulang, dan `+` menggabungkan string. Membangun garis tepi sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

**Praktik.** Menamai nilai sesuai isinya (`edge`) membuat tiga baris output mudah dibaca.
<!-- /task -->
