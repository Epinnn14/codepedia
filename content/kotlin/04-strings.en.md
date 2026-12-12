---
title: Strings and text
level: beginner
minutes: 25
summary: String templates, raw strings with trimIndent, string functions, split and joinToString, substring and indices, StringBuilder and buildString, format, and characters.
---

## Writing strings

Strings are immutable. Templates insert values with `$name` or `${expression}`. A **raw string** in triple quotes (`"""…"""`) can span lines and needs no escapes; `trimIndent()` removes the common indentation and `trimMargin()` removes everything up to a `|`. Escapes such as `\n` and `\t` work in normal strings.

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

## String functions

Functions return new strings: `uppercase()`, `lowercase()`, `trim()`, `replace`, `substring`, `padStart` and `padEnd`. `contains`, `startsWith` and `endsWith` answer yes/no, `indexOf` returns `-1` when nothing is found, and `split` with `joinToString` converts to and from lists. Indexing gives a `Char`: `s[0]`, `s.last()`; `s.length` is the number of UTF-16 units.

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

`replaceFirstChar { it.uppercase() }` capitalises the first letter; the block runs on that character. `split` keeps the empty item between two commas, and `filter { it.isNotEmpty() }` removes it.

## Building text and formatting

Joining strings with `+` in a loop creates a new string every time; `buildString { append(…) }` (a `StringBuilder` underneath) collects text efficiently. `"%-8s%5d %.2f".format(…)` formats like `printf`: `-` left-aligns, a number is the width, `.2f` gives two decimals, and `%,d` adds thousands separators. A `Char` has its own functions: `isDigit()`, `isLetter()`, `code` for its number.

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
1. What does `"total: $n"` print when n is 5?
   - [x] total: 5
   - [ ] total: $n
   - [ ] An error
   > Use ${…} for expressions.
2. What does `"a,b,,c".split(",")` return?
   - [x] [a, b, , c]
   - [ ] [a, b, c]
   - [ ] "a b c"
   > filter { it.isNotEmpty() } drops the empty item.
3. Why use buildString in a loop?
   - [x] It appends without creating a new string each time
   - [ ] It is required for templates
   - [ ] It sorts text
   > Strings are immutable.
4. What does `"%05d".format(42)` produce?
   - [x] 00042
   - [ ] 42000
   - [ ]    42
   > %5d pads with spaces.
<!-- /quiz -->
