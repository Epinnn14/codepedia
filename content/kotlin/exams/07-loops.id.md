---
title: Ujian: Perulangan
---

<!-- quiz -->
1. Berapa kali `for (i in 1..10 step 3)` berjalan?
   - [x] 4
   - [ ] 3
   - [ ] 10
   > i bernilai 1, 4, 7, dan 10.
2. Apa yang dilakukan `repeat(3) { … }`?
   - [x] Menjalankan blok 3 kali
   - [ ] Mengulang string
   - [ ] Mengulang selamanya
   > Bloknya menerima indeks 0, 1, 2.
3. Apa yang dilakukan `continue`?
   - [x] Melompat ke iterasi berikutnya
   - [ ] Keluar dari loop
   - [ ] Mengulang loop
   > break keluar dari loop.
<!-- /quiz -->

<!-- task -->
## Tabel perkalian

Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap bilangan rata kanan dalam 4 kolom.

```kotlin starter
fun main() {
    val n = readln().toInt()
    // tulis kodemu di sini
}
```

```kotlin solution
fun main() {
    val n = readln().toInt()
    for (row in 1..n) {
        println((1..n).joinToString("") { col -> "%4d".format(row * col) })
    }
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Teori.** Loop `for` menelusuri baris dan `(1..n).joinToString` membangun sel-sel satu baris, jadi pekerjaan di dalamnya berjalan n × n kali. Membangun satu baris sebagai satu string lalu mencetaknya sekali menjaga sel dan baris barunya tetap bersama.

**Praktik.** `"%4d"` meratakan setiap hasil kali ke kanan sehingga kolomnya sejajar.
<!-- /task -->

<!-- task -->
## Langkah Collatz

Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`. Nilainya bisa melebihi 2 miliar.

```kotlin starter
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val start = line.toLong()
        // tulis kodemu di sini
    }
}
```

```kotlin solution
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val start = line.toLong()
        var n = start
        var peak = start
        var steps = 0
        while (n != 1L) {
            n = if (n % 2 == 0L) n / 2 else 3 * n + 1
            peak = maxOf(peak, n)
            steps++
        }
        println("$start: $steps steps, peak $peak")
    }
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Teori.** Loop `while` cocok ketika jumlah iterasi tidak diketahui; kondisinya diperiksa lebih dulu, jadi awal 1 berjalan nol langkah. `Long` mencegah `3n + 1` meluap, dan membandingkan dengan `1L` menjaga kedua sisi tetap `Long`.

**Praktik.** `maxOf(peak, n)` memperbarui puncak di setiap langkah tanpa menyimpan deretnya.
<!-- /task -->
