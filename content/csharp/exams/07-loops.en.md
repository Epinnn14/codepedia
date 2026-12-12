---
title: Exam: Loops and repetition
---

<!-- quiz -->
1. How many times does `for (int i = 0; i < 5; i += 2)` run?
   - [x] 3
   - [ ] 2
   - [ ] 5
   > i is 0, 2 and 4.
2. Can you add to a List inside `foreach` over that list?
   - [x] No, it throws InvalidOperationException
   - [ ] Yes
   - [ ] Only at the end
   > Loop over a copy or use an index loop.
3. What does `continue` do?
   - [x] Skips to the next iteration
   - [ ] Leaves the loop
   - [ ] Restarts the loop
   > break leaves the loop.
<!-- /quiz -->

<!-- task -->
## Multiplication table

Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.

```csharp starter
int n = int.Parse(Console.ReadLine()!);
// your code here
```

```csharp solution
int n = int.Parse(Console.ReadLine()!);
for (int row = 1; row <= n; row++)
{
    for (int col = 1; col <= n; col++)
        Console.Write($"{row * col,4}");
    Console.WriteLine();
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Theory.** The outer loop picks the row and the inner loop runs completely for each row, so the body runs n × n times. `Console.Write` stays on the same line; `Console.WriteLine()` ends the row.

**Practice.** `{value,4}` right-aligns each number so the columns line up for one-, two- and three-digit products.
<!-- /task -->

<!-- task -->
## Collatz steps

Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`. Values can grow beyond 2 billion.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    long start = long.Parse(line);
    // your code here
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    long start = long.Parse(line);
    long n = start, peak = start;
    int steps = 0;
    while (n != 1)
    {
        n = n % 2 == 0 ? n / 2 : 3 * n + 1;
        peak = Math.Max(peak, n);
        steps++;
    }
    Console.WriteLine($"{start}: {steps} steps, peak {peak}");
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Theory.** A `while` loop fits when the number of iterations is not known in advance; the condition is checked before each pass, so a start of 1 runs zero steps. `long` keeps `3n + 1` from overflowing.

**Practice.** Updating `peak` with `Math.Max` on every step tracks the largest value without storing the whole sequence.
<!-- /task -->
