---
title: Exam: Variables and types
---

<!-- quiz -->
1. What is the type of `val n = 3_000_000_000`?
   - [x] Long, because it does not fit in an Int
   - [ ] Int
   - [ ] Double
   > Literals that fit stay Int.
2. Can a variable of type `String` hold null?
   - [x] No, only String? can
   - [ ] Yes
   - [ ] Only inside functions
   > The ? makes a type nullable.
3. Does `val x: Long = 5; val y: Int = x` compile?
   - [x] No, numbers are never converted implicitly
   - [ ] Yes
   - [ ] Only with var
   > Write x.toInt().
<!-- /quiz -->

<!-- task -->
## Shopping total

The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion.

```kotlin starter
fun main() {
    val price = readln().toLong()
    val qty = readln().toInt()
    // your code here
}
```

```kotlin solution
fun main() {
    val price = readln().toLong()
    val qty = readln().toInt()
    val subtotal = price * qty
    val tax = subtotal * 11 / 100
    println("subtotal $subtotal")
    println("tax $tax")
    println("total ${subtotal + tax}")
}
```

```tests
in:
12500
3
out:
subtotal 37500
tax 4125
total 41625
---
in:
999
1
out:
subtotal 999
tax 109
total 1108
---
in:
3000000000
4
out:
subtotal 12000000000
tax 1320000000
total 13320000000
```

<!-- explain -->
**Theory.** `Int` holds up to about 2.1 billion, so the price is read as `Long`; `price * qty` is then computed as `Long` because one side is `Long`. Integer division drops the fraction, which rounds down for positive numbers.

**Practice.** Multiply before dividing (`subtotal * 11 / 100`) so the fraction is dropped only once.
<!-- /task -->

<!-- task -->
## Swap and describe

Read two integers `a` and `b` (may be negative) into `var`s. Swap them and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.

```kotlin starter
fun main() {
    var a = readln().toInt()
    var b = readln().toInt()
    // your code here
    println("a=$a b=$b")
}
```

```kotlin solution
fun main() {
    var a = readln().toInt()
    var b = readln().toInt()
    a = b.also { b = a }
    println("a=$a b=$b")
    println("sum=${a + b} average=%.1f".format((a + b) / 2.0))
}
```

```tests
in:
3
8
out:
a=8 b=3
sum=11 average=5.5
---
in:
-4
10
out:
a=10 b=-4
sum=6 average=3.0
---
in:
7
-7
out:
a=-7 b=7
sum=0 average=0.0
```

<!-- explain -->
**Theory.** `a = b.also { b = a }` evaluates `b` first, runs the block (which sets `b` to the old `a`), and then assigns the remembered value to `a`: a swap without a temporary variable. Dividing by `2.0` makes it a `Double` division; `(a + b) / 2` would drop the `.5`.

**Practice.** `"%.1f".format(…)` prints exactly one digit after the point, so `3` becomes `3.0`.
<!-- /task -->
