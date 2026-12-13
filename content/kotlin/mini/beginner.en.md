---
title: Mini project: a shopping receipt
---

A complete little program that uses what the Beginner chapters teach: reading input, text, whole numbers, decisions, loops and functions. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Shopping receipt

Read a shopping list and print a receipt.

**Input.** The first line is the name of the shop. Every line after it is one item written as `name quantity price`, for example `rice 2 12500`. Empty lines are ignored.

**Rules.**

- Print the shop's name in capital letters first.
- A line is valid when it has exactly three words, the quantity and the price are written with digits only, and the quantity is at least 1. Print any other line as `skipped: <the line>` and leave it out of everything else.
- For a valid line print `<name> x<quantity> @ <price> = <quantity times price>`.
- After the last line print a line of ten dashes, `----------`, then `items <valid lines>, units <sum of the quantities>`, `subtotal <sum of the line totals>`, `discount <d>`, `total <subtotal minus d>`, and `biggest <name> <total>` for the line with the largest total (the first one if two are equal), or `biggest -` when no line was valid.
- The discount is 10% of the subtotal, rounded down, when the subtotal is at least 100000, and 0 otherwise.

Use two helper functions, one that checks and splits a line and one that works out the discount (named in your language's style), so the main loop stays short.

```text
Warung Sari          WARUNG SARI
rice 2 12500         rice x2 @ 12500 = 25000
tea two 5000         skipped: tea two 5000
egg 10 2000          egg x10 @ 2000 = 20000
                     ----------
                     items 2, units 12
                     subtotal 45000
                     discount 0
                     total 45000
                     biggest rice 25000
```

```kotlin starter
/** One valid line of the receipt. */
data class Line(val item: String, val qty: Int, val price: Int)

/** The parsed line, or null when it is not a valid item. */
fun parseLine(line: String): Line? {
    // your code here
    return null
}

fun discount(subtotal: Int): Int {
    // your code here
    return 0
}

fun main() {
    println(readln().trim().uppercase())
    for (raw in generateSequence(::readlnOrNull)) {
        val line = raw.trim()
        // your code here
    }
    println("----------")
}
```

```kotlin solution
/** One valid line of the receipt. */
data class Line(val item: String, val qty: Int, val price: Int)

val DIGITS = Regex("""\d+""")

/** The parsed line, or null when it is not a valid item. */
fun parseLine(line: String): Line? {
    val parts = line.split(Regex("""\s+"""))
    if (parts.size != 3 || !DIGITS.matches(parts[1]) || !DIGITS.matches(parts[2])) return null
    val qty = parts[1].toInt()
    return if (qty >= 1) Line(parts[0], qty, parts[2].toInt()) else null
}

fun discount(subtotal: Int): Int = if (subtotal >= 100_000) subtotal / 10 else 0

fun main() {
    println(readln().trim().uppercase())
    var items = 0
    var units = 0
    var subtotal = 0
    var biggest: Pair<String, Int>? = null
    for (raw in generateSequence(::readlnOrNull)) {
        val line = raw.trim()
        if (line.isEmpty()) continue
        val p = parseLine(line)
        if (p == null) {
            println("skipped: $line")
            continue
        }
        val total = p.qty * p.price
        println("${p.item} x${p.qty} @ ${p.price} = $total")
        items++
        units += p.qty
        subtotal += total
        if (biggest == null || total > biggest.second) biggest = p.item to total
    }
    val off = discount(subtotal)
    println("----------")
    println("items $items, units $units")
    println("subtotal $subtotal")
    println("discount $off")
    println("total ${subtotal - off}")
    println(biggest?.let { "biggest ${it.first} ${it.second}" } ?: "biggest -")
}
```

```tests
in:
Warung Sari
rice 2 12500
tea two 5000
egg 10 2000
out:
WARUNG SARI
rice x2 @ 12500 = 25000
skipped: tea two 5000
egg x10 @ 2000 = 20000
----------
items 2, units 12
subtotal 45000
discount 0
total 45000
biggest rice 25000
---
in:
Toko Budi
laptop 1 95000
mouse 2 5000
out:
TOKO BUDI
laptop x1 @ 95000 = 95000
mouse x2 @ 5000 = 10000
----------
items 2, units 3
subtotal 105000
discount 10500
total 94500
biggest laptop 95000
---
in:
kios
pen 0 3000
book 2
cup -1 500
out:
KIOS
skipped: pen 0 3000
skipped: book 2
skipped: cup -1 500
----------
items 0, units 0
subtotal 0
discount 0
total 0
biggest -
---
in:
Pasar Pagi
a 1 50000

b 2 25000
out:
PASAR PAGI
a x1 @ 50000 = 50000
b x2 @ 25000 = 50000
----------
items 2, units 3
subtotal 100000
discount 10000
total 90000
biggest a 50000
```

<!-- explain -->
**Theory.** The program is one pass over the input. Everything the summary needs (how many lines, how many units, the subtotal, the biggest line) is kept in variables declared before the loop and updated once per valid line, so nothing has to be stored or read twice. Checking a line in its own function keeps the rules in one place: the main loop only asks "is this line valid?" and either prints it or skips it. The discount is a pure function of the subtotal, which makes it easy to test on its own: 99999 gives 0, 100000 gives 10000.

**Practice.** Split the line on spaces and check the number of words before looking at them, then check that the quantity and price contain only digits before converting them, so `two` or `-1` never reach the conversion. For the biggest line, compare with `>` rather than `>=`: then a later line with the same total does not replace the first one. Print the summary only after the loop has ended.
<!-- /task -->
