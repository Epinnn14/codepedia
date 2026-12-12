---
title: Exam: Strings and text
---

<!-- quiz -->
1. Can you change a character with `s[0] = 'X'`?
   - [x] No, strings are immutable
   - [ ] Yes
   - [ ] Only for var strings
   > Build a new string instead.
2. What does `"budi".replaceFirstChar { it.uppercase() }` return?
   - [x] "Budi"
   - [ ] "BUDI"
   - [ ] "budI"
   > It leaves the rest unchanged.
3. What does `"a  b".split(" ")` return?
   - [x] [a, , b]
   - [ ] [a, b]
   - [ ] "a b"
   > Split on Regex(" +") to merge runs of spaces.
<!-- /quiz -->

<!-- task -->
## Initials and title case

Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.

```kotlin starter
fun main() {
    val words = readln().trim().split(Regex(" +"))
    // your code here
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
**Theory.** `trim()` removes the spaces at both ends and `split(Regex(" +"))` splits on runs of spaces, so there are never empty words. Each word is lowered first and then its first letter raised, which turns `NURHALIZA` into `Nurhaliza`.

**Practice.** `joinToString` with a transform builds and joins in one call.
<!-- /task -->

<!-- task -->
## Palindrome check

Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.

```kotlin starter
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        // your code here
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
**Theory.** `filter { it.isLetterOrDigit() }` keeps only the characters that matter and `lowercase()` removes the case difference. Comparing the result with its `reversed()` answers the question in one expression; `==` on strings compares their contents.

**Practice.** `generateSequence(::readlnOrNull)` turns the input into a sequence of lines that ends at `null`.
<!-- /task -->
