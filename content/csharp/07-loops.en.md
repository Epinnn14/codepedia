---
title: Loops and repetition
level: beginner
minutes: 20
summary: for, foreach over arrays and collections, while and do-while, break and continue, nested loops, ranges with Enumerable.Range, and iterating with an index.
---

## for and foreach

`for (int i = 0; i < n; i++)` counts. `foreach (var x in collection)` visits every element of an array, list, string, dictionary or any `IEnumerable`, and is the usual choice when you do not need the index. The loop variable of `foreach` is read-only; to change elements, loop with an index. Changing a `List` (adding or removing) while `foreach`-ing over it throws an exception.

```csharp run
for (int i = 0; i < 5; i++)
    Console.Write($"{i} ");
Console.WriteLine();
for (int i = 10; i > 0; i -= 3)
    Console.Write($"{i} ");
Console.WriteLine();

int[] prices = { 12000, 5000, 18000, 7500 };
int total = 0;
foreach (int p in prices)
    total += p;
for (int i = 0; i < prices.Length; i++)
    prices[i] += prices[i] / 10; // index loop to change elements
Console.WriteLine($"total {total}, first price now {prices[0]}");

foreach (var (name, i) in new[] { "Ana", "Budi", "Cici" }.Select((n, i) => (n, i)))
    Console.Write($"{i}:{name} ");
Console.WriteLine();
foreach (int n in Enumerable.Range(1, 5))
    Console.Write(n * n + " ");
Console.WriteLine();
```
```output
0 1 2 3 4 
10 7 4 1 
total 42500, first price now 13200
0:Ana 1:Budi 2:Cici 
1 4 9 16 25 
```

`Select((n, i) => (n, i))` pairs each element with its index, and the tuple is unpacked in the `foreach`. `Enumerable.Range(start, count)` produces a sequence of integers.

## while and do-while

`while` repeats while its condition holds and fits loops whose length is unknown. `do { … } while (…);` checks at the end, so the body runs at least once.

```csharp run
decimal balance = 1_000_000m;
int years = 0;
while (balance < 2_000_000m)
{
    balance *= 1.07m;
    years++;
}
Console.WriteLine($"doubled after {years} years: {balance:N0}");

int digits = 0, number = 90210;
do
{
    digits++;
    number /= 10;
} while (number != 0);
Console.WriteLine($"{digits} digits");
```
```output
doubled after 11 years: 2,104,852
5 digits
```

## break, continue and nested loops

`break` leaves the innermost loop and `continue` skips to its next turn. To stop nested loops at once, move them into a method and `return`.

```csharp run
for (int i = 1; i <= 10; i++)
{
    if (i % 3 == 0) continue;
    if (i > 8) break;
    Console.Write($"{i} ");
}
Console.WriteLine();

for (int row = 1; row <= 3; row++)
{
    for (int col = 1; col <= 4; col++)
        Console.Write($"{row * col,4}");
    Console.WriteLine();
}

int[,] grid = { { 1, 2, 3 }, { 4, 0, 6 }, { 7, 8, 9 } };
Console.WriteLine(FindZero(grid));

static string FindZero(int[,] grid)
{
    for (int r = 0; r < grid.GetLength(0); r++)
        for (int c = 0; c < grid.GetLength(1); c++)
            if (grid[r, c] == 0)
                return $"zero at row {r} col {c}"; // leaves both loops
    return "no zero";
}
```
```output
1 2 4 5 7 8 
   1   2   3   4
   2   4   6   8
   3   6   9  12
zero at row 1 col 1
```

`int[,]` is a rectangular 2D array; `GetLength(0)` and `GetLength(1)` give its two sizes. A **local function** such as `FindZero` can be declared among top-level statements.

<!-- quiz -->
1. Can you assign to the loop variable in `foreach (var x in list)`?
   - [x] No, it is read-only
   - [ ] Yes, it changes the list
   - [ ] Only for arrays
   > Use an index loop to change elements.
2. What does `Enumerable.Range(1, 5)` produce?
   - [x] 1, 2, 3, 4, 5
   - [ ] 1, 2, 3, 4
   - [ ] 0 to 5
   > Start and count, not start and end.
3. What happens if you add to a List while foreach-ing over it?
   - [x] An InvalidOperationException
   - [ ] It works
   - [ ] The new item is skipped
   > Collect changes and apply them after the loop.
4. Which loop runs its body at least once?
   - [x] do-while
   - [ ] while
   - [ ] foreach
   > The condition is checked at the end.
<!-- /quiz -->
