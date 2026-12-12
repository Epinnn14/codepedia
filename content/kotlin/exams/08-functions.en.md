---
title: Exam: Functions
---

<!-- quiz -->
1. What does `fun square(x: Int) = x * x` declare?
   - [x] A function with an expression body; Int is inferred
   - [ ] A variable
   - [ ] A lambda only
   > Same as { return x * x }.
2. How do you write an extension function for String?
   - [x] `fun String.initials(): String = …`
   - [ ] `extend String { … }`
   - [ ] `String.prototype.initials = …`
   > Inside, this is the string.
3. What does a return type of `Stats?` mean?
   - [x] The function may return null
   - [ ] It returns a list
   - [ ] It never returns
   > Callers must handle null.
<!-- /quiz -->

<!-- task -->
## Prime checker

Write `fun isPrime(n: Long): Boolean` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.

```kotlin starter
fun isPrime(n: Long): Boolean {
    // your code here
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
**Theory.** A divisor larger than √n would pair with one smaller than √n, so testing up to `d * d <= n` is enough: about 31,623 steps for 1,000,000,007. `return false` stops at the first divisor. Using `Long` for `d` keeps `d * d` from overflowing.

**Practice.** An early `return` for `n < 2` handles 0 and 1 before the loop.
<!-- /task -->

<!-- task -->
## Min, max and mean

Write `data class Stats(val min: Int, val max: Int, val mean: Double)` and `fun stats(values: List<Int>): Stats?` returning `null` for an empty list. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.

```kotlin starter
data class Stats(val min: Int, val max: Int, val mean: Double)

fun stats(values: List<Int>): Stats? {
    // your code here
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
**Theory.** `Stats?` makes "no result" part of the type, so the compiler forces the caller to handle `null` before reading `s.min`. `min()` and `max()` throw on an empty list, which is why the empty check comes first. A data class gives a small result type with named fields in one line.

**Practice.** After `if (s == null) … else …`, `s` is smart-cast to `Stats` in the `else` branch.
<!-- /task -->
