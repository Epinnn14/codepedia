---
title: Maps, dictionaries and sets
level: intermediate
minutes: 25
summary: Dictionary<K,V> with the indexer, TryGetValue and ContainsKey, counting and grouping, SortedDictionary for ordered keys, HashSet<T> and set operations, and keys made from records.
---

## Dictionary<TKey, TValue>

`Dictionary<K, V>` is a hash table: fast lookups by key, no guaranteed order. `d[key] = value` adds or replaces; **reading** `d[key]` for a missing key throws `KeyNotFoundException`, so use `TryGetValue` or `ContainsKey` when the key may be absent. `SortedDictionary<K, V>` keeps keys sorted.

<!-- diagram: hash-buckets -->

```csharp run
var stock = new Dictionary<string, int> { ["rice"] = 25, ["salt"] = 4 };
stock["coffee"] = 7;
stock["salt"] -= 1;
Console.WriteLine($"{stock.Count} {stock.ContainsKey("tea")}");
if (stock.TryGetValue("rice", out int rice))
    Console.WriteLine($"rice: {rice}");
Console.WriteLine($"tea: {stock.GetValueOrDefault("tea", 0)}");
stock.Remove("coffee");
foreach (var (item, qty) in stock)
    Console.WriteLine($"{item}={qty}");
try
{
    Console.WriteLine(stock["tea"]);
}
catch (KeyNotFoundException)
{
    Console.WriteLine("tea is not in the dictionary");
}
```
```output
3 False
rice: 25
tea: 0
rice=25
salt=3
tea is not in the dictionary
```

`foreach (var (item, qty) in stock)` deconstructs each key/value pair. A `Dictionary` usually returns entries in insertion order in practice, but the documentation does not promise it; use `SortedDictionary` or sort when order matters.

## Counting and grouping

Counting needs the "get or default, then store" step: `counts[w] = counts.GetValueOrDefault(w) + 1;`. LINQ's `GroupBy` groups items by a key in one call, and `ToDictionary` builds a dictionary from a sequence.

```csharp run
string text = "the cat and the hat and the bat";
var counts = new SortedDictionary<string, int>();
foreach (string w in text.Split(' '))
    counts[w] = counts.GetValueOrDefault(w) + 1;
Console.WriteLine(string.Join(" ", counts.Select(kv => $"{kv.Key}:{kv.Value}")));

var byLetter = text.Split(' ').GroupBy(w => w[0]).OrderBy(g => g.Key);
foreach (var group in byLetter)
    Console.Write($"{group.Key}={group.Count()} ");
Console.WriteLine();

var top = counts.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key).Take(2);
Console.WriteLine(string.Join(", ", top.Select(kv => kv.Key)));
var lengths = text.Split(' ').Distinct().ToDictionary(w => w, w => w.Length);
Console.WriteLine($"{lengths.Count} distinct words, 'and' has {lengths["and"]} letters");
```
```output
and:2 bat:1 cat:1 hat:1 the:3
a=2 b=1 c=1 h=1 t=3 
the, and
5 distinct words, 'and' has 3 letters
```

`GetValueOrDefault` here is a dictionary method in modern .NET (the browser build gets it from this site's helpers).

## Sets and custom keys

`HashSet<T>` stores unique values; `Add` returns `false` when the value is already there. `UnionWith`, `IntersectWith` and `ExceptWith` change a set in place, while LINQ's `Union`, `Intersect` and `Except` return new sequences. `SortedSet<T>` keeps values sorted. A **record** makes a good key: records compare by value and generate a matching hash code.

```csharp run
var morning = new SortedSet<string> { "Ana", "Budi", "Cici" };
var evening = new SortedSet<string> { "Cici", "Dedi" };
var seen = new HashSet<string>();
Console.WriteLine($"{seen.Add("Ana")} {seen.Add("Ana")} {seen.Count}");

Console.WriteLine(string.Join(",", morning.Intersect(evening)));
Console.WriteLine(string.Join(",", morning.Union(evening)));
Console.WriteLine(string.Join(",", morning.Except(evening)));

var board = new Dictionary<Cell, char> { [new Cell(0, 0)] = 'X', [new Cell(1, 1)] = 'O' };
Console.WriteLine($"{board[new Cell(1, 1)]} {board.ContainsKey(new Cell(2, 2))} {board.Count}");

record Cell(int Row, int Col);
```
```output
True False 1
Cici
Ana,Budi,Cici,Dedi
Ana,Budi
O False 2
```

<!-- quiz -->
1. What happens when you read `d["x"]` for a missing key?
   - [x] KeyNotFoundException is thrown
   - [ ] It returns null
   - [ ] It inserts "x"
   > Use TryGetValue when the key may be missing.
2. Which dictionary keeps keys sorted?
   - [x] `SortedDictionary`
   - [ ] `Dictionary`
   - [ ] `HashSet`
   > Dictionary promises no order.
3. What does `set.Add(x)` return when x is already present?
   - [x] false
   - [ ] true
   - [ ] It throws
   > Handy for spotting duplicates.
4. Why do records make good dictionary keys?
   - [x] They compare by value and provide a matching hash code
   - [ ] They are faster than strings
   - [ ] They are sorted
   > Two Cell(1, 1) values are equal.
<!-- /quiz -->
