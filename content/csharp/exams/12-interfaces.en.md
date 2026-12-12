---
title: Exam: Interfaces and generics
---

<!-- quiz -->
1. Can a class implement several interfaces?
   - [x] Yes, but it can inherit from only one class
   - [ ] No, only one
   - [ ] Only abstract classes can
   > class Food : Item, IPriced, IComparable<Food>
2. What does `where T : IComparable<T>` do?
   - [x] Allows only types that can compare themselves, so CompareTo can be called
   - [ ] Converts T to int
   - [ ] Nothing at compile time
   > Constraints are checked by the compiler.
3. What is an extension method?
   - [x] A static method with `this` on its first parameter, called like an instance method
   - [ ] A method added at run time
   - [ ] A virtual method
   > LINQ is built from extension methods.
<!-- /quiz -->

<!-- task -->
## Priced items

Write `interface IPriced` with properties `long Price` and `string Label`, and an extension method `string Line(this IPriced item)` returning `<label>: <price>`. Implement it in `Food` (label is the name) and `Ticket` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them in a `List<IPriced>`, print each `Line()`, then `total <sum>`.

```csharp starter
var items = new List<IPriced>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
}

interface IPriced
{
    // your code here
}
```

```csharp solution
var items = new List<IPriced>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    items.Add(p[0] == "food"
        ? new Food(p[1], long.Parse(p[2]))
        : new Ticket(p[1], int.Parse(p[2]), long.Parse(p[3])));
}
foreach (IPriced item in items)
    Console.WriteLine(item.Line());
Console.WriteLine($"total {items.Sum(i => i.Price)}");

interface IPriced
{
    long Price { get; }
    string Label { get; }
}

record Food(string Name, long Price) : IPriced
{
    public string Label => Name;
}

record Ticket(string Event, int Seats, long Each) : IPriced
{
    public long Price => Seats * Each;
    public string Label => $"{Event} x{Seats}";
}

static class PricedExtensions
{
    public static string Line(this IPriced item) => $"{item.Label}: {item.Price}";
}
```

```tests
in:
food nasi 15000
ticket concert 2 250000
out:
nasi: 15000
concert x2: 500000
total 515000
---
in:
ticket film 3 40000
out:
film x3: 120000
total 120000
---
in:
food teh 5000
food kopi 12000
out:
teh: 5000
kopi: 12000
total 17000
```

<!-- explain -->
**Theory.** An interface lists what a type can do without saying how. `Food` gets `Price` from its positional parameter, while `Ticket` computes it; code that holds a `List<IPriced>` treats both the same. The extension method adds `Line()` to every `IPriced` in one place, without a base class.

**Practice.** `items.Sum(i => i.Price)` works on the interface, so new kinds of item are totalled without changing this line.
<!-- /task -->

<!-- task -->
## Generic largest

Write the generic `static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>`, which sets `largest` to the largest element (the first one on ties) and returns `false` for an empty list. The input has three lines: integers, then decimals (with `.`), then words (any may be empty). Words compare by character code. Print `largest: <value>` or `largest: none` for each line.

```csharp starter
using System.Globalization;

static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>
{
    // your code here
    largest = default!;
    return false;
}

static List<string> Words() => (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries).ToList();
```

```csharp solution
using System.Globalization;

static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>
{
    largest = default!;
    if (items.Count == 0)
        return false;
    largest = items[0];
    foreach (T item in items)
        if (item.CompareTo(largest) > 0)
            largest = item;
    return true;
}

static void Show<T>(List<T> items) where T : IComparable<T> =>
    Console.WriteLine(TryLargest(items, out T best) ? $"largest: {best}" : "largest: none");

static List<string> Words() => (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries).ToList();

Show(Words().Select(int.Parse).ToList());
Show(Words().Select(w => double.Parse(w, CultureInfo.InvariantCulture)).ToList());
Show(Words().Select(w => new OrdinalString(w)).ToList());

readonly record struct OrdinalString(string Value) : IComparable<OrdinalString>
{
    public int CompareTo(OrdinalString other) => string.CompareOrdinal(Value, other.Value);
    public override string ToString() => Value;
}
```

```tests
in:
3 9 -2
1.5 0.25
pear apple zebra
out:
largest: 9
largest: 1.5
largest: zebra
---
in:
-5

banana
out:
largest: -5
largest: none
largest: banana
---
in:

2.75 2.5
Ada ada Zed
out:
largest: none
largest: 2.75
largest: ada
```

<!-- explain -->
**Theory.** The constraint `where T : IComparable<T>` is what allows `item.CompareTo(largest)` inside the generic method; `int`, `double` and `string` all implement it. Using `> 0` keeps the first element on ties. `string.CompareTo` follows the current culture, which can put `ada` before `Ada`; wrapping the word in a small type whose `CompareTo` calls `string.CompareOrdinal` makes the order the same on every machine.

**Practice.** The `TryX(..., out T value)` pattern returns success as `bool` and works for value types, where `null` is not available. `CultureInfo.InvariantCulture` makes `2.75` parse the same on a machine set to a culture that uses `,` for decimals.
<!-- /task -->
