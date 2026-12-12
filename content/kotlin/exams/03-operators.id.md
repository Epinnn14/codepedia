---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `-7 % 3` di Kotlin?
   - [x] -1
   - [ ] 2
   - [ ] 1
   > (-7).mod(3) memberi 2.
2. Apa yang dibandingkan `"a" == "a"`?
   - [x] Nilai, dengan equals
   - [ ] Hanya referensi
   - [ ] Panjang
   > === membandingkan referensi.
3. Apa hasil `x ?: 0` ketika x bernilai null?
   - [x] 0
   - [ ] null
   - [ ] Exception
   > Ini adalah operator Elvis.
<!-- /quiz -->

<!-- task -->
## Memecah waktu

Baca jumlah detik (0 atau lebih, muat di Int). Cetak sebagai `H:MM:SS` dengan jam tanpa nol di depan, sedangkan menit dan detik dua digit.

```kotlin starter
fun main() {
    val total = readln().toInt()
    // tulis kodemu di sini
}
```

```kotlin solution
fun main() {
    val total = readln().toInt()
    val hours = total / 3600
    val minutes = total % 3600 / 60
    val seconds = total % 60
    println("%d:%02d:%02d".format(hours, minutes, seconds))
}
```

```tests
in:
3725
out:
1:02:05
---
in:
59
out:
0:00:59
---
in:
90000
out:
25:00:00
```

<!-- explain -->
**Teori.** `/` pada bilangan bulat memberi hasil bagi bulat dan `%` sisanya. `total % 3600` adalah sisa setelah jam penuh, dan membaginya dengan 60 memberi menit; `/` dan `%` punya prioritas yang sama dan berjalan dari kiri ke kanan.

**Praktik.** `%02d` melengkapi bilangan bulat menjadi dua digit dengan nol di depan.
<!-- /task -->

<!-- task -->
## Penjumlahan aman

Setiap baris berisi dua bilangan `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` jika jumlahnya muat di `UByte` (paling banyak `UByte.MAX_VALUE`), selain itu `a+b=overflow`.

```kotlin starter
fun main() {
    while (true) {
        val line = readlnOrNull() ?: break
        val (a, b) = line.split(" ").map { it.toInt() }
        // tulis kodemu di sini
    }
}
```

```kotlin solution
fun main() {
    while (true) {
        val line = readlnOrNull() ?: break
        val (a, b) = line.split(" ").map { it.toInt() }
        val sum = a + b
        if (sum > UByte.MAX_VALUE.toInt()) {
            println("$a+$b=overflow")
        } else {
            println("$a+$b=$sum ${if (sum % 2 == 0) "even" else "odd"}")
        }
    }
}
```

```tests
in:
1 2
200 55
out:
1+2=3 odd
200+55=255 odd
---
in:
250 10
out:
250+10=overflow
---
in:
0 0
128 128
100 28
out:
0+0=0 even
128+128=overflow
100+28=128 even
```

<!-- explain -->
**Teori.** Bilangan-bilangan itu dijumlahkan sebagai `Int`, jadi jumlahnya sendiri tidak pernah meluap; membandingkannya dengan `UByte.MAX_VALUE.toInt()` (255) menentukan apakah ia muat di satu byte tanpa tanda. Mengubah `256.toUByte()` akan diam-diam berputar ke 0, itulah sebabnya pemeriksaan didahulukan.

**Praktik.** Karena `if` adalah ekspresi, kata paritas dipilih di dalam template.
<!-- /task -->
