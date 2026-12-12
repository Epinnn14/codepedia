---
title: Idiom dan gaya
level: advanced
minutes: 25
summary: val alih-alih var, data class dan copy, null safety dengan ?. ?: dan let, when dan sealed type, extension function, argumen bernama dan bawaan, scope function secukupnya, konvensi penamaan, dan ktlint.
---

## Kotlin dalam beberapa aturan

- `val` sebagai bawaan, koleksi hanya-baca sebagai bawaan; `var` dan `Mutable…` hanya di tempat yang state-nya memang berubah.
- Data class untuk nilai, `copy` untuk "mengubahnya"; sealed type dan `when` untuk himpunan kasus yang tertutup.
- `?.`, `?:`, dan `?.let` alih-alih `!!` dan pemeriksaan null bersarang.
- Argumen bawaan dan bernama alih-alih overload dan builder.
- Fungsi koleksi alih-alih loop indeks; extension function untuk fungsi bantu kecil yang terbaca alami.

```kotlin run
enum class CupSize(val price: Int) { SMALL(15_000), MEDIUM(20_000), LARGE(26_000) }

data class Coffee(val size: CupSize = CupSize.MEDIUM, val extraShot: Boolean = false, val note: String? = null) {
    val price get() = size.price + if (extraShot) 6_000 else 0
}

data class Address(val city: String)
data class Customer(val name: String, val address: Address?)

fun main() {
    val order = Coffee(extraShot = true)
    val big = order.copy(size = CupSize.LARGE)
    println("${order.size} ${order.price} | ${big.size} ${big.price}")
    println(order.note ?: "no note")
    val guest: Customer? = null
    println(guest?.address?.city ?: "unknown city")
    Customer("Sari", Address("Bandung")).address?.let { println("ship to ${it.city}") }
}
```
```output
MEDIUM 26000 | LARGE 32000
no note
unknown city
ship to Bandung
```

## Sebelum dan sesudah

Logika yang sama ditulis dengan dua cara: yang pertama memakai string nullable, `!!`, dan `if` bersarang; yang kedua memakai sealed interface, `when`, dan extension function.

```kotlin run
// Before
fun labelOld(status: String?, customer: String?): String {
    if (status != null) {
        if (status == "paid") {
            return "Lunas: " + customer!!
        } else {
            if (status == "pending") return "Menunggu"
        }
    }
    return "Tidak dikenal"
}

// After
sealed interface Status {
    data class Paid(val customer: String) : Status
    data object Pending : Status
}

fun Status?.label(): String = when (this) {
    is Status.Paid -> "Lunas: $customer"
    Status.Pending -> "Menunggu"
    null -> "Tidak dikenal"
}

fun main() {
    println("${labelOld("paid", "Sari")} | ${Status.Paid("Sari").label()}")
    println("${labelOld(null, null)} | ${null.label()}")
    println(Status.Pending.label())

    val numbers = listOf(4, 7, 10, 3)
    var total = 0
    for (i in 0 until numbers.size) if (numbers[i] % 2 == 0) total += numbers[i] // index loop
    println("$total ${numbers.filter { it % 2 == 0 }.sum()}")                     // idiomatic
}
```
```output
Lunas: Sari | Lunas: Sari
Tidak dikenal | Tidak dikenal
Menunggu
14 14
```

## Penamaan dan perkakas

- `PascalCase` untuk class dan object, `camelCase` untuk fungsi, property, dan variabel, `UPPER_SNAKE_CASE` untuk `const val` dan entri enum di banyak basis kode; package dengan huruf kecil.
- Indentasi empat spasi, koma di akhir list banyak baris, badan ekspresi untuk fungsi satu baris.
- Biarkan **ktlint** atau formatter IntelliJ menyelesaikan urusan format, dan **detekt** melaporkan code smell, di CI.
- Scope function (`let`, `apply`, `also`, `run`, `with`) berguna, tetapi merangkai beberapa sekaligus membuat kode sulit dibaca; utamakan variabel lokal biasa jika ragu.

<!-- quiz -->
1. Mana yang sebaiknya menjadi bawaan untuk variabel lokal?
   - [x] val
   - [ ] var
   - [ ] lateinit var
   > Pakai var hanya ketika nilainya berubah.
2. Apa pilihan yang lebih baik daripada `customer!!`?
   - [x] `?.`, `?:`, atau tipe yang tidak bisa null
   - [ ] Dua `!!`
   - [ ] try/catch di sekitarnya
   > !! melempar NullPointerException.
3. Bagaimana "mengubah" field dari nilai data class?
   - [x] `value.copy(field = new)`
   - [ ] `value.field = new` pada property val
   - [ ] Tidak bisa
   > copy mengembalikan objek baru.
4. Penamaan mana yang cocok untuk fungsi Kotlin?
   - [x] `totalPrice`
   - [ ] `TotalPrice`
   - [ ] `total_price`
   > Class memakai PascalCase.
<!-- /quiz -->
