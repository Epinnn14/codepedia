---
title: Exam: Functional programming
---

<!-- quiz -->
1. When does `numbers.Where(n => n > 2)` run its lambda?
   - [x] When the result is enumerated (deferred execution)
   - [ ] Immediately
   - [ ] Never
   > ToList() forces it.
2. What is `Func<int, int>`?
   - [x] A delegate type for a function taking an int and returning an int
   - [ ] A list of ints
   - [ ] A tuple
   > Action<T> returns nothing.
3. What does `Select` do?
   - [x] Transforms each element
   - [ ] Filters elements
   - [ ] Sorts elements
   > Where filters.
<!-- /quiz -->

<!-- task -->
## Order pipeline

Each line is `customer amount status`. Using LINQ (no hand-written loops over the orders), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.

```csharp starter
var orders = Console.In.ReadToEnd()
    .Split('\n', StringSplitOptions.RemoveEmptyEntries)
    .Select(l => l.Split(' '))
    .Select(p => new Order(p[0], long.Parse(p[1]), p[2]))
    .ToList();
// your code here

record Order(string Customer, long Amount, string Status);
```

```csharp solution
var orders = Console.In.ReadToEnd()
    .Split('\n', StringSplitOptions.RemoveEmptyEntries)
    .Select(l => l.Split(' '))
    .Select(p => new Order(p[0], long.Parse(p[1]), p[2]))
    .ToList();
var paid = orders.Where(o => o.Status == "paid").ToList();
Console.WriteLine($"paid total {paid.Sum(o => o.Amount)}");
Console.WriteLine($"cancelled {orders.Count(o => o.Status == "cancelled")}");
Order? largest = paid.MaxBy(o => o.Amount);
Console.WriteLine(largest is null ? "largest none" : $"largest {largest.Customer} {largest.Amount}");
var names = paid.Select(o => o.Customer).Distinct().OrderBy(n => n, StringComparer.Ordinal).ToList();
Console.WriteLine($"customers {(names.Count == 0 ? "none" : string.Join(",", names))}");

record Order(string Customer, long Amount, string Status);
```

```tests
in:
ana 50000 paid
budi 20000 cancelled
ana 75000 paid
cici 75000 paid
out:
paid total 200000
cancelled 1
largest ana 75000
customers ana,cici
---
in:
dedi 10 pending
out:
paid total 0
cancelled 0
largest none
customers none
---
in:
zed 5 paid
amy 9 paid
amy 1 cancelled
out:
paid total 14
cancelled 1
largest amy 9
customers amy,zed
```

<!-- explain -->
**Theory.** LINQ methods each name one step: `Where` filters, `Select` transforms, `Distinct` removes duplicates, `OrderBy` sorts, and `Sum`, `Count` and `MaxBy` reduce to one value. `MaxBy` returns the first element with the largest key, or `null` for an empty sequence of a reference type. `ToList()` on `paid` runs the filter once instead of on every later query.

**Practice.** A positional record turns each line into a named object, so the queries read `o.Amount` instead of `p[1]`.
<!-- /task -->

<!-- task -->
## Function composer

The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build a `List<(string Name, Func<long, long> Fn)>` from the valid steps (lambdas capturing N), printing `skip <step>` for unknown or malformed steps, which are left out. Then apply the functions in order, printing `<step> -> <value>` after each, and finally `result <value>`.

```csharp starter
long x = long.Parse(Console.ReadLine()!);
string[] steps = (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries);
var pipeline = new List<(string Name, Func<long, long> Fn)>();
// your code here
Console.WriteLine($"result {x}");
```

```csharp solution
static Func<long, long>? Build(string step)
{
    string[] p = step.Split(':');
    if (p.Length == 1)
    {
        return p[0] switch
        {
            "neg" => v => -v,
            "sq" => v => v * v,
            _ => null,
        };
    }
    if (p.Length != 2 || !long.TryParse(p[1], out long n))
        return null;
    return p[0] switch
    {
        "add" => v => v + n,
        "mul" => v => v * n,
        _ => null,
    };
}

long x = long.Parse(Console.ReadLine()!);
string[] steps = (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries);
var pipeline = new List<(string Name, Func<long, long> Fn)>();
foreach (string step in steps)
{
    if (Build(step) is { } fn)
        pipeline.Add((step, fn));
    else
        Console.WriteLine($"skip {step}");
}
foreach (var (name, fn) in pipeline)
{
    x = fn(x);
    Console.WriteLine($"{name} -> {x}");
}
Console.WriteLine($"result {x}");
```

```tests
in:
3
add:2 mul:4 neg
out:
add:2 -> 5
mul:4 -> 20
neg -> -20
result -20
---
in:
5
sq pow:2 add:x add:-1
out:
skip pow:2
skip add:x
sq -> 25
add:-1 -> 24
result 24
---
in:
7
out:
result 7
```

<!-- explain -->
**Theory.** `Func<long, long>` is a delegate type: a value that holds a function. The lambda `v => v + n` **captures** `n`, so each step remembers its own number after `Build` returns. Returning `null` for an invalid step keeps the parsing in one place, and `is { } fn` both checks for non-null and names the result.

**Practice.** Storing the step name next to the function in a tuple lets the second loop print what it applies.
<!-- /task -->
