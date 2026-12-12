---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. Which function prints a value followed by a newline?
   - [x] println
   - [ ] print
   - [ ] echo
   > print does not add a newline.
2. What does `"${1 + 2} items"` evaluate to?
   - [x] "3 items"
   - [ ] "${1 + 2} items"
   - [ ] "12 items"
   > Templates evaluate the expression.
3. A program has a type error. What runs?
   - [x] Nothing; it must compile first
   - [ ] Everything before the error
   - [ ] Everything except that line
   > Runtime exceptions are different.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to Kotlin.` and `<name> has <n> characters.` where `n` is the name's length.

```kotlin starter
fun main() {
    val name = readln()
    // your code here
    println(name)
}
```

```kotlin solution
fun main() {
    val name = readln()
    println("Hello, $name!")
    println("Welcome to Kotlin.")
    println("$name has ${name.length} characters.")
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Kotlin.
Sari has 4 characters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Kotlin.
Budi Santoso has 12 characters.
---
in:
Al
out:
Hello, Al!
Welcome to Kotlin.
Al has 2 characters.
```

<!-- explain -->
**Theory.** `readln()` returns the whole line without its newline, so names with spaces stay intact. A template inserts a variable with `$name` and any expression with `${…}`, such as `${name.length}`.

**Practice.** `val` is right here: the name never changes after it is read.
<!-- /task -->

<!-- task -->
## Name in a box

Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.

```kotlin starter
fun main() {
    val name = readln()
    // your code here
    println("| $name |")
}
```

```kotlin solution
fun main() {
    val name = readln()
    val edge = "+" + "-".repeat(name.length + 2) + "+"
    println(edge)
    println("| $name |")
    println(edge)
}
```

```tests
in:
Ana
out:
+-----+
| Ana |
+-----+
---
in:
C
out:
+---+
| C |
+---+
---
in:
Dwi Lestari
out:
+-------------+
| Dwi Lestari |
+-------------+
```

<!-- explain -->
**Theory.** `"-".repeat(n)` builds a string of one repeated piece, and `+` joins strings. Building the edge once and printing it twice keeps the top and bottom identical.

**Practice.** Naming the value for what it is (`edge`) makes the three output lines easy to read.
<!-- /task -->
