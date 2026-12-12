---
title: Exam: Conditionals
---

<!-- quiz -->
1. What does `when (x) { 1, 2 -> "small" else -> "big" }` give for 2?
   - [x] "small"
   - [ ] "big"
   - [ ] A compile error
   > A branch can list several values.
2. Is a `when` used as an expression allowed without `else`?
   - [x] Only when the compiler can prove every case is covered
   - [ ] Always
   - [ ] Never
   > Enums and sealed types qualify.
3. What happens after `if (x is String)` inside the block?
   - [x] x is smart-cast to String
   - [ ] Nothing
   - [ ] x becomes null
   > No explicit cast is needed.
<!-- /quiz -->

<!-- task -->
## Grade letters

Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`. Use `when` with ranges.

```kotlin starter
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val score = line.trim().toIntOrNull()
        // your code here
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
**Theory.** `in 85..100` tests whether the score lies in the range. A line that is not a number gives `null` from `toIntOrNull()`, and `null` is in no range, so it falls to `else` together with out-of-range scores. `when` is an expression, so its value goes straight into `grade`.

**Practice.** Writing every range in full makes the boundaries easy to check.
<!-- /task -->

<!-- task -->
## Calculator commands

Each line is `a op b` with integers and an operator `+ - * / %`, separated by spaces. Use `when` on the operator to print the result. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.

```kotlin starter
fun main() {
    for (line in generateSequence(::readlnOrNull)) {
        val (left, op, right) = line.split(" ")
        val a = left.toLong()
        val b = right.toLong()
        // your code here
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
**Theory.** Putting the zero check first means the `/` and `%` branches never see a zero divisor; `when` evaluates only the branch it picks. Kotlin's integer `/` truncates towards zero (`-9 / 2` is `-4`) and `%` keeps the sign of the left operand (`-9 % 2` is `-1`).

**Practice.** The branches return a `Long` or a `String`, so `result` has the common type `Any` and `println` prints either.
<!-- /task -->
