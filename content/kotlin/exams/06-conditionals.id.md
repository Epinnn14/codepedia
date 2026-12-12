---
title: Ujian: Percabangan
---

<!-- quiz -->
1. Apa hasil `when (x) { 1, 2 -> "small" else -> "big" }` untuk 2?
   - [x] "small"
   - [ ] "big"
   - [ ] Error kompilasi
   > Sebuah cabang bisa berisi beberapa nilai.
2. Apakah `when` yang dipakai sebagai ekspresi boleh tanpa `else`?
   - [x] Hanya jika compiler bisa membuktikan semua kasus tercakup
   - [ ] Selalu
   - [ ] Tidak pernah
   > Enum dan sealed type memenuhi syarat.
3. Apa yang terjadi setelah `if (x is String)` di dalam bloknya?
   - [x] x di-smart-cast menjadi String
   - [ ] Tidak ada
   - [ ] x menjadi null
   > Tidak perlu cast eksplisit.
<!-- /quiz -->

<!-- task -->
## Huruf nilai

Setiap baris berisi sebuah nilai. Cetak `<baris> <huruf>` dengan 85 sampai 100 adalah `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Nilai di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`. Pakai `when` dengan range.

```kotlin starter
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val score = line.trim().toIntOrNull()
        // tulis kodemu di sini
    }
}
```

```kotlin solution
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val score = line.trim().toIntOrNull()
        val grade = when (score) {
            in 85..100 -> "A"
            in 70..84 -> "B"
            in 55..69 -> "C"
            in 0..54 -> "D"
            else -> "invalid"
        }
        println("${line.trim()} $grade")
    }
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Teori.** `in 85..100` menguji apakah nilainya berada di dalam range. Baris yang bukan bilangan memberi `null` dari `toIntOrNull()`, dan `null` tidak berada di range mana pun, jadi ia jatuh ke `else` bersama nilai di luar rentang. `when` adalah ekspresi, jadi nilainya langsung masuk ke `grade`.

**Praktik.** Menulis setiap range secara lengkap membuat batasnya mudah diperiksa.
<!-- /task -->

<!-- task -->
## Perintah kalkulator

Setiap baris berisi `a op b` dengan bilangan bulat dan operator `+ - * / %`, dipisah spasi. Pakai `when` pada operator untuk mencetak hasilnya. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.

```kotlin starter
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val (left, op, right) = line.split(" ")
        val a = left.toLong()
        val b = right.toLong()
        // tulis kodemu di sini
    }
}
```

```kotlin solution
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val (left, op, right) = line.split(" ")
        val a = left.toLong()
        val b = right.toLong()
        val result = when {
            (op == "/" || op == "%") && b == 0L -> "error: division by zero"
            op == "+" -> a + b
            op == "-" -> a - b
            op == "*" -> a * b
            op == "/" -> a / b
            op == "%" -> a % b
            else -> "error: unknown operator $op"
        }
        println(result)
    }
}
```

```tests
in:
3 + 4
10 / 3
out:
7
3
---
in:
7 % 0
2 ^ 3
out:
error: division by zero
error: unknown operator ^
---
in:
-9 / 2
-9 % 2
6 * 7
out:
-4
-1
42
```

<!-- explain -->
**Teori.** Menaruh pemeriksaan nol di awal berarti cabang `/` dan `%` tidak pernah menerima pembagi nol; `when` hanya mengevaluasi cabang yang dipilihnya. `/` pada bilangan bulat di Kotlin memotong ke arah nol (`-9 / 2` adalah `-4`) dan `%` mengikuti tanda operand kiri (`-9 % 2` adalah `-1`).

**Praktik.** Cabang-cabangnya mengembalikan `Long` atau `String`, jadi `result` bertipe bersama `Any` dan `println` mencetak keduanya.
<!-- /task -->
