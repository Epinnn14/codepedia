---
title: Exam: Variables and types
---

<!-- quiz -->
1. What is `(2**70).class`?
   - [x] Integer
   - [ ] Float
   - [ ] An overflow error
   > Integers grow as needed.
2. What does `Integer("3.5")` do?
   - [x] Raises ArgumentError
   - [ ] Returns 3
   - [ ] Returns 4
   > "3.5".to_i would return 3.
3. What is `:paid`?
   - [x] A Symbol, an immutable name
   - [ ] A String
   - [ ] A constant
   > Symbols are common hash keys.
<!-- /quiz -->

<!-- task -->
## Shopping total

The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 4 billion. Keep every value an Integer.

```ruby starter
price = gets.to_i
qty = gets.to_i
# your code here
```

```ruby solution
price = gets.to_i
qty = gets.to_i
subtotal = price * qty
tax = subtotal * 11 / 100
puts "subtotal #{subtotal}", "tax #{tax}", "total #{subtotal + tax}"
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
**Theory.** Ruby integers have no size limit, so 12 billion is exact. `subtotal * 0.11` would be a Float and could print as `1320000000.0000002`; `subtotal * 11 / 100` stays an Integer, and integer `/` rounds down.

**Practice.** `gets.to_i` ignores the trailing newline, so no `chomp` is needed for numbers.
<!-- /task -->

<!-- task -->
## Swap and describe

Read two integers `a` and `b` (may be negative). Swap them with parallel assignment and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.

```ruby starter
a = gets.to_i
b = gets.to_i
# your code here
puts "a=#{a} b=#{b}"
```

```ruby solution
a = gets.to_i
b = gets.to_i
a, b = b, a
puts "a=#{a} b=#{b}"
puts format("sum=%d average=%.1f", a + b, (a + b) / 2.0)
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
**Theory.** `a, b = b, a` evaluates the right side first and then assigns both, so no temporary variable is needed. Dividing by `2.0` makes it a Float division; `(a + b) / 2` would be integer division, which also rounds **down** for negatives.

**Practice.** `%.1f` prints exactly one digit after the point, so `3` becomes `3.0`.
<!-- /task -->
