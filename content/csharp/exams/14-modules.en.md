---
title: Exam: Modules and packages
---

<!-- quiz -->
1. What does `internal` mean on a class?
   - [x] Visible only inside the same assembly (project)
   - [ ] Visible everywhere
   - [ ] Visible only in the same file
   > file limits a type to one file.
2. What does a `namespace` do?
   - [x] Groups types under a name to avoid clashes
   - [ ] Creates a new project
   - [ ] Hides code from other files
   > using brings a namespace into scope.
3. How do you add a NuGet package to a project?
   - [x] `dotnet add package <name>`
   - [ ] `npm install <name>`
   - [ ] Copy the DLL by hand
   > It adds a PackageReference to the .csproj.
<!-- /quiz -->

<!-- task -->
## Temperature module

In a namespace `Units`, write a `public static class Temperature` with `CToF`, `FToC` and `CToK` (all `double -> double`) and a `private static` helper `Round1` used by all three to round to one decimal, with halves rounded away from zero. Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.

```csharp starter
using System.Globalization;

string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    double value = double.Parse(p[0], CultureInfo.InvariantCulture);
}

namespace Units
{
    public static class Temperature
    {
        // your code here
    }
}
```

```csharp solution
using System.Globalization;
using Units;

string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    double value = double.Parse(p[0], CultureInfo.InvariantCulture);
    double? result = p[1] switch
    {
        "C>F" => Temperature.CToF(value),
        "F>C" => Temperature.FToC(value),
        "C>K" => Temperature.CToK(value),
        _ => null,
    };
    Console.WriteLine(result is double r ? r.ToString("F1", CultureInfo.InvariantCulture) : "unsupported");
}

namespace Units
{
    public static class Temperature
    {
        public static double CToF(double c) => Round1(c * 9 / 5 + 32);
        public static double FToC(double f) => Round1((f - 32) * 5 / 9);
        public static double CToK(double c) => Round1(c + 273.15);

        private static double Round1(double x) => Math.Round(x, 1, MidpointRounding.AwayFromZero);
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Theory.** A namespace groups related types, and `using Units;` lets the code call `Temperature.CToF` without the prefix. `public` members form the class's interface; `private` `Round1` is an implementation detail other code cannot call. `Math.Round` rounds halves to even by default (banker's rounding), so `MidpointRounding.AwayFromZero` is passed to get the school rule.

**Practice.** In a file with top-level statements, namespace and type declarations come after the statements.
<!-- /task -->

<!-- task -->
## Inventory class

In a namespace `Store`, write a class `Inventory` with a private `SortedDictionary<string, int>` and public methods `Add(item, qty)`, `bool Take(item, qty)` (false and no change if not enough) and `string Report()` (`item:qty` pairs joined by spaces, sorted, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.

```csharp starter
var inventory = new Store.Inventory();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
}

namespace Store
{
    public class Inventory
    {
        // your code here
    }
}
```

```csharp solution
var inventory = new Store.Inventory();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    int qty = int.Parse(p[2]);
    if (p[0] == "add")
        inventory.Add(p[1], qty);
    else if (!inventory.Take(p[1], qty))
        Console.WriteLine("no");
}
Console.WriteLine(inventory.Report());

namespace Store
{
    public class Inventory
    {
        private readonly SortedDictionary<string, int> _stock = new(StringComparer.Ordinal);

        public void Add(string item, int qty) => _stock[item] = _stock.GetValueOrDefault(item) + qty;

        public bool Take(string item, int qty)
        {
            if (_stock.GetValueOrDefault(item) < qty)
                return false;
            _stock[item] -= qty;
            if (_stock[item] == 0)
                _stock.Remove(item);
            return true;
        }

        public string Report() =>
            _stock.Count == 0 ? "empty" : string.Join(" ", _stock.Select(kv => $"{kv.Key}:{kv.Value}"));
    }
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Theory.** The dictionary is `private readonly`, so the only way to change stock is through `Add` and `Take`, which keep the rule "never below zero". Removing an item when it reaches zero means `Report` never has to filter. `SortedDictionary` keeps keys in order, so the report is sorted for free.

**Practice.** `new Store.Inventory()` uses the full name; a `using Store;` at the top of the file would shorten it.
<!-- /task -->
