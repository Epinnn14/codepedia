---
title: Exam: Lists and arrays
---

<!-- quiz -->
1. What does `listOf(1, 2)[5]` do?
   - [x] Throws IndexOutOfBoundsException
   - [ ] Returns null
   - [ ] Returns 0
   > getOrNull(5) returns null.
2. Which creates a list you can add to?
   - [x] mutableListOf()
   - [ ] listOf()
   - [ ] emptyList()
   > List is a read-only interface.
3. What does `compareByDescending<P> { it.score }.thenBy { it.name }` sort by?
   - [x] Score from high to low, then name
   - [ ] Name, then score
   - [ ] Score from low to high
   > thenBy breaks ties.
<!-- /quiz -->

<!-- task -->
## Leaderboard

Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).

```kotlin starter
data class Player(val name: String, val score: Int)

fun main() {
    val players = generateSequence(::readlnOrNull).map { line ->
        val (name, score) = line.split(" ")
        Player(name, score.toInt())
    }.toList()
    // your code here
}
```

```kotlin solution
data class Player(val name: String, val score: Int)

fun main() {
    val players = generateSequence(::readlnOrNull).map { line ->
        val (name, score) = line.split(" ")
        Player(name, score.toInt())
    }.toList()
    val ranked = players.sortedWith(compareByDescending<Player> { it.score }.thenBy { it.name })
    var rank = 0
    ranked.forEachIndexed { i, p ->
        if (i == 0 || p.score != ranked[i - 1].score) rank = i + 1
        println("$rank. ${p.name} ${p.score}")
    }
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Theory.** `compareByDescending { it.score }.thenBy { it.name }` builds one comparator from two keys: score from high to low, then name. A rank changes only when the score changes, and then it jumps to the position `i + 1`, which skips the shared places.

**Practice.** `sortedWith` returns a new list, so `players` keeps the input order.
<!-- /task -->

<!-- task -->
## Rotate and window

The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.

```kotlin starter
fun main() {
    val nums = readln().split(" ").map { it.toInt() }
    val k = readln().toInt()
    // your code here
}
```

```kotlin solution
fun main() {
    val nums = readln().split(" ").map { it.toInt() }
    val k = readln().toInt()
    val shift = k % nums.size
    println((nums.drop(shift) + nums.take(shift)).joinToString(" "))
    println(if (nums.size < 3) "too short" else nums.windowed(3).maxOf { it.sum() })
}
```

```tests
in:
1 2 3 4 5
2
out:
3 4 5 1 2
12
---
in:
4 -1
5
out:
-1 4
too short
---
in:
-3 -2 -9 -1
4
out:
-3 -2 -9 -1
-12
```

<!-- explain -->
**Theory.** `k % nums.size` removes full turns, so rotating by 5 on 2 items is the same as rotating by 1. `drop` and `take` return new lists and `+` joins them, leaving `nums` unchanged for the second part. `windowed(3)` lists every run of three neighbours, and `maxOf { it.sum() }` picks the best window.

**Practice.** Starting from the windows themselves, not from 0, handles lists of only negative numbers.
<!-- /task -->
