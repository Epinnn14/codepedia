---
title: Mini project: a gradebook
---

A complete program that uses what the Intermediate chapters teach: lists, maps, classes or structs, and errors. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Gradebook

Keep the scores of a class and answer commands, one per line (empty lines are ignored).

**Commands.**

- `add <name> <score>` adds a score from 0 to 100 to a student, creating the student the first time. It prints nothing.
- `remove <name>` removes a student and prints `removed <name>`.
- `top <k>` prints `top: ` and the names of the first k students in the ranking, joined by `, `.
- `report` prints one line per student, in ranking order: `<name> avg <average> best <highest score> n <number of scores>`.

After the last command print `students <how many>`.

**Ranking.** Highest average first; equal averages in alphabetical order of name.

**Average.** One decimal, rounded half up, with whole numbers only: compute `a10 = (sum * 10 + n / 2) / n` with integer division, then print `a10 / 10`, a dot and `a10 % 10`. Scores 1, 2 and 2 give `1.7`.

**Errors** print one line, and the program carries on with the next command:

- `error: bad score <x>` when the score is not a whole number from 0 to 100,
- `error: no student <name>` when `remove` names an unknown student,
- `error: bad number <k>` when k is not a whole number of at least 1,
- `error: usage: add <name> <score>` (or `usage: remove <name>`, `usage: top <k>`) when a command has the wrong number of words,
- `error: unknown command <word>` for anything else.

`top` and `report` print `(no students)` when the gradebook is empty.

Build it from three parts: a student type (name, scores, average, report line), a gradebook type that keeps the students in a map, and a `run` function that carries out one command and returns the lines to print. Report problems as errors (exceptions, or error values in Go, Rust, C and C++) and print them in one place, the main loop.

```kotlin starter
class GradeException(message: String) : Exception(message)

class Student(val name: String) {
    val scores = mutableListOf<Int>()

    /** Ten times the average, rounded half up: 85.5 is 855. */
    fun average10(): Int {
        // your code here
        return 0
    }

    fun line(): String {
        // your code here
        return name
    }
}

class Gradebook {
    val students = mutableMapOf<String, Student>()

    fun add(name: String, text: String) {
        // your code here
    }

    fun remove(name: String) {
        // your code here
    }

    fun ranking(): List<Student> {
        // your code here
        return emptyList()
    }
}

/** Carries out one command and returns the lines to print. */
fun run(book: Gradebook, words: List<String>): List<String> {
    // your code here
    return emptyList()
}

fun main() {
    val book = Gradebook()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(book, words).forEach(::println)
        } catch (e: GradeException) {
            println("error: ${e.message}")
        }
    }
    println("students ${book.students.size}")
}
```

```kotlin solution
class GradeException(message: String) : Exception(message)

class Student(val name: String) {
    val scores = mutableListOf<Int>()

    /** Ten times the average, rounded half up: 85.5 is 855. */
    fun average10(): Int = (scores.sum() * 10 + scores.size / 2) / scores.size

    fun line(): String {
        val a = average10()
        return "$name avg ${a / 10}.${a % 10} best ${scores.max()} n ${scores.size}"
    }
}

/** The value of a short run of digits, or null. */
fun whole(text: String): Int? = if (text.length in 1..6 && text.all { it.isDigit() }) text.toInt() else null

class Gradebook {
    val students = mutableMapOf<String, Student>()

    fun add(name: String, text: String) {
        val score = whole(text)?.takeIf { it <= 100 } ?: throw GradeException("bad score $text")
        students.getOrPut(name) { Student(name) }.scores += score
    }

    fun remove(name: String) {
        students.remove(name) ?: throw GradeException("no student $name")
    }

    fun ranking(): List<Student> = students.values.sortedWith(compareBy({ -it.average10() }, { it.name }))
}

/** Carries out one command and returns the lines to print. */
fun run(book: Gradebook, words: List<String>): List<String> {
    val command = words[0]
    val args = words.drop(1)
    return when (command) {
        "add" -> {
            if (args.size != 2) throw GradeException("usage: add <name> <score>")
            book.add(args[0], args[1])
            emptyList()
        }
        "remove" -> {
            if (args.size != 1) throw GradeException("usage: remove <name>")
            book.remove(args[0])
            listOf("removed ${args[0]}")
        }
        "top" -> {
            if (args.size != 1) throw GradeException("usage: top <k>")
            val k = whole(args[0])?.takeIf { it >= 1 } ?: throw GradeException("bad number ${args[0]}")
            val names = book.ranking().take(k).map { it.name }
            if (names.isEmpty()) listOf("(no students)") else listOf("top: ${names.joinToString(", ")}")
        }
        "report" -> book.ranking().map { it.line() }.ifEmpty { listOf("(no students)") }
        else -> throw GradeException("unknown command $command")
    }
}

fun main() {
    val book = Gradebook()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(book, words).forEach(::println)
        } catch (e: GradeException) {
            println("error: ${e.message}")
        }
    }
    println("students ${book.students.size}")
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Theory.** Each part has one job. A student knows its own scores and how to describe itself, so the rounding rule for the average lives in exactly one method. The gradebook owns the map from name to student: adding finds or creates the student, removing checks the name exists, and the ranking is a sort with two keys (average descending, then name ascending). `run` is the only part that knows the command words, and it never prints errors itself: it reports them, and the main loop turns every one into an `error:` line. That is why one bad command never stops the program.

**Practice.** Check the number of words before using them, and check that a score contains only digits before converting it, so `abc` or `-5` become a clean error instead of a crash. Keep the average as the whole number `a10` until the moment you print it; dividing with decimals and formatting afterwards rounds differently in different languages. For the ranking, sort by the negative average (or compare the averages the other way round) and then by name.
<!-- /task -->
