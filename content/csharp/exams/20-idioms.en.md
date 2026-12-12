---
title: Exam: Idioms and style
---

<!-- quiz -->
1. When is `var` a good choice?
   - [x] When the type is obvious from the right-hand side
   - [ ] Always, to save typing
   - [ ] Never
   > var list = new List<int>(); is clear.
2. What does `order with { Qty = 3 }` do?
   - [x] Returns a copy of the record with Qty changed
   - [ ] Changes order in place
   - [ ] Compares Qty to 3
   > The original is unchanged.
3. Which naming fits a private field in C#?
   - [x] `_balance`
   - [ ] `Balance`
   - [ ] `BALANCE`
   > Properties use PascalCase.
<!-- /quiz -->

<!-- task -->
## Refactor to idioms

The starter works but is written like C (index loops, a magic sentinel for the maximum, string concatenation). Rewrite `static string Summary(IReadOnlyList<long> nums)` idiomatically with LINQ and string interpolation. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that parse as whole numbers, and print the summary.

```csharp starter
static string Summary(IReadOnlyList<long> nums)
{
    // your code here
    long sum = 0;
    long max = -999999999999;
    int evens = 0;
    for (int i = 0; i < nums.Count; i++)
    {
        sum = sum + nums[i];
        if (nums[i] > max)
            max = nums[i];
        if (nums[i] % 2 == 0)
            evens = evens + 1;
    }
    string maxText = max == -999999999999 ? "-" : max.ToString();
    return "count=" + nums.Count + " sum=" + sum + " max=" + maxText + " evens=" + evens;
}

var nums = new List<long>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    long value;
    if (long.TryParse(line, out value))
        nums.Add(value);
}
Console.WriteLine(Summary(nums));
```

```csharp solution
static string Summary(IReadOnlyList<long> nums)
{
    string max = nums.Count == 0 ? "-" : nums.Max().ToString();
    return $"count={nums.Count} sum={nums.Sum()} max={max} evens={nums.Count(n => n % 2 == 0)}";
}

var nums = new List<long>();
string? line;
while ((line = Console.ReadLine()) != null)
    if (long.TryParse(line, out long value))
        nums.Add(value);
Console.WriteLine(Summary(nums));
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2000000000
-4
3.5
out:
count=2 sum=-2000000004 max=-4 evens=2
```

<!-- explain -->
**Theory.** The sentinel `-999999999999` is a bug waiting to happen: a list that really contains that number would print `-`. Checking `Count == 0` states the real condition, and `Max()`, `Sum()` and `Count(predicate)` each name what the old loop did. `IReadOnlyList<long>` tells callers the method will not change their list and accepts arrays as well as lists.

**Practice.** `out long value` declares the variable at its first use, and one interpolated string replaces seven `+` operations.
<!-- /task -->

<!-- task -->
## Orders with defaults

Define `record Order` with init-only properties and defaults: `Item = "unknown"`, `Qty = 1`, `Express = false`, `Note = null` (a `string?`). Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); start from `new Order()` and apply each valid pair with `with`. Unknown keys and bad values are ignored. Print `<qty>x <item>`, followed by ` (express)` when express is true, then ` - <note>` when a note is present.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    var order = new Order();
    // your code here
}

record Order
{
    public string Item { get; init; } = "unknown";
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    var order = new Order();
    foreach (string pair in line.Split(' ', StringSplitOptions.RemoveEmptyEntries))
    {
        string[] kv = pair.Split('=', 2);
        if (kv.Length != 2)
            continue;
        order = kv[0] switch
        {
            "item" => order with { Item = kv[1] },
            "qty" when int.TryParse(kv[1], out int q) => order with { Qty = q },
            "express" when bool.TryParse(kv[1], out bool e) => order with { Express = e },
            "note" => order with { Note = kv[1] },
            _ => order,
        };
    }
    Console.WriteLine(order);
}

record Order
{
    public string Item { get; init; } = "unknown";
    public int Qty { get; init; } = 1;
    public bool Express { get; init; }
    public string? Note { get; init; }

    public override string ToString() =>
        $"{Qty}x {Item}{(Express ? " (express)" : "")}{(Note is null ? "" : $" - {Note}")}";
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Theory.** Property initialisers give each field its default, and `init` means a value can be set only while the object is created, so an `Order` never changes after that. `with` makes a modified copy, which is how an immutable value is "updated". A `when` guard on a switch arm both validates and parses (`int.TryParse(..., out int q)`), and a failed guard falls through to `_ => order`, ignoring the pair.

**Practice.** Overriding `ToString()` puts the display rule next to the data, so `Console.WriteLine(order)` prints the line.
<!-- /task -->
