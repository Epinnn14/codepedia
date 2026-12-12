---
title: Lists, arrays and tuples
level: intermediate
minutes: 30
summary: Arrays, List<T> with Add, Insert, Remove and indexing, sorting with Sort and comparisons, useful LINQ queries on lists, jagged and 2D arrays, and tuples with named elements.
---

## Arrays and List<T>

An array (`int[]`) has a fixed length set when it is created; indexes are checked, so going past the end throws. `List<T>` is the growable list you will use most: `Add`, `Insert`, `Remove` (by value), `RemoveAt` (by index), `Contains`, `IndexOf`, `Count`, and `[i]` to read or write. Both support `^1` for "last" and ranges like `list[1..3]` for arrays.

<!-- diagram: list-index -->

```csharp run
int[] week = new int[7];        // seven zeros
week[2] = 5;
string[] names = { "Ana", "Budi", "Cici" };
Console.WriteLine($"{week.Length} {week[2]} {names[^1]} {string.Join(",", names[0..2])}");

var queue = new List<string> { "Ana", "Budi", "Cici" };
queue.Add("Dedi");
queue.Insert(0, "Eka");
queue.Remove("Budi");
queue.RemoveAt(queue.Count - 1);
Console.WriteLine($"{string.Join(" ", queue)} ({queue.Count})");
Console.WriteLine($"{queue.Contains("Ana")} {queue.IndexOf("Cici")} {queue[0]}");

int[][] jagged = { new[] { 1, 2 }, new[] { 3 } };
int[,] grid = new int[2, 3];
grid[1, 2] = 7;
Console.WriteLine($"{jagged[0].Length} {jagged[1][0]} {grid.GetLength(1)} {grid[1, 2]}");
```
```output
7 5 Cici Ana,Budi
Eka Ana Cici (3)
True 2 Eka
2 3 3 7
```

A **jagged** array `int[][]` is an array of arrays whose rows can differ in length; a **rectangular** array `int[,]` is one block.

## Sorting and searching

`list.Sort()` sorts in place; pass a comparison lambda `(a, b) => …` that returns negative, zero or positive to choose the order. `CompareTo` does the comparing for numbers and strings. LINQ's `OrderBy(x => key).ThenBy(…)` returns a new sorted sequence and leaves the original alone, and it is **stable**.

```csharp run
var nums = new List<int> { 10, 9, 1, 25, 9 };
nums.Sort();
Console.WriteLine(string.Join(" ", nums));
nums.Sort((a, b) => b.CompareTo(a)); // descending
Console.WriteLine(string.Join(" ", nums));
Console.WriteLine($"{nums.Max()} {nums.Sum()} {nums.Count(n => n > 9)} {nums.Find(n => n < 5)} {nums.Distinct().Count()}");

var products = new List<(string Name, int Price)>
{
    ("tea", 5000), ("cake", 18000), ("rice", 12000), ("milk", 12000),
};
var sorted = products.OrderByDescending(p => p.Price).ThenBy(p => p.Name);
Console.WriteLine(string.Join(" ", sorted.Select(p => $"{p.Name}:{p.Price}")));
Console.WriteLine($"first still {products[0].Name}");
```
```output
1 9 9 10 25
25 10 9 9 1
25 54 2 1 4
cake:18000 milk:12000 rice:12000 tea:5000
first still tea
```

The list of tuples uses **named tuple elements** (`p.Name`, `p.Price`). `OrderByDescending(...).ThenBy(...)` sorts by price descending and breaks ties by name.

## Tuples and deconstruction

A tuple `(string Name, int Age)` groups a few values without declaring a type. `var (name, age) = person;` **deconstructs** it into variables. For data that travels far or has behaviour, a `record` (lesson 11) is clearer.

```csharp run
(string Name, int Age) person = ("Sari", 24);
var (name, age) = person;
Console.WriteLine($"{name} {age} {person.Name}");

static (int Min, int Max, double Mean) Stats(List<int> values) =>
    (values.Min(), values.Max(), values.Average());

var s = Stats(new List<int> { 7, 3, 9, 4 });
Console.WriteLine($"{s.Min} {s.Max} {s.Mean:F2}");

var swap = (a: 1, b: 2);
(swap.a, swap.b) = (swap.b, swap.a);
Console.WriteLine($"{swap.a} {swap.b}");
```
```output
Sari 24 Sari
3 9 5.75
2 1
```

<!-- quiz -->
1. What does `list.Remove("Budi")` remove?
   - [x] The first element equal to "Budi"
   - [ ] The element at index "Budi"
   - [ ] All elements
   > RemoveAt removes by index.
2. What does `arr[^1]` mean?
   - [x] The last element
   - [ ] The first element
   - [ ] An error
   > ^ counts from the end.
3. Does `OrderBy` change the original list?
   - [x] No, it returns a new sorted sequence
   - [ ] Yes
   - [ ] Only for arrays
   > list.Sort sorts in place.
4. What does `var (a, b) = pair;` do?
   - [x] Deconstructs the tuple into two variables
   - [ ] Creates an array
   - [ ] Compares a and b
   > Records can be deconstructed too.
<!-- /quiz -->
