---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Apa yang dideklarasikan `fun square(x: Int) = x * x`?
   - [x] Fungsi dengan badan ekspresi; Int disimpulkan
   - [ ] Variabel
   - [ ] Hanya lambda
   > Sama dengan { return x * x }.
2. Bagaimana menulis extension function untuk String?
   - [x] `fun String.initials(): String = …`
   - [ ] `extend String { … }`
   - [ ] `String.prototype.initials = …`
   > Di dalamnya, this adalah string-nya.
3. Apa arti tipe kembalian `Stats?`?
   - [x] Fungsi itu boleh mengembalikan null
   - [ ] Ia mengembalikan list
   - [ ] Ia tidak pernah kembali
   > Pemanggil harus menangani null.
<!-- /quiz -->

<!-- task -->
## Pemeriksa bilangan prima

Tulis `fun isPrime(n: Long): Boolean` lalu pakai: untuk setiap bilangan input `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua bilangan, cetak `primes: <jumlah>`.

```kotlin starter
fun isPrime(n: Long): Boolean {
    // tulis kodemu di sini
    return false
}

fun main() {
    var count = 0
    for (line in generateSequence(::readlnOrNull)) {
        val n = line.toLong()
    }
    println("primes: $count")
}
```

```kotlin solution
fun isPrime(n: Long): Boolean {
    if (n < 2) return false
    var d = 2L
    while (d * d <= n) {
        if (n % d == 0L) return false
        d++
    }
    return true
}

fun main() {
    var count = 0
    for (line in generateSequence(::readlnOrNull)) {
        val n = line.toLong()
        if (isPrime(n)) {
            count++
            println("$n prime")
        } else {
            println("$n not prime")
        }
    }
    println("primes: $count")
}
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Teori.** Pembagi yang lebih besar dari √n pasti berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji sampai `d * d <= n` sudah cukup: sekitar 31.623 langkah untuk 1.000.000.007. `return false` berhenti di pembagi pertama. Memakai `Long` untuk `d` mencegah `d * d` meluap.

**Praktik.** `return` lebih awal untuk `n < 2` menangani 0 dan 1 sebelum loop.
<!-- /task -->

<!-- task -->
## Minimum, maksimum, dan rata-rata

Tulis `data class Stats(val min: Int, val max: Int, val mean: Double)` dan `fun stats(values: List<Int>): Stats?` yang mengembalikan `null` untuk list kosong. Setiap baris input berisi bilangan bulat dipisah spasi (boleh tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu angka desimal, atau `empty`.

```kotlin starter
data class Stats(val min: Int, val max: Int, val mean: Double)

fun stats(values: List<Int>): Stats? {
    // tulis kodemu di sini
    return null
}

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val values = line.split(" ").filter { it.isNotEmpty() }.map { it.toInt() }
    }
}
```

```kotlin solution
data class Stats(val min: Int, val max: Int, val mean: Double)

fun stats(values: List<Int>): Stats? =
    if (values.isEmpty()) null else Stats(values.min(), values.max(), values.average())

fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val values = line.split(" ").filter { it.isNotEmpty() }.map { it.toInt() }
        val s = stats(values)
        println(if (s == null) "empty" else "min=${s.min} max=${s.max} mean=%.1f".format(s.mean))
    }
}
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Teori.** `Stats?` menjadikan "tidak ada hasil" bagian dari tipenya, jadi compiler memaksa pemanggil menangani `null` sebelum membaca `s.min`. `min()` dan `max()` melempar exception pada list kosong, itulah sebabnya pemeriksaan kosong didahulukan. Data class memberi tipe hasil kecil dengan field bernama dalam satu baris.

**Praktik.** Setelah `if (s == null) … else …`, `s` di-smart-cast menjadi `Stats` di cabang `else`.
<!-- /task -->
