---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Bisakah mengubah karakter dengan `s[0] = 'X'`?
   - [x] Tidak, string bersifat immutable
   - [ ] Ya
   - [ ] Hanya untuk string var
   > Bangun string baru sebagai gantinya.
2. Apa yang dikembalikan `"budi".replaceFirstChar { it.uppercase() }`?
   - [x] "Budi"
   - [ ] "BUDI"
   - [ ] "budI"
   > Ia membiarkan sisanya tidak berubah.
3. Apa yang dikembalikan `"a  b".split(" ")`?
   - [x] [a, , b]
   - [ ] [a, b]
   - [ ] "a b"
   > Pecah dengan Regex(" +") untuk menyatukan deretan spasi.
<!-- /quiz -->

<!-- task -->
## Inisial dan huruf kapital

Baca nama lengkap (huruf ASCII, kata dipisah satu spasi atau lebih). Cetak nama dengan huruf awal kapital (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.

```kotlin starter
fun main() {
    val words = readln().trim().split(Regex(" +"))
    // tulis kodemu di sini
}
```

```kotlin solution
fun main() {
    val words = readln().trim().split(Regex(" +"))
    println(words.joinToString(" ") { w -> w.lowercase().replaceFirstChar { it.uppercaseChar() } })
    println(words.joinToString("") { "${it[0].uppercaseChar()}." })
}
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Teori.** `trim()` membuang spasi di kedua ujung dan `split(Regex(" +"))` memecah pada deretan spasi, jadi tidak pernah ada kata kosong. Setiap kata dikecilkan dulu lalu huruf pertamanya dibesarkan, yang mengubah `NURHALIZA` menjadi `Nurhaliza`.

**Praktik.** `joinToString` dengan transformasi membangun dan menggabungkan dalam satu panggilan.
<!-- /task -->

<!-- task -->
## Cek palindrom

Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan huruf besar/kecil. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.

```kotlin starter
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        // tulis kodemu di sini
    }
}
```

```kotlin solution
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val kept = line.filter { it.isLetterOrDigit() }.lowercase()
        println(if (kept == kept.reversed()) "yes" else "no")
    }
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Teori.** `filter { it.isLetterOrDigit() }` hanya menyimpan karakter yang penting dan `lowercase()` menghapus perbedaan huruf besar/kecil. Membandingkan hasilnya dengan `reversed()`-nya menjawab pertanyaan dalam satu ekspresi; `==` pada string membandingkan isinya.

**Praktik.** `generateSequence(::readlnOrNull)` mengubah input menjadi sequence berisi baris yang berakhir di `null`.
<!-- /task -->
