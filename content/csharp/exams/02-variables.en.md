---
title: Exam: Variables, values and types
---

<!-- quiz -->
1. What is the type of `var x = 2.5;`?
   - [x] double
   - [ ] float
   - [ ] decimal
   > 2.5f is float, 2.5m is decimal.
2. Which type should hold money amounts?
   - [x] decimal
   - [ ] double
   - [ ] float
   > decimal stores base-10 fractions exactly.
3. What does `const int Max = 10;` require?
   - [x] A value known at compile time
   - [ ] Nothing, any value works
   - [ ] A static class
   > Use readonly for values computed at run time.
<!-- /quiz -->

<!-- task -->
## Shopping total

The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 2 billion.

```csharp starter
long price = long.Parse(Console.ReadLine()!);
int qty = int.Parse(Console.ReadLine()!);
// your code here
```

```csharp solution
long price = long.Parse(Console.ReadLine()!);
int qty = int.Parse(Console.ReadLine()!);
long subtotal = price * qty;
long tax = subtotal * 11 / 100;
Console.WriteLine($"subtotal {subtotal}");
Console.WriteLine($"tax {tax}");
Console.WriteLine($"total {subtotal + tax}");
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
**Theory.** `int` holds up to about 2.1 billion; `long` holds 64-bit values. `price * qty` is computed as `long` because one operand is `long`, so 3,000,000,000 × 4 does not wrap around. Integer division drops the fraction, which rounds down for positive numbers.

**Practice.** Multiply before dividing (`subtotal * 11 / 100`) so the fraction is dropped only once at the end.
<!-- /task -->

<!-- task -->
## Swap and describe

Read two integers `a` and `b` (may be negative). Swap them with a tuple assignment and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.

```csharp starter
int a = int.Parse(Console.ReadLine()!);
int b = int.Parse(Console.ReadLine()!);
// your code here
Console.WriteLine($"a={a} b={b}");
```

```csharp solution
int a = int.Parse(Console.ReadLine()!);
int b = int.Parse(Console.ReadLine()!);
(a, b) = (b, a);
Console.WriteLine($"a={a} b={b}");
double average = (a + b) / 2.0;
Console.WriteLine($"sum={a + b} average={average:F1}");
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
**Theory.** `(a, b) = (b, a);` builds a tuple of the old values and then assigns them, so no temporary variable is needed. Dividing by `2.0` makes the division a `double` division; `(a + b) / 2` would drop the `.5`.

**Practice.** The format specifier `:F1` in an interpolated string prints exactly one digit after the point, so `3` becomes `3.0`.
<!-- /task -->
