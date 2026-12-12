---
title: Functional programming
level: advanced
minutes: 30
summary: Lambdas, Func and Action delegates, closures, LINQ method syntax with Where, Select, OrderBy, GroupBy and Aggregate, deferred execution, and query syntax.
---

## Lambdas and delegates

A **lambda** `x => x * 2` is an inline function. Its type is a **delegate**: `Func<int, int>` takes an int and returns an int, `Action<string>` takes a string and returns nothing, `Predicate<T>` returns `bool`. A lambda can **capture** variables from where it is written (a closure); it captures the variable itself, so later changes are visible to it.

```csharp run
Func<int, int> square = x => x * x;
Func<decimal, decimal, decimal> withTax = (price, rate) => price * (1 + rate);
Action<string> shout = s => Console.WriteLine(s.ToUpper() + "!");
Console.WriteLine($"{square(5)} {withTax(10_000m, 0.11m)}");
shout("halo");

static int ApplyTwice(Func<int, int> f, int x) => f(f(x));
static Func<int, int> MakeAdder(int n) => x => x + n;
Console.WriteLine($"{ApplyTwice(x => x * 3, 2)} {ApplyTwice(MakeAdder(5), 1)}");

int calls = 0;
Func<int, int> counted = x => { calls++; return x * 2; };
counted(1);
counted(2);
Console.WriteLine($"calls {calls}");

var steps = new List<Func<string, string>> { s => s.Trim(), s => s.ToUpper(), s => s + "!" };
string text = "  hello ";
foreach (var step in steps)
    text = step(text);
Console.WriteLine(text);
```
```output
25 11100.00
HALO!
18 11
calls 2
HELLO!
```

## LINQ

**LINQ** (Language-Integrated Query) is a set of methods on any `IEnumerable<T>`: `Where` filters, `Select` maps, `OrderBy`/`ThenBy` sort, `GroupBy` groups, `Sum`, `Count`, `Average`, `Max` and `Aggregate` reduce, `Any`/`All` test, `First`, `Take` and `Skip` slice. Chained together they read like a sentence describing the result.

<!-- diagram: pipeline -->

```csharp run
var orders = new List<Order>
{
    new("ana", 50_000m, "paid"), new("budi", 20_000m, "cancelled"),
    new("ana", 75_000m, "paid"), new("cici", 75_000m, "paid"),
};
var paid = orders.Where(o => o.Status == "paid").ToList();
Console.WriteLine($"paid total {paid.Sum(o => o.Amount):N0}");
Console.WriteLine($"customers {string.Join(",", paid.Select(o => o.Customer).Distinct().OrderBy(c => c))}");
Console.WriteLine($"any over 70k? {orders.Any(o => o.Amount > 70_000m)} all paid? {orders.All(o => o.Status == "paid")}");

var perCustomer = paid.GroupBy(o => o.Customer)
                      .Select(g => new { Customer = g.Key, Total = g.Sum(o => o.Amount), Count = g.Count() })
                      .OrderByDescending(x => x.Total);
foreach (var c in perCustomer)
    Console.WriteLine($"{c.Customer}: {c.Count} order(s), {c.Total:N0}");
int product = Enumerable.Range(1, 5).Aggregate(1, (acc, n) => acc * n);
Console.WriteLine(product);

record Order(string Customer, decimal Amount, string Status);
```
```output
paid total 200,000
customers ana,cici
any over 70k? True all paid? False
ana: 2 order(s), 125,000
cici: 1 order(s), 75,000
120
```

`new { Customer = …, Total = … }` creates an **anonymous type**, handy inside a query.

## Deferred execution

Most LINQ methods do not run when you call them: they build a pipeline that runs when you loop over it or call something like `ToList`, `Count` or `Sum`. That makes them efficient (no intermediate lists) but means a query runs **again** each time it is enumerated and sees the data as it is at that moment. Call `ToList()` to take a snapshot.

```csharp run
var numbers = new List<int> { 1, 2, 3 };
int evaluated = 0;
var doubled = numbers.Select(n => { evaluated++; return n * 2; });
Console.WriteLine($"after Select: {evaluated} evaluated");

numbers.Add(4);
Console.WriteLine($"{string.Join(",", doubled)} ({evaluated} evaluated)");
var snapshot = doubled.ToList();
numbers.Add(5);
Console.WriteLine($"query {string.Join(",", doubled)} vs snapshot {string.Join(",", snapshot)}");

var firstBig = Enumerable.Range(1, 1_000_000).Select(n => n * n).First(n => n > 50);
Console.WriteLine(firstBig);

var query = from n in numbers
            where n % 2 == 1
            orderby n descending
            select n * 10;
Console.WriteLine(string.Join(",", query));
```
```output
after Select: 0 evaluated
2,4,6,8 (4 evaluated)
query 2,4,6,8,10 vs snapshot 2,4,6,8
64
50,30,10
```

`First(n => n > 50)` stops after the eighth square, so the million-element range is never fully built. The last query uses **query syntax** (`from … where … select`), which the compiler turns into the same method calls.

<!-- quiz -->
1. What type is `x => x * 2` when assigned to `Func<int, int>`?
   - [x] A delegate taking an int and returning an int
   - [ ] An int
   - [ ] A class
   > Action returns nothing.
2. When does `list.Select(f)` call f?
   - [x] When the result is enumerated
   - [ ] Immediately
   - [ ] Never
   > Deferred execution.
3. Why call ToList() on a query?
   - [x] To run it once and keep a snapshot of the results
   - [ ] To sort it
   - [ ] It is required
   > Otherwise it reruns each time.
4. What does a lambda capture from outside?
   - [x] The variable itself, so later changes are visible
   - [ ] A copy at creation time
   - [ ] Nothing
   > That is a closure.
<!-- /quiz -->
