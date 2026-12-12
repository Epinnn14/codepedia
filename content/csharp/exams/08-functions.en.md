---
title: Exam: Functions
---

<!-- quiz -->
1. What does `ref` on a parameter do?
   - [x] The method works on the caller's variable
   - [ ] It copies the value
   - [ ] It makes the parameter optional
   > The caller writes ref too.
2. What does `int Square(int x) => x * x;` declare?
   - [x] An expression-bodied method
   - [ ] A lambda variable
   - [ ] A property
   > Same as { return x * x; }.
3. What does a method return type `Stats?` (for a record class) mean?
   - [x] It may return null, and callers are warned to check
   - [ ] It returns a Task
   - [ ] It never returns
   > With nullable reference types enabled.
<!-- /quiz -->

<!-- task -->
## Prime checker

Write `static bool IsPrime(long n)` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.

```csharp starter
static bool IsPrime(long n)
{
    // your code here
    return false;
}

int count = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    long n = long.Parse(line);
}
Console.WriteLine($"primes: {count}");
```

```csharp solution
static bool IsPrime(long n)
{
    if (n < 2)
        return false;
    for (long d = 2; d * d <= n; d++)
        if (n % d == 0)
            return false;
    return true;
}

int count = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    long n = long.Parse(line);
    if (IsPrime(n))
    {
        count++;
        Console.WriteLine($"{n} prime");
    }
    else
    {
        Console.WriteLine($"{n} not prime");
    }
}
Console.WriteLine($"primes: {count}");
```

```tests
in:
2
9
13
out:
2 prime
9 not prime
13 prime
primes: 2
---
in:
0
1
out:
0 not prime
1 not prime
primes: 0
---
in:
97
1000000007
1000000008
out:
97 prime
1000000007 prime
1000000008 not prime
primes: 2
```

<!-- explain -->
**Theory.** A divisor larger than √n would pair with one smaller than √n, so testing up to `d * d <= n` is enough: about 31,623 steps for 1,000,000,007. `return` inside the loop stops as soon as a divisor is found. A `static` local function cannot capture outer variables, which keeps it a pure helper.

**Practice.** Comparing `d * d <= n` avoids `Math.Sqrt` and its floating-point rounding.
<!-- /task -->

<!-- task -->
## Min, max and mean

Write `static Stats? GetStats(List<int> values)` where `record Stats(int Min, int Max, double Mean)`, returning `null` for an empty list. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.

```csharp starter
static Stats? GetStats(List<int> values)
{
    // your code here
    return null;
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    var values = line.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToList();
}

record Stats(int Min, int Max, double Mean);
```

```csharp solution
static Stats? GetStats(List<int> values)
{
    if (values.Count == 0)
        return null;
    int min = values[0], max = values[0];
    long sum = 0;
    foreach (int v in values)
    {
        min = Math.Min(min, v);
        max = Math.Max(max, v);
        sum += v;
    }
    return new Stats(min, max, (double)sum / values.Count);
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    var values = line.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToList();
    Stats? s = GetStats(values);
    Console.WriteLine(s is null ? "empty" : $"min={s.Min} max={s.Max} mean={s.Mean:F1}");
}

record Stats(int Min, int Max, double Mean);
```

```tests
in:
3 9 4
out:
min=3 max=9 mean=5.3
---
in:
-5 5
7
out:
min=-5 max=5 mean=0.0
min=7 max=7 mean=7.0
---
in:
1

2 2 3
out:
min=1 max=1 mean=1.0
empty
min=2 max=3 mean=2.3
```

<!-- explain -->
**Theory.** Returning `null` for "no result" and marking the return type `Stats?` tells the caller, and the compiler's nullable analysis, that the value must be checked. A positional `record` gives a small data type with a constructor and properties in one line.

**Practice.** Casting before dividing (`(double)sum / values.Count`) keeps the fraction; `sum / values.Count` would be integer division.
<!-- /task -->
