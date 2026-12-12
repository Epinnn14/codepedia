---
title: Idioms and style
level: advanced
minutes: 25
summary: var where the type is obvious, expression-bodied members, records and init-only properties, pattern matching, null handling with ?. and ??, LINQ over loops, string interpolation, naming conventions, and formatting tools.
---

## Modern C# in a few rules

- `var` when the type is obvious from the right-hand side; spell the type when it adds information.
- Records for data, classes for behaviour; `init` properties for values that are set once.
- Pattern matching (`switch` expressions, `is`) instead of chains of casts and `if`s.
- `?.`, `??` and `??=` for nulls, with nullable reference types enabled.
- LINQ when it names what a loop does; a plain loop when it is clearer.

```csharp run
var cart = new List<Line>
{
    new("tea", 2, 5_000m),
    new("cake", 1, 18_000m),
    new("rice", Price: 12_000m),
};
decimal total = cart.Sum(l => l.Total);
Line biggest = cart.MaxBy(l => l.Total)!;
Console.WriteLine($"{cart.Count} lines, total {total:N0}, biggest {biggest.Item}");

var coffee = new Coffee { Size = CupSize.Large, ExtraShot = true };
Console.WriteLine($"{coffee.Size} {coffee.Price:N0} {new Coffee().Price:N0}");
// coffee.Size = CupSize.Small; // error: init-only property

string? note = null;
Console.WriteLine($"note length {note?.Length ?? 0}");
note ??= "leave at the door";
Console.WriteLine(note);

record Line(string Item, int Qty = 1, decimal Price = 0)
{
    public decimal Total => Qty * Price;
}

enum CupSize { Small, Medium, Large }

class Coffee
{
    public CupSize Size { get; init; } = CupSize.Medium;
    public bool ExtraShot { get; init; }
    public decimal Price => Size switch
    {
        CupSize.Small => 15_000m,
        CupSize.Medium => 20_000m,
        CupSize.Large => 26_000m,
        _ => throw new ArgumentOutOfRangeException(nameof(Size)),
    } + (ExtraShot ? 6_000m : 0m);
}
```
```output
3 lines, total 40,000, biggest cake
Large 32,000 20,000
note length 0
leave at the door
```

`new("rice", Price: 12_000m)` uses a **target-typed** `new` and a named argument to skip `Qty`, which keeps its default. `init` properties can be set in an object initialiser and never again. A `switch` expression can `throw` for impossible values, and `nameof(Size)` keeps the name correct if the property is renamed.

## Naming and tools

- `PascalCase` for types, methods, properties and constants; `camelCase` for locals and parameters; `_camelCase` for private fields; `I` prefix for interfaces; `Async` suffix for async methods.
- Let `dotnet format` and an `.editorconfig` file settle formatting, and turn on analyzers (`<AnalysisLevel>latest</AnalysisLevel>`) for best-practice warnings.
- Prefer small methods and immutable data; pass collections as `IReadOnlyList<T>` or `IEnumerable<T>` when the method only reads them.

```csharp run
static string Describe(object? value) => value switch
{
    null => "nothing",
    int n and > 0 => $"positive int {n}",
    int n => $"int {n}",
    string { Length: 0 } => "empty string",
    string s => $"\"{s}\"",
    IEnumerable<int> xs => $"{xs.Count()} numbers",
    _ => value.ToString() ?? "",
};

static decimal Average(IReadOnlyList<decimal> values) =>
    values.Count == 0 ? 0 : values.Sum() / values.Count;

foreach (object? v in new object?[] { 5, -2, "", "hi", new List<int> { 1, 2 }, null, 2.5 })
    Console.WriteLine(Describe(v));
Console.WriteLine(Average(new[] { 10m, 20m, 25m }));
Console.WriteLine(Average(Array.Empty<decimal>()));
```
```output
positive int 5
int -2
empty string
"hi"
2 numbers
nothing
2.5
18.333333333333333333333333333
0
```

<!-- quiz -->
1. What does an `init` property allow?
   - [x] Setting it in an object initialiser, then never again
   - [ ] Changing it anytime
   - [ ] Nothing
   > Good for immutable data.
2. What does `note?.Length ?? 0` give when note is null?
   - [x] 0
   - [ ] null
   - [ ] An exception
   > ?. short-circuits to null, ?? supplies 0.
3. Which naming does C# use for methods and properties?
   - [x] PascalCase
   - [ ] snake_case
   - [ ] camelCase
   > Locals and parameters use camelCase.
4. Why accept `IReadOnlyList<T>` instead of `List<T>` in a method that only reads?
   - [x] It documents that the method will not change it, and accepts arrays too
   - [ ] It is faster
   - [ ] List is deprecated
   > Depend on the smallest interface you need.
<!-- /quiz -->
