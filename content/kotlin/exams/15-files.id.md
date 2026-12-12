---
title: Ujian: File dan path
---

<!-- quiz -->
1. Apa yang dilakukan `use { }` untuk sebuah writer?
   - [x] Menutupnya di akhir blok, bahkan setelah exception
   - [ ] Membukanya dua kali
   - [ ] Menghapus file-nya
   > Seperti try-with-resources.
2. Apa yang dilakukan `File(p).writeText(t)` terhadap file yang sudah ada?
   - [x] Mengganti isinya
   - [ ] Menambah di akhirnya
   - [ ] Melempar exception
   > appendText menambah di akhir.
3. Mengapa membaca file besar dengan `useLines`?
   - [x] Ia membaca secara malas, satu baris setiap kali, lalu menutup file-nya
   - [ ] Ia mengurutkan baris
   - [ ] Wajib
   > readLines memuat semuanya.
<!-- /quiz -->

<!-- task -->
## Simpan dan muat ulang catatan

Tulis setiap baris input yang tidak kosong (setelah spasi di kedua ujung dipangkas) ke `notes.txt` di folder sementara (`System.getProperty("java.io.tmpdir")`) sebagai `<n>. <teks>`. Lalu tambahkan baris `(<jumlah> notes)` ke file itu. Terakhir baca kembali file-nya lalu cetak persis.

```kotlin starter
import java.io.File

fun main() {
    val file = File(System.getProperty("java.io.tmpdir"), "notes.txt")
    val notes = generateSequence(::readlnOrNull).map { it.trim() }.filter { it.isNotEmpty() }.toList()
    // tulis kodemu di sini
}
```

```kotlin solution
import java.io.File

fun main() {
    val file = File(System.getProperty("java.io.tmpdir"), "notes.txt")
    val notes = generateSequence(::readlnOrNull).map { it.trim() }.filter { it.isNotEmpty() }.toList()
    file.bufferedWriter().use { out ->
        notes.forEachIndexed { i, text -> out.write("${i + 1}. $text\n") }
    }
    file.appendText("(${notes.size} notes)\n")
    print(file.readText())
}
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Teori.** `bufferedWriter().use { }` membuat atau mengganti file dan menutupnya di akhir blok, jadi semuanya sudah ada di disk sebelum langkah berikutnya. `appendText` membuka file yang sudah ada, menambah di ujungnya, lalu menutupnya. Membacanya kembali menunjukkan apa yang benar-benar tersimpan.

**Praktik.** `print` (bukan `println`) mencetak file-nya persis, karena baris terakhirnya sudah diakhiri baris baru.
<!-- /task -->

<!-- task -->
## Ringkasan CSV

Input berupa teks CSV dengan header `city,temp`. Simpan ke `temps.csv` di folder sementara, lalu baca kembali dengan `useLines`, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan bilangan; selain itu dihitung buruk. Cetak `<kota> avg <rata>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.

```kotlin starter
import java.io.File

fun main() {
    val file = File(System.getProperty("java.io.tmpdir"), "temps.csv")
    file.writeText(generateSequence(::readlnOrNull).joinToString("\n", postfix = "\n"))
    val temps = sortedMapOf<String, MutableList<Double>>()
    var bad = 0
    // tulis kodemu di sini
    println("bad lines: $bad")
}
```

```kotlin solution
import java.io.File

fun main() {
    val file = File(System.getProperty("java.io.tmpdir"), "temps.csv")
    file.writeText(generateSequence(::readlnOrNull).joinToString("\n", postfix = "\n"))
    val temps = sortedMapOf<String, MutableList<Double>>()
    var bad = 0
    file.useLines { lines ->
        for (row in lines.drop(1).filter { it.isNotEmpty() }) {
            val fields = row.split(",")
            val value = if (fields.size == 2) fields[1].toDoubleOrNull() else null
            if (value == null) bad++ else temps.getOrPut(fields[0]) { mutableListOf() } += value
        }
    }
    for ((city, values) in temps) println("$city avg %.1f".format(values.average()))
    println("bad lines: $bad")
}
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Teori.** `useLines` memberi sequence baris yang malas dan menutup file setelahnya; `drop(1)` melewati header. `fields.size == 2` menangkap baris dengan field yang terlalu sedikit atau terlalu banyak, dan `toDoubleOrNull()` menolak yang bukan bilangan. `getOrPut` membuat list untuk kota baru pada pemakaian pertama.

**Praktik.** `sortedMapOf` menjaga kota tetap terurut, jadi mencetaknya tidak butuh pengurutan tambahan.
<!-- /task -->
